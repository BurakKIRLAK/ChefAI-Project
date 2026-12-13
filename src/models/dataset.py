"""PyTorch Dataset and image transforms."""

from __future__ import annotations

from pathlib import Path
from typing import Any

import torch
from PIL import Image
from torch.utils.data import DataLoader, Dataset
from torchvision import transforms

from src.utils import IMAGE_EXTENSIONS

IMAGENET_MEAN = [0.485, 0.456, 0.406]
IMAGENET_STD = [0.229, 0.224, 0.225]
VALID_EXT = IMAGE_EXTENSIONS - {".gif"}


def get_train_transforms(image_size: int = 224) -> transforms.Compose:
    return transforms.Compose(
        [
            transforms.RandomResizedCrop(image_size, scale=(0.70, 1.0)),
            transforms.RandomHorizontalFlip(p=0.5),
            transforms.RandomRotation(10),
            transforms.ColorJitter(brightness=0.3, contrast=0.3, saturation=0.3),
            transforms.ToTensor(),
            transforms.Normalize(mean=IMAGENET_MEAN, std=IMAGENET_STD),
            transforms.RandomErasing(p=0.15, scale=(0.02, 0.15)),
        ]
    )


def get_eval_transforms(image_size: int = 224) -> transforms.Compose:
    return transforms.Compose(
        [
            transforms.Resize(int(image_size * 1.14)),
            transforms.CenterCrop(image_size),
            transforms.ToTensor(),
            transforms.Normalize(mean=IMAGENET_MEAN, std=IMAGENET_STD),
        ]
    )


class FoodDataset(Dataset):
    def __init__(
        self,
        root: Path,
        split: str,
        class_to_idx: dict[str, int],
        transform=None,
        image_size: int = 224,
    ):
        self.root = Path(root) / split
        self.class_to_idx = class_to_idx
        self.transform = transform
        self.image_size = image_size
        self.samples: list[tuple[Path, int]] = []

        if not self.root.exists():
            raise FileNotFoundError(f"Split directory not found: {self.root}")

        for class_name, label in class_to_idx.items():
            class_dir = self.root / class_name
            if not class_dir.exists():
                continue
            for img_path in sorted(class_dir.iterdir()):
                if img_path.is_file() and img_path.suffix.lower() in VALID_EXT:
                    self.samples.append((img_path, label))

    def __len__(self) -> int:
        return len(self.samples)

    def __getitem__(self, idx: int):
        path, label = self.samples[idx]
        try:
            with Image.open(path) as img:
                if img.mode != "RGB":
                    img = img.convert("RGB")
                elif self.transform is None:
                    # Force pixel decode before context closes
                    img.load()
                if self.transform:
                    return self.transform(img), label
                return img, label
        except Exception:
            # Broken image skipped via -1 label
            return torch.zeros(3, self.image_size, self.image_size), -1


def create_split_loader(
    data_dir: Path,
    split: str,
    class_to_idx: dict[str, int],
    batch_size: int,
    *,
    is_train: bool = False,
    num_workers: int = 1,
    pin_memory: bool = False,
    image_size: int = 224,
    shuffle: bool | None = None,
    drop_last: bool | None = None,
) -> tuple[FoodDataset, DataLoader[Any]]:
    """Build FoodDataset and configured DataLoader for a split."""
    transform = get_train_transforms(image_size) if is_train else get_eval_transforms(image_size)
    dataset = FoodDataset(data_dir, split, class_to_idx, transform, image_size=image_size)
    persistent = num_workers > 0
    prefetch = 2 if num_workers > 0 else None
    loader: DataLoader[Any] = DataLoader(
        dataset,
        batch_size=batch_size,
        shuffle=is_train if shuffle is None else shuffle,
        drop_last=is_train if drop_last is None else drop_last,
        num_workers=num_workers,
        pin_memory=pin_memory,
        persistent_workers=persistent,
        prefetch_factor=prefetch,
    )
    return dataset, loader
