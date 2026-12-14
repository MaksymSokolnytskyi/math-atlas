"""Стискаючі відображення та ітерації Пікара (Banach fixed-point theorem).

Нехай (E, d) — повний метричний простір, f: E → E, d(f(x), f(y)) ≤ k·d(x, y), 0 ≤ k < 1.
Тоді f має єдину нерухому точку x*, і для x_{n+1} = f(x_n):

    a priori:      d(x_n, x*) ≤ kⁿ/(1−k) · d(x_0, x_1)
    a posteriori:  d(x_n, x*) ≤ k/(1−k) · d(x_{n−1}, x_n)
"""

from __future__ import annotations

import math
from collections.abc import Callable
from dataclasses import dataclass
from typing import Any

import numpy as np

Metric = Callable[[Any, Any], float]


def euclidean(x: Any, y: Any) -> float:
    return float(np.linalg.norm(np.asarray(x, dtype=float) - np.asarray(y, dtype=float)))


def _check_k(k: float) -> None:
    if not 0.0 <= k < 1.0:
        raise ValueError(f"константа стиснення має бути в [0, 1), отримано k={k}")


def orbit(f: Callable[[Any], Any], x0: Any, n: int) -> list[Any]:
    """[x_0, x_1, …, x_n], де x_{i+1} = f(x_i)."""
    xs = [x0]
    for _ in range(n):
        xs.append(f(xs[-1]))
    return xs


def a_priori_bound(k: float, d01: float, n: int | np.ndarray) -> float | np.ndarray:
    """Оцінка d(x_n, x*) ≤ kⁿ/(1−k)·d(x_0, x_1) — відома ще до початку ітерацій."""
    _check_k(k)
    return np.power(k, n) / (1.0 - k) * d01


def a_posteriori_bound(k: float, d_last_step: float) -> float:
    """Оцінка d(x_n, x*) ≤ k/(1−k)·d(x_{n−1}, x_n) — за останнім кроком."""
    _check_k(k)
    return k / (1.0 - k) * d_last_step


def iterations_needed(k: float, d01: float, eps: float) -> int:
    """Найменше n, для якого a priori оцінка ≤ eps."""
    _check_k(k)
    if d01 == 0.0 or d01 / (1.0 - k) <= eps:
        return 0
    if k == 0.0:
        return 1
    return math.ceil(math.log(eps * (1.0 - k) / d01) / math.log(k))


@dataclass(frozen=True)
class FixedPointResult:
    x: Any
    iterations: int
    converged: bool
    orbit: list[Any]


def solve(
    f: Callable[[Any], Any],
    x0: Any,
    *,
    k: float,
    tol: float = 1e-12,
    max_iter: int = 10_000,
    dist: Metric = euclidean,
) -> FixedPointResult:
    """Ітерації Пікара з гарантованою (a posteriori) зупинкою: d(x_n, x*) ≤ tol."""
    _check_k(k)
    xs = [x0]
    for n in range(1, max_iter + 1):
        xs.append(f(xs[-1]))
        if a_posteriori_bound(k, dist(xs[-2], xs[-1])) <= tol:
            return FixedPointResult(xs[-1], n, True, xs)
    return FixedPointResult(xs[-1], max_iter, False, xs)
