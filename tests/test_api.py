from __future__ import annotations

import asyncio
import io

import pytest
import torch
import torch.nn as nn
from fastapi import HTTPException, UploadFile
from PIL import Image
from starlette.datastructures import Headers

from src.api import main as api_main
from src.api.allergens import normalize_allergen_key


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
