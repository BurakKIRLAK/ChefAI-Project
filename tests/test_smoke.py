from __future__ import annotations


def test_src_importable() -> None:
    import src

    assert src is not None
