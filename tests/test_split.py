from __future__ import annotations

import importlib
from pathlib import Path

import pytest


def test_split_class_ratios(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    split_mod = importlib.import_module("src.data.06_split")
    raw_dir = tmp_path / "raw"
    processed_dir = tmp_path / "processed"
    class_dir = raw_dir / "baklava"
    class_dir.mkdir(parents=True)

    for idx in range(20):
        (class_dir / f"{idx:06d}.jpg").write_bytes(b"img")

    monkeypatch.setattr(split_mod, "RAW_DIR", raw_dir)
    monkeypatch.setattr(split_mod, "PROCESSED_DIR", processed_dir)

    stats = split_mod.split_class(class_dir)
    assert stats == {"total": 20, "train": 5, "val": 5, "test": 10}

    split_files = {
        split: {p.name for p in (processed_dir / split / "baklava").iterdir()}
        for split in ("train", "val", "test")
    }
    assert len(split_files["train"] & split_files["val"]) == 0
    assert len(split_files["train"] & split_files["test"]) == 0
    assert len(split_files["val"] & split_files["test"]) == 0
