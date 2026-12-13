"""Allergen lookup and dish safety evaluation logic."""

from __future__ import annotations

from collections.abc import Mapping, Sequence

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

_TR_ASCII_MAP = str.maketrans("çğıöşüÇĞİÖŞÜ", "cgiosuCGIOSU")


def normalize_allergen_key(key: str) -> str:
    """Normalize Turkish allergen input to ASCII lowercase."""
    return key.translate(_TR_ASCII_MAP).strip().lower()


def parse_allergens(raw_allergens: str) -> list[str]:
    """Split comma-separated allergen query string."""
    return [item.strip() for item in raw_allergens.split(",") if item.strip()]


def _iter_unique_allergens(user_allergens: Sequence[str]) -> list[tuple[str, str]]:
    items: list[tuple[str, str]] = []
    seen_keys: set[str] = set()
    for raw_item in user_allergens:
        norm_key = normalize_allergen_key(raw_item)
        if not norm_key or norm_key in seen_keys:
            continue
        seen_keys.add(norm_key)
        items.append((raw_item, norm_key))
    return items


def evaluate_allergens(
    dish_class: str,
    user_allergens: Sequence[str],
    allergen_map: Mapping[str, Sequence[str]] = ALLERGENS,
) -> list[str]:
    """Return deduplicated allergen warnings for predicted dish class."""
    warnings: list[str] = []
    for raw_item, norm_key in _iter_unique_allergens(user_allergens):
        if norm_key in allergen_map and dish_class in allergen_map[norm_key]:
            warnings.append(f"'{dish_class}' may contain {raw_item}")
    return warnings


def find_unknown_allergens(
    user_allergens: Sequence[str],
    allergen_map: Mapping[str, Sequence[str]] = ALLERGENS,
) -> list[str]:
    """Return user-supplied allergens missing from the tracked allergen map."""
    return [
        raw_item
        for raw_item, norm_key in _iter_unique_allergens(user_allergens)
        if norm_key not in allergen_map
    ]
