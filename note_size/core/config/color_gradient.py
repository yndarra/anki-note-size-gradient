"""Gradient between color levels (Note Size Gradient).

Each level's color is anchored at the level's Min Size (the first level at 0 B).
A size between two anchors gets a color blended between them; the blend fraction is
taken on a logarithmic scale, so 100 KB vs 900 KB differ as clearly as 1 KB vs 9 KB.
This is the same formula as in the Deck Size Column add-on, so both look alike.

Pure functions without Anki imports: covered by tests/core/config/test_color_gradient.py.
"""
import math
from typing import Optional

Rgb = tuple[int, int, int]
Stop = tuple[int, Rgb]  # (size in bytes, color)


def blend(a: Rgb, b: Rgb, t: float) -> Rgb:
    t = min(max(t, 0.0), 1.0)
    return (round(a[0] + (b[0] - a[0]) * t),
            round(a[1] + (b[1] - a[1]) * t),
            round(a[2] + (b[2] - a[2]) * t))


def gradient_color(size: int, stops: list[Stop]) -> Optional[Rgb]:
    """Color for the size; stops must be sorted by size. None if there are no stops."""
    if not stops:
        return None
    if size <= stops[0][0]:
        return stops[0][1]
    for (lo_size, lo_rgb), (hi_size, hi_rgb) in zip(stops, stops[1:]):
        if size >= hi_size:
            continue
        lo: float = math.log(max(lo_size, 1))
        hi: float = math.log(max(hi_size, 1))
        t: float = (math.log(max(size, 1)) - lo) / (hi - lo) if hi > lo else 1.0
        return blend(lo_rgb, hi_rgb, t)
    return stops[-1][1]


def to_hex(rgb: Rgb) -> str:
    return "#%02x%02x%02x" % rgb


def is_dark(rgb: Rgb) -> bool:
    """Dark background → light text (same threshold as Deck Size Column)."""
    return 0.299 * rgb[0] + 0.587 * rgb[1] + 0.114 * rgb[2] < 140
