"""ChefAI - FastAPI serving (predict + allergy check + Prometheus)."""

from __future__ import annotations

import asyncio
import os
from collections.abc import AsyncIterator
from contextlib import asynccontextmanager
from pathlib import Path
from typing import Any

import torch
from fastapi import FastAPI, File, UploadFile
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from PIL import Image
from prometheus_fastapi_instrumentator import Instrumentator
from pydantic import BaseModel, Field

from src.api.allergens import (
    ALLERGENS,
    evaluate_allergens,
    find_unknown_allergens,
    parse_allergens,
)
from src.api.service import (
    MAX_UPLOAD_BYTES,
    InferenceContext,
    ModelLoadSpec,
    decode_upload_image,
    initialize_model,
    predict_image,
)
from src.models.config import CLASSES, IDX_TO_CLASS, ModelConfig
from src.models.dataset import get_eval_transforms
from src.models.model import get_device
from src.utils import DEFAULT_CHECKPOINT_PATH

MODEL: torch.nn.Module | None = None
WEIGHTS_LOADED: bool = False
MODEL_PATH = os.getenv("MODEL_PATH", str(DEFAULT_CHECKPOINT_PATH))
MODEL_NAME_ACTIVE: str = ModelConfig().model_name
IMAGE_SIZE = ModelConfig().image_size
DEVICE = get_device()
TRANSFORM = get_eval_transforms(IMAGE_SIZE)
IDX_TO_CLASS_ACTIVE: dict[int, str] = dict(IDX_TO_CLASS)
STATIC_DIR: Path = Path(__file__).resolve().parent / "static"


def _parse_cors_origins(raw: str) -> list[str]:
    origins = [origin.strip() for origin in raw.split(",") if origin.strip()]
    return origins if origins else ["*"]


CORS_ORIGINS: list[str] = _parse_cors_origins(os.getenv("CORS_ORIGINS", "*"))


@asynccontextmanager
async def lifespan(app: FastAPI) -> AsyncIterator[None]:
    """Manage model lifecycle across FastAPI startup and shutdown."""
    global MODEL, WEIGHTS_LOADED, IDX_TO_CLASS_ACTIVE, MODEL_NAME_ACTIVE
    spec = ModelLoadSpec(
        model_path=Path(MODEL_PATH),
        cfg=ModelConfig(),
        fallback_classes=CLASSES,
        device=DEVICE,
    )
    model, idx_to_class, val_acc, model_name = initialize_model(spec)
    MODEL = model
    WEIGHTS_LOADED = val_acc is not None
    IDX_TO_CLASS_ACTIVE = idx_to_class
    MODEL_NAME_ACTIVE = model_name
    if WEIGHTS_LOADED:
        print(
            f"[chefai-api] Model loaded: {spec.model_path} "
            f"(model={MODEL_NAME_ACTIVE}, classes={len(IDX_TO_CLASS_ACTIVE)}, val_acc={val_acc})"
        )
    else:
        print(f"[chefai-api] WARNING: {spec.model_path} missing, using random weights")
    yield
    MODEL = None
    WEIGHTS_LOADED = False


app = FastAPI(title="ChefAI", version="1.0.0", lifespan=lifespan)
app.add_middleware(
    CORSMiddleware,
    allow_origins=CORS_ORIGINS,
    allow_credentials="*" not in CORS_ORIGINS,
    allow_methods=["*"],
    allow_headers=["*"],
)
if STATIC_DIR.is_dir():
    app.mount("/static", StaticFiles(directory=STATIC_DIR), name="static")
Instrumentator().instrument(app).expose(app)


@app.get("/", include_in_schema=False)
async def root_ui() -> FileResponse:
    """Serve the interactive ChefAI web frontend."""
    return FileResponse(STATIC_DIR / "index.html")


class Prediction(BaseModel):
    """Prediction response schema."""

    class_name: str
    confidence: float
    top5: list[dict[str, Any]]


class AllergyCheck(BaseModel):
    """Allergy check response schema."""

    class_name: str
    confidence: float
    allergens: list[str]
    warnings: list[str]
    unknown_allergens: list[str] = Field(default_factory=list)
    safe: bool


async def _load_image(file: UploadFile) -> Image.Image:
    return await decode_upload_image(file, max_bytes=MAX_UPLOAD_BYTES)


def _predict(img: Image.Image) -> Prediction:
    ctx = InferenceContext(
        idx_to_class=IDX_TO_CLASS_ACTIVE,
        transform=TRANSFORM,
        device=DEVICE,
    )
    result = predict_image(img, MODEL, ctx)
    return Prediction(
        class_name=result.class_name,
        confidence=result.confidence,
        top5=result.top5,
    )


@app.get("/health")
async def health() -> dict[str, Any]:
    """Return service and model readiness status."""
    return {
        "status": "ok",
        "model_loaded": MODEL is not None,
        "weights_loaded": WEIGHTS_LOADED,
        "model_name": MODEL_NAME_ACTIVE,
        "num_classes": len(IDX_TO_CLASS_ACTIVE),
        "device": str(DEVICE),
        "model_path": MODEL_PATH,
    }


@app.post("/predict", response_model=Prediction)
async def predict(file: UploadFile = File(...)) -> Prediction:
    """Predict food class and top-5 probabilities from image."""
    img = await _load_image(file)
    return await asyncio.to_thread(_predict, img)


@app.post("/check-allergy", response_model=AllergyCheck)
async def check_allergy(file: UploadFile = File(...), allergens: str = "") -> AllergyCheck:
    """Predict dish and check against comma-separated allergens."""
    img = await _load_image(file)
    pred = await asyncio.to_thread(_predict, img)
    user_allergens = parse_allergens(allergens)
    warnings = evaluate_allergens(pred.class_name, user_allergens, allergen_map=ALLERGENS)
    unknown_allergens = find_unknown_allergens(user_allergens, allergen_map=ALLERGENS)
    return AllergyCheck(
        class_name=pred.class_name,
        confidence=pred.confidence,
        allergens=user_allergens,
        warnings=warnings,
        unknown_allergens=unknown_allergens,
        safe=len(warnings) == 0 and len(unknown_allergens) == 0,
    )
