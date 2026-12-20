from __future__ import annotations

import asyncio
import io

import pytest
import torch
import torch.nn as nn
from fastapi import HTTPException, UploadFile
from fastapi.testclient import TestClient
from PIL import Image
from starlette.datastructures import Headers

from src.api import main as api_main
from src.api.allergens import (
    ALLERGENS,
    DISH_ALLERGENS,
    SUPPORTED_ALLERGENS,
    evaluate_allergens,
    normalize_allergen_key,
)
from src.api.recipes import RECIPES
from src.models.config import FALLBACK_CLASSES


class _StubModel(nn.Module):
    def __init__(self, target_idx: int, num_classes: int) -> None:
        super().__init__()
        self.target_idx = target_idx
        self.num_classes = num_classes

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        logits = torch.full((x.size(0), self.num_classes), -5.0, device=x.device)
        logits[:, self.target_idx] = 5.0
        return logits


def _make_upload(data: bytes, content_type: str = "image/jpeg") -> UploadFile:
    headers = Headers({"content-type": content_type})
    return UploadFile(file=io.BytesIO(data), filename="test.jpg", headers=headers)


def _sample_jpeg_bytes() -> bytes:
    buf = io.BytesIO()
    Image.new("RGB", (64, 64), color=(120, 80, 40)).save(buf, format="JPEG")
    return buf.getvalue()


@pytest.mark.parametrize(
    ("raw_key", "expected"),
    [
        ("Süt", "sut"),
        ("Fındık", "findik"),
        (" GLUTEN ", "gluten"),
        ("ÇĞIÖŞÜ", "cgiosu"),
    ],
)
def test_normalize_allergen_key(raw_key: str, expected: str) -> None:
    assert normalize_allergen_key(raw_key) == expected


def test_load_image_rejects_invalid_and_oversized() -> None:
    bad_type = _make_upload(b"abc", content_type="text/plain")
    with pytest.raises(HTTPException) as exc_type:
        asyncio.run(api_main._load_image(bad_type))
    assert exc_type.value.status_code == 400

    empty_file = _make_upload(b"")
    with pytest.raises(HTTPException) as exc_empty:
        asyncio.run(api_main._load_image(empty_file))
    assert exc_empty.value.status_code == 400

    oversized = _make_upload(b"x" * (api_main.MAX_UPLOAD_BYTES + 1))
    with pytest.raises(HTTPException) as exc_big:
        asyncio.run(api_main._load_image(oversized))
    assert exc_big.value.status_code == 413


def test_predict_and_check_allergy(monkeypatch: pytest.MonkeyPatch) -> None:
    classes = ["baklava", "firin_sebze", "omlet"]
    monkeypatch.setattr(api_main, "IDX_TO_CLASS_ACTIVE", dict(enumerate(classes)))
    monkeypatch.setattr(api_main, "MODEL", _StubModel(target_idx=0, num_classes=len(classes)))

    pred = asyncio.run(api_main.predict(_make_upload(_sample_jpeg_bytes())))
    assert pred.class_name == "baklava"
    assert len(pred.top5) == 3

    unsafe_res = asyncio.run(
        api_main.check_allergy(_make_upload(_sample_jpeg_bytes()), allergens="Süt,fındık")
    )
    assert unsafe_res.safe is False
    assert len(unsafe_res.warnings) == 2

    safe_res = asyncio.run(
        api_main.check_allergy(_make_upload(_sample_jpeg_bytes()), allergens="balik")
    )
    assert safe_res.safe is True
    assert safe_res.warnings == []
    assert safe_res.unknown_allergens == []

    unknown_res = asyncio.run(
        api_main.check_allergy(_make_upload(_sample_jpeg_bytes()), allergens="kivi")
    )
    assert unknown_res.safe is False
    assert unknown_res.warnings == []
    assert unknown_res.unknown_allergens == ["kivi"]


def test_health_reports_weights_status(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(api_main, "MODEL", _StubModel(target_idx=0, num_classes=3))
    monkeypatch.setattr(api_main, "WEIGHTS_LOADED", False)
    status_fallback = asyncio.run(api_main.health())
    assert status_fallback["status"] == "ok"
    assert status_fallback["model_loaded"] is True
    assert status_fallback["weights_loaded"] is False

    monkeypatch.setattr(api_main, "WEIGHTS_LOADED", True)
    status_ready = asyncio.run(api_main.health())
    assert status_ready["weights_loaded"] is True
    assert "model_name" in status_ready
    assert "num_classes" in status_ready


def test_all_30_classes_covered_in_allergen_mapping() -> None:
    assert len(FALLBACK_CLASSES) == 30
    assert set(DISH_ALLERGENS.keys()) == set(FALLBACK_CLASSES)

    supported = set(SUPPORTED_ALLERGENS)
    for dish, keys in DISH_ALLERGENS.items():
        assert set(keys).issubset(supported), f"Unsupported allergen key in {dish}: {keys}"

    for key in SUPPORTED_ALLERGENS:
        expected = sorted(d for d, tags in DISH_ALLERGENS.items() if key in tags)
        assert ALLERGENS[key] == expected

    # Spot-check warning & safe responses across diverse dishes
    assert len(evaluate_allergens("baklava", ["gluten", "findik"])) == 2
    assert evaluate_allergens("hamsi_tava", ["sut", "avokado"]) == []
    assert len(evaluate_allergens("hamsi_tava", ["balik"])) == 1
    assert len(evaluate_allergens("midye", ["gluten", "balik"])) == 2
    assert evaluate_allergens("firin_sebze", list(SUPPORTED_ALLERGENS)) == []
    assert evaluate_allergens("zeytinyagli_fasulye", list(SUPPORTED_ALLERGENS)) == []


def test_root_ui_and_static_assets_served() -> None:
    client = TestClient(api_main.app)

    root_res = client.get("/")
    assert root_res.status_code == 200
    assert "text/html" in root_res.headers["content-type"]
    assert "ChefAI" in root_res.text

    css_res = client.get("/static/styles.css")
    assert css_res.status_code == 200
    assert "text/css" in css_res.headers["content-type"]

    js_res = client.get("/static/app.js")
    assert js_res.status_code == 200
    assert "javascript" in js_res.headers["content-type"]


def test_all_30_classes_have_complete_turkish_recipes() -> None:
    assert set(RECIPES.keys()) == set(FALLBACK_CLASSES)
    for cls, recipe in RECIPES.items():
        assert recipe["display_name"].strip(), f"Empty display_name for {cls}"
        assert recipe["description"].strip(), f"Empty description for {cls}"
        assert recipe["prep_time_min"] > 0
        assert recipe["cook_time_min"] > 0
        assert len(recipe["ingredients"]) >= 3
        assert len(recipe["steps"]) >= 4


def test_dishes_and_recipes_endpoints() -> None:
    client = TestClient(api_main.app)

    dishes_res = client.get("/dishes")
    assert dishes_res.status_code == 200
    dishes_data = dishes_res.json()
    assert len(dishes_data) == 30
    assert any(d["class_name"] == "baklava" and d["display_name"] == "Baklava" for d in dishes_data)

    baklava_res = client.get("/recipes/baklava")
    assert baklava_res.status_code == 200
    assert baklava_res.json()["display_name"] == "Baklava"

    missing_res = client.get("/recipes/unknown_xyz")
    assert missing_res.status_code == 404


class _UniformStubModel(nn.Module):
    def __init__(self, num_classes: int) -> None:
        super().__init__()
        self.num_classes = num_classes

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        return torch.zeros((x.size(0), self.num_classes), device=x.device)


def test_recognized_and_unrecognized_predictions(monkeypatch: pytest.MonkeyPatch) -> None:
    classes = ["baklava", "firin_sebze", "omlet"]
    monkeypatch.setattr(api_main, "IDX_TO_CLASS_ACTIVE", dict(enumerate(classes)))

    # High-confidence recognized prediction
    monkeypatch.setattr(api_main, "MODEL", _StubModel(target_idx=0, num_classes=len(classes)))
    pred_ok = asyncio.run(api_main.predict(_make_upload(_sample_jpeg_bytes())))
    assert pred_ok.recognized is True
    assert pred_ok.display_name == "Baklava"
    assert pred_ok.recipe is not None
    assert pred_ok.recipe["display_name"] == "Baklava"
    assert pred_ok.message is None

    # Low-confidence unrecognized prediction (confidence = 1/3 < 0.50)
    monkeypatch.setattr(api_main, "MODEL", _UniformStubModel(num_classes=len(classes)))
    pred_unk = asyncio.run(api_main.predict(_make_upload(_sample_jpeg_bytes())))
    assert pred_unk.recognized is False
    assert pred_unk.recipe is None
    assert pred_unk.display_name is None
    assert pred_unk.message is not None and "bulunamadı" in pred_unk.message

    allergy_unk = asyncio.run(
        api_main.check_allergy(_make_upload(_sample_jpeg_bytes()), allergens="balik")
    )
    assert allergy_unk.recognized is False
    assert allergy_unk.safe is False
    assert allergy_unk.recipe is None
    assert allergy_unk.message is not None and "bulunamadı" in allergy_unk.message
