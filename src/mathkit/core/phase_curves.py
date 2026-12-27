"""Фазові криві автономних систем: періоди, намотка тора, замикання; затемнення, заставка,
цикли генераторів, розділення кільця потоком."""

from __future__ import annotations

import math
from collections.abc import Callable

import numpy as np

# ── Періоди й намотки ─────────────────────────────────────────────────────────────────────


def period_defect(f: Callable, period: float, samples) -> float:
    """max |f(t + T) − f(t)|: нуль ⇔ T — період (на вибраних точках)."""
    t = np.asarray(samples, dtype=float)
    return float(np.abs(f(t + period) - f(t)).max())


def two_springs(t, ratio: float, amplitudes=(1.0, 1.0), phase: float = 0.0) -> np.ndarray:
    """Стан (x₁, ẋ₁, x₂, ẋ₂) системи ẍ₁ = −x₁, ẍ₂ = −ratio²·x₂."""
    t = np.asarray(t, dtype=float)
    a, b = amplitudes
    return np.stack(
        [
            a * np.cos(t),
            -a * np.sin(t),
            b * np.cos(ratio * t + phase),
            -b * ratio * np.sin(ratio * t + phase),
        ]
    )


def torus_winding(t, ratio: float, big: float = 1.0, small: float = 0.42) -> np.ndarray:
    """Крива (t, ratio·t) на торі в ℝ³."""
    u, w = np.asarray(t, dtype=float), ratio * np.asarray(t, dtype=float)
    r = big + small * np.cos(w)
    return np.stack([r * np.cos(u), r * np.sin(u), small * np.sin(w)])


def largest_gap(ratio: float, count: int) -> float:
    """Найбільша прогалина між точками k·ratio mod 1, k < count, на колі."""
    x = np.sort(np.arange(count) * ratio % 1)
    return float(np.diff(np.append(x, x[0] + 1)).max())


# ── Задачі ────────────────────────────────────────────────────────────────────────────────

SYNODIC, DRACONIC, ANOMALISTIC = 29.530589, 27.212221, 27.554550


def near_returns(a: float, b: float, limit: int) -> list[tuple[int, int, float]]:
    """Рекорди: k періодів a близькі до n періодів b; список (k, n, ka − nb)."""
    best, out = math.inf, []
    for k in range(1, limit + 1):
        n = round(k * a / b)
        gap = k * a - n * b
        if abs(gap) < best:
            best = abs(gap)
            out.append((k, n, gap))
    return out


def bounce(n, start: int, size: int) -> np.ndarray:
    """Координата точки, що рухається кроком 1 і відбивається від стінок 0 і size."""
    return size - np.abs((np.asarray(n) + start) % (2 * size) - size)


def corner_time(x0: int, y0: int, width: int, height: int) -> int | None:
    """Через скільки кроків точка потрапить у кут прямокутника (None — ніколи)."""
    g = math.gcd(width, height)
    if (x0 - y0) % g:
        return None
    for i in range(1, height // g + 1):
        n = i * width - x0 % width
        if (n + y0) % height == 0:
            return n
    return None


def tail_and_cycle(step: Callable[[int], int], start: int) -> tuple[int, int]:
    """Довжина хвоста й циклу послідовності s ↦ step(s) (два вказівники Флойда)."""
    slow, fast = step(start), step(step(start))
    while slow != fast:
        slow, fast = step(slow), step(step(fast))
    tail, slow = 0, start
    while slow != fast:
        slow, fast, tail = step(slow), step(fast), tail + 1
    cycle, fast = 1, step(slow)
    while slow != fast:
        fast, cycle = step(fast), cycle + 1
    return tail, cycle


def lift(points: np.ndarray, t: float, level: float = 2.5) -> np.ndarray:
    """Потік ẋ = 0, ẏ = 0, ż = x² + y² − level, що розділяє круг і кільце."""
    x, y = points
    return np.stack([x, y, t * (x**2 + y**2 - level)])
