"""Optuna hyperparameter optimization compatible with 2 GB VRAM GPUs.

Usage:
    poetry run python -m src.models.23_tune --n-trials 5 --timeout 3600
"""

from __future__ import annotations

import argparse
import gc
import time

import mlflow
import optuna
import torch
from torch.amp import GradScaler
from torch.optim import AdamW
from torch.optim.lr_scheduler import CosineAnnealingLR

from src.models.config import CLASS_TO_IDX, MODELS_DIR, ModelConfig, TrainConfig
from src.models.dataset import create_split_loader
from src.models.engine import evaluate, set_seed, train_one_epoch
from src.models.model import build_model, get_device

HPO_EPOCHS = 5


def objective(trial: optuna.Trial, cfg: TrainConfig, device: torch.device) -> float:
    """Evaluate a single Optuna hyperparameter trial."""
    lr = trial.suggest_float("lr", 1e-4, 3e-3, log=True)
    weight_decay = trial.suggest_float("weight_decay", 1e-6, 1e-3, log=True)
    batch_size = int(trial.suggest_categorical("batch_size", [4, 6, 8]))
    dropout = trial.suggest_float("dropout", 0.1, 0.4)

    model_cfg = ModelConfig()
    set_seed(cfg.seed)
    train_loader = None
    val_loader = None
    model = None
    optimizer = None
    scaler = None

    try:
        _, train_loader = create_split_loader(
            cfg.data_dir,
            "train",
            CLASS_TO_IDX,
            batch_size,
            is_train=True,
            num_workers=cfg.num_workers,
            pin_memory=cfg.pin_memory,
            image_size=model_cfg.image_size,
        )
        _, val_loader = create_split_loader(
            cfg.data_dir,
            "val",
            CLASS_TO_IDX,
            batch_size,
            is_train=False,
            num_workers=cfg.num_workers,
            pin_memory=cfg.pin_memory,
            image_size=model_cfg.image_size,
        )

        model = build_model(
            model_name=model_cfg.model_name,
            num_classes=model_cfg.num_classes,
            pretrained=True,
            dropout=dropout,
        ).to(device)
        criterion = torch.nn.CrossEntropyLoss(label_smoothing=cfg.label_smoothing)
        optimizer = AdamW(model.parameters(), lr=lr, weight_decay=weight_decay)
        scheduler = CosineAnnealingLR(optimizer, T_max=HPO_EPOCHS)
        scaler = GradScaler(device.type) if cfg.mixed_precision and device.type == "cuda" else None

        best_val_acc = 0.0
        for epoch in range(HPO_EPOCHS):
            train_one_epoch(
                model,
                train_loader,
                criterion,
                optimizer,
                scaler,
                device,
                cfg.grad_accum_steps,
                use_mixup=True,
            )
            _, val_acc = evaluate(model, val_loader, criterion, device)
            scheduler.step()
            best_val_acc = max(best_val_acc, val_acc)
            trial.report(val_acc, epoch)
            if trial.should_prune():
                raise optuna.TrialPruned()

        return best_val_acc
    finally:
        del model, optimizer, scaler, train_loader, val_loader
        gc.collect()
        if device.type == "cuda":
            torch.cuda.empty_cache()


def main() -> None:
    parser = argparse.ArgumentParser(description="Run Optuna hyperparameter tuning.")
    parser.add_argument("--n-trials", type=int, default=20)
    parser.add_argument("--timeout", type=int, default=3600)
    args = parser.parse_args()

    cfg = TrainConfig()
    device = get_device()
    print(f"Device: {device}")
    if device.type == "cuda":
        print(f"GPU: {torch.cuda.get_device_name(0)}")

    mlflow.set_tracking_uri(cfg.mlflow_tracking_uri)
    mlflow.set_experiment(f"{cfg.mlflow_experiment}-optuna")

    run_name = f"optuna-hpo-{int(time.time())}"
    with mlflow.start_run(run_name=run_name):
        study = optuna.create_study(
            direction="maximize",
            pruner=optuna.pruners.MedianPruner(n_startup_trials=5, n_warmup_steps=1),
        )
        study.optimize(
            lambda t: objective(t, cfg, device),
            n_trials=args.n_trials,
            timeout=args.timeout,
        )

        completed = [t for t in study.trials if t.state == optuna.trial.TrialState.COMPLETE]
        if not completed:
            print("\nNo completed trials finished.")
            return

        print(f"\nBest trial: {study.best_trial.number}")
        print(f"Best val_acc: {study.best_value:.4f}")
        for k, v in study.best_params.items():
            print(f"  {k}: {v}")

        mlflow.log_params(study.best_params)
        mlflow.log_metric("best_val_acc", study.best_value)

        MODELS_DIR.mkdir(parents=True, exist_ok=True)
        best_config_path = MODELS_DIR / "best_hyperparams.txt"
        with best_config_path.open("w", encoding="utf-8") as f:
            f.write(f"# Optuna best trial: {study.best_trial.number}\n")
            f.write(f"# Best val_acc: {study.best_value:.4f}\n")
            f.write(f"# HPO epochs: {HPO_EPOCHS}, label_smoothing={cfg.label_smoothing}\n")
            for k, v in study.best_params.items():
                f.write(f"{k} = {v}\n")
        print(f"Saved: {best_config_path}")

        mlflow.log_artifact(str(best_config_path), artifact_path="hyperparams")


if __name__ == "__main__":
    main()
