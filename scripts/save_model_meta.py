"""Save trained checkpoint metadata as JSON."""

from __future__ import annotations

import argparse
import hashlib
import json
from datetime import datetime
from pathlib import Path

from src.models.config import CLASSES, ModelConfig
from src.models.model import load_checkpoint_dict
from src.utils import (
    DEFAULT_CHECKPOINT_PATH,
    MODELS_DIR,
    PROCESSED_DIR,
    SPLITS,
    count_images,
    list_class_dirs,
)


def _collect_split_counts() -> dict[str, int]:
    counts: dict[str, int] = {}
    for split in SPLITS:
        split_dir = PROCESSED_DIR / split
        if not split_dir.exists():
            counts[f"{split}_samples"] = 0
            continue
        counts[f"{split}_samples"] = sum(count_images(c) for c in list_class_dirs(split_dir))
    return counts


def main() -> None:
    parser = argparse.ArgumentParser(description="Export checkpoint metadata to JSON.")
    parser.add_argument("--checkpoint", type=str, default=str(DEFAULT_CHECKPOINT_PATH))
    parser.add_argument("--output", type=str, default=str(MODELS_DIR / "best_model_meta.json"))
    args = parser.parse_args()

    ckpt_path = Path(args.checkpoint)
    if not ckpt_path.exists():
        raise FileNotFoundError(f"Checkpoint not found: {ckpt_path}")

    ckpt = load_checkpoint_dict(ckpt_path, map_location="cpu")
    sha = hashlib.sha256(ckpt_path.read_bytes()).hexdigest()[:16]
    model_cfg = ModelConfig()
    split_counts = _collect_split_counts()
    classes = ckpt.get("classes", CLASSES)

    meta = {
        "checkpoint_file": str(ckpt_path),
        "checkpoint_size_mb": round(ckpt_path.stat().st_size / 1024 / 1024, 2),
        "checkpoint_sha256_16": sha,
        "saved_at": datetime.now().isoformat(),
        "model": model_cfg.model_name,
        "best_epoch": int(ckpt.get("epoch", 0)) + 1,
        "best_val_acc": float(ckpt.get("val_acc", 0.0)),
        "train_acc": float(ckpt.get("train_acc", 0.0)),
        "num_classes": int(ckpt.get("num_classes", len(classes))),
        "classes": classes,
        "data": {
            **split_counts,
            "split_ratio": "25/25/50",
        },
    }

    out_path = Path(args.output)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(json.dumps(meta, indent=2, ensure_ascii=False), encoding="utf-8")
    print(f"Saved: {out_path}")


if __name__ == "__main__":
    main()
