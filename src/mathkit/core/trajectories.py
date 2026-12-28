"""Траєкторії автономної системи на сітці часу: метод Рунге — Кутти зі сталим числом підкроків."""

from __future__ import annotations

import itertools
from collections.abc import Callable, Sequence

import numpy as np


def trajectory(
    field: Callable, start: Sequence, times: Sequence[float], sub: int = 8
) -> np.ndarray:
    """φ(t) для ẋ = field(x), φ(times[0]) = start. Форма: форма start + (len(times),)."""
    x = np.asarray(start, dtype=float)
    out = [x]
    for a, b in itertools.pairwise(times):
        h = (b - a) / sub
        for _ in range(sub):
            k1 = field(x)
            k2 = field(x + h / 2 * k1)
            k3 = field(x + h / 2 * k2)
            k4 = field(x + h * k3)
            x = x + h / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
        out.append(x)
    return np.stack(out, axis=-1)
