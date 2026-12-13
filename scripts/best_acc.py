"""Inspect best local checkpoint and top MLflow runs.

Usage:
    poetry run python scripts/best_acc.py
    make best-acc
"""

from __future__ import annotations

from src.models.config import TrainConfig
from src.utils import DEFAULT_CHECKPOINT_PATH

CHECKPOINT = DEFAULT_CHECKPOINT_PATH
CFG = TrainConfig()

print("=== Local checkpoint (models/best_model.pt) ===")
if CHECKPOINT.exists():
    try:
        from src.models.model import load_checkpoint_dict

        ckpt = load_checkpoint_dict(CHECKPOINT, map_location="cpu")
        size_mb = CHECKPOINT.stat().st_size / 1024 / 1024
        acc = ckpt.get("val_acc", 0)
        epoch = ckpt.get("epoch", 0) + 1
        num_classes = ckpt.get("num_classes", "?")
        print(f"  Size        : {size_mb:.1f} MB")
        print(f"  Epoch       : {epoch}")
        print(f"  Num classes : {num_classes}")
        print(f"  Best val_acc: {acc:.4f} ({acc * 100:.2f}%)")
    except Exception as e:
        print(f"  ERROR: {e}")
else:
    print("  NOT FOUND (no checkpoint saved yet)")

print()
print("=== MLflow top 5 runs ===")
try:
    from mlflow.tracking import MlflowClient

    client = MlflowClient(CFG.mlflow_tracking_uri)
    exp = client.get_experiment_by_name(CFG.mlflow_experiment)
    if exp is None:
        print("  (experiment not found)")
    else:
        runs = client.search_runs(
            [exp.experiment_id],
            order_by=["metrics.best_val_acc DESC"],
            max_results=5,
        )
        if not runs:
            print("  (no runs found)")
        else:
            for i, r in enumerate(runs, 1):
                acc = r.data.metrics.get("best_val_acc", 0)
                status = r.info.status
                rid = r.info.run_id[:8]
                print(f"  {i}. {rid} | best_val_acc={acc * 100:.2f}% | {status}")
except Exception:
    print("  MLflow unreachable (run `make docker-up`)")
