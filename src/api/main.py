"""ChefAI - FastAPI serving (predict + allergy check + Prometheus)."""

from __future__ import annotations

import asyncio
import io
import os
from contextlib import asynccontextmanager
from pathlib import Path
from typing import Any

import torch
from fastapi import FastAPI, File, HTTPException, UploadFile
from PIL import Image
from prometheus_fastapi_instrumentator import Instrumentator
from pydantic import BaseModel

from src.models.config import IDX_TO_CLASS, ModelConfig
from src.models.dataset import get_eval_transforms
from src.models.model import build_model

ALLERGENS: dict[str, list[str]] = {
    "gluten": [
        "avokado_tost",
        "baklava",
        "borek",
        "bulgur_pilavi",
        "domates_corbasi",
        "gozleme",
        "kek",
        "kisir",
        "kofte",
        "kurabiye",
        "lahmacun",
        "manti",
        "mercimek_corbasi",
        "midye",
        "pankek",
        "pirinc_pilavi",
        "pizza",
        "simit",
        "tavuk_suyu_corba",
    ],
    "sut": [
        "baklava",
        "borek",
        "domates_corbasi",
        "gozleme",
        "kek",
        "kofte",
        "kurabiye",
        "manti",
        "omlet",
        "pankek",
        "pirinc_pilavi",
        "pizza",
        "sutlac",
    ],
    "yumurta": [
        "baklava",
        "borek",
        "kek",
        "kofte",
        "kurabiye",
        "manti",
        "omlet",
        "pankek",
        "tavuk_suyu_corba",
    ],
    "et": [
        "borek",
        "etli_nohut",
        "gozleme",
        "karniyarik",
        "kofte",
        "kuru_fasulye",
        "lahmacun",
        "manti",
        "pizza",
        "yaprak_sarma",
    ],
    "tavuk": ["izgara_tavuk", "tavuk_suyu_corba"],
    "avokado": ["avokado_tost"],
    "nohut": ["etli_nohut"],
    "balik": ["hamsi_tava"],
    "findik": ["baklava", "kek", "kurabiye"],
}

MAX_UPLOAD_BYTES = 10 * 1024 * 1024

MODEL: torch.nn.Module | None = None
MODEL_PATH = os.getenv("MODEL_PATH", "models/best_model.pt")
CFG = ModelConfig()
IMAGE_SIZE = CFG.image_size
DEVICE = torch.device("cuda" if torch.cuda.is_available() else "cpu")
TRANSFORM = get_eval_transforms(IMAGE_SIZE)
IDX_TO_CLASS_ACTIVE: dict[int, str] = dict(IDX_TO_CLASS)


@asynccontextmanager
async def lifespan(app: FastAPI):
    global MODEL, IDX_TO_CLASS_ACTIVE
    cfg = ModelConfig()
    path = Path(MODEL_PATH)
    ckpt: dict[str, Any] | None = None
    num_classes = cfg.num_classes

    if path.exists():
        loaded_ckpt = torch.load(path, map_location=DEVICE, weights_only=False)
        if not isinstance(loaded_ckpt, dict):
            raise ValueError(f"Invalid checkpoint format in {path}: expected dict")
        ckpt = loaded_ckpt
        ckpt_classes = ckpt.get("classes")
        if isinstance(ckpt_classes, list) and ckpt_classes:
            IDX_TO_CLASS_ACTIVE = dict(enumerate(ckpt_classes))
            num_classes = len(ckpt_classes)
        else:
            IDX_TO_CLASS_ACTIVE = dict(IDX_TO_CLASS)
            num_classes = int(ckpt.get("num_classes", cfg.num_classes))

    model = build_model(
        model_name=cfg.model_name,
        num_classes=num_classes,
        pretrained=False,
        dropout=cfg.dropout,
    )
    if ckpt is not None:
        model.load_state_dict(ckpt["model_state"])
        print(f"[chefai-api] Model loaded: {path} (val_acc={ckpt.get('val_acc', '?')})")
    else:
        print(f"[chefai-api] WARNING: {path} missing, using random weights")
    MODEL = model.to(DEVICE).eval()
    yield
    MODEL = None


app = FastAPI(title="ChefAI", version="1.0.0", lifespan=lifespan)
Instrumentator().instrument(app).expose(app)


# -------------------------------------------------------------------
# Schemas
# -------------------------------------------------------------------
class Prediction(BaseModel):
    class_name: str
    confidence: float
    top5: list[dict]


class AllergyCheck(BaseModel):
    class_name: str
    confidence: float
    allergens: list[str]
    warnings: list[str]
    safe: bool


# -------------------------------------------------------------------
# Helpers
# -------------------------------------------------------------------
async def _load_image(file: UploadFile) -> Image.Image:
    if file.content_type and not file.content_type.startswith("image/"):
        raise HTTPException(400, "Gecersiz dosya turu (image/* bekleniyor)")
    data = await file.read(MAX_UPLOAD_BYTES + 1)
    if not data:
        raise HTTPException(400, "Bos dosya")
    if len(data) > MAX_UPLOAD_BYTES:
        raise HTTPException(413, "Dosya boyutu cok buyuk (maksimum 10 MB)")
    try:
        return Image.open(io.BytesIO(data)).convert("RGB")
    except Exception as e:
        raise HTTPException(400, f"Gorsel acilamadi: {e}") from e


@torch.no_grad()
def _predict(img: Image.Image) -> Prediction:
    if MODEL is None:
        raise HTTPException(503, "Model yuklu degil")

    if not isinstance(img, Image.Image):
        raise HTTPException(
            400,
            f"Beklenen PIL Image, alinan: {type(img).__name__}",
        )

    transformed = TRANSFORM(img)
    if not isinstance(transformed, torch.Tensor):
        raise HTTPException(
            500,
            f"TRANSFORM tensor dondurmedi: {type(transformed).__name__}",
        )
    if transformed.dim() != 3:
        raise HTTPException(
            500,
            f"Beklenen (C,H,W), alinan: {tuple(transformed.shape)}",
        )

    tensor = transformed.unsqueeze(0).to(DEVICE)
    probs = MODEL(tensor).softmax(dim=1)[0]
    top_k = min(5, int(probs.numel()))
    top5_probs, top5_idx = probs.topk(top_k)
    top5: list[dict[str, Any]] = [
        {"class_name": IDX_TO_CLASS_ACTIVE[int(i)], "confidence": float(p)}
        for p, i in zip(top5_probs, top5_idx, strict=False)
    ]
    best_class = IDX_TO_CLASS_ACTIVE[int(top5_idx[0])]
    best_conf = float(top5_probs[0])
    return Prediction(class_name=best_class, confidence=best_conf, top5=top5)


# -------------------------------------------------------------------
# Endpoints
# -------------------------------------------------------------------
@app.get("/health")
async def health():
    return {
        "status": "ok",
        "model_loaded": MODEL is not None,
        "device": str(DEVICE),
        "model_path": MODEL_PATH,
    }


@app.post("/predict", response_model=Prediction)
async def predict(file: UploadFile = File(...)):
    img = await _load_image(file)
    # CPU/GPU-bound islemi event loop'u bloklamadan thread'e devret
    return await asyncio.to_thread(_predict, img)


def _normalize_allergen_key(key: str) -> str:
    tr_map = str.maketrans("çğıöşüÇĞİÖŞÜ", "cgiosuCGIOSU")
    return key.translate(tr_map).strip().lower()


@app.post("/check-allergy", response_model=AllergyCheck)
async def check_allergy(file: UploadFile = File(...), allergens: str = ""):
    """allergens: 'gluten,sut' gibi virgulle ayrilmis liste"""
    img = await _load_image(file)
    pred = await asyncio.to_thread(_predict, img)
    user_allergens = [a.strip() for a in allergens.split(",") if a.strip()]

    warnings: list[str] = []
    for raw_a in user_allergens:
        norm_a = _normalize_allergen_key(raw_a)
        if norm_a not in ALLERGENS:
            warnings.append(f"Alerjen '{raw_a}' izlenen alerjenler listesinde bulunmuyor")
        elif pred.class_name in ALLERGENS[norm_a]:
            warnings.append(f"'{pred.class_name}' {raw_a} icerebilir")

    return AllergyCheck(
        class_name=pred.class_name,
        confidence=pred.confidence,
        allergens=user_allergens,
        warnings=warnings,
        safe=len(warnings) == 0,
    )
