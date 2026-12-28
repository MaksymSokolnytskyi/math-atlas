"""Експонента оператора рядом: часткові суми й залишок, зсув многочлена, квазімногочлени;
ліфт із обмеженим ривком, градієнтна лінза, похідна на краю сітки, ланцюжок однакових етапів."""

from __future__ import annotations

import math
from collections.abc import Sequence

import numpy as np

# ── Ряд ───────────────────────────────────────────────────────────────────────────────────


def partial_sum(a: np.ndarray, m: int) -> np.ndarray:
    """S_m(A) = E + A + … + Aᵐ/m!."""
    term = np.eye(len(a))
    total = term.copy()
    for k in range(1, m + 1):
        term = term @ a / k
        total = total + term
    return total


def tail_bound(norm: float, m: int) -> float:
    """Оцінка ‖e^A − S_m(A)‖ при ‖A‖ ≤ norm < m + 2: геометрична прогресія замість хвоста."""
    return norm ** (m + 1) / math.factorial(m + 1) / (1 - norm / (m + 2))


def nilpotent_exp(a: np.ndarray) -> np.ndarray:
    """Для нільпотентного A порядку n ряд обривається на Aⁿ⁻¹."""
    return partial_sum(a, len(a) - 1)


# ── Многочлени й квазімногочлени ──────────────────────────────────────────────────────────


def jordan_block(rate: float, n: int) -> np.ndarray:
    """Матриця d/dx у базисі e^{λx}·xᵏ/k!, k < n: λ на діагоналі, 1 над нею."""
    return rate * np.eye(n) + np.eye(n, k=1)


def jordan_exp(rate: float, n: int, t: float) -> np.ndarray:
    """e^{tJ}: елемент (i, j) — e^{λt}·t^{j−i}/(j − i)!."""
    m = np.zeros((n, n))
    for i in range(n):
        for j in range(i, n):
            m[i, j] = t ** (j - i) / math.factorial(j - i)
    return math.exp(rate * t) * m


def quasi_value(coef: Sequence[float], rate: float, x):
    """Σ cₖ xᵏ/k! · e^{λx}."""
    x = np.asarray(x, dtype=float)
    return np.exp(rate * x) * sum(c * x**k / math.factorial(k) for k, c in enumerate(coef))


# ── Задачі ────────────────────────────────────────────────────────────────────────────────


def lift(
    height: float, accel: float, jerk: float
) -> tuple[float, float, list[tuple[float, float]]]:
    """Найшвидша поїздка з |a| ≤ accel, |a′| ≤ jerk (розгін досягає accel).

    Повертає повний час, найбільшу швидкість і відрізки (ривок, тривалість).
    """
    s = accel / jerk
    hold = (-3 * s + math.sqrt(s * s + 4 * height / accel)) / 2
    if hold < 0:
        raise ValueError("замалий шлях: прискорення не встигає вирости до межі")
    parts = [(jerk, s), (0.0, hold), (-jerk, 2 * s), (0.0, hold), (jerk, s)]
    return 4 * s + 2 * hold, accel * (s + hold), parts


def lift_state(t: float, parts: Sequence[tuple[float, float]]) -> np.ndarray:
    """(x, x′, x″, x‴) у момент t: добуток експонент нільпотентного оператора."""
    state = np.zeros(4)
    for jerk, length in parts:
        if t < 0:
            break
        state[3] = jerk
        step = min(t, length)
        state = jordan_exp(0.0, 4, step) @ state
        t -= length
    return state


def rod(g: float, n0: float, length: float) -> np.ndarray:
    """Градієнтний стрижень: стан (r, n·r′), r″ = −g²r."""
    c, s = math.cos(g * length), math.sin(g * length)
    return np.array([[c, s / (n0 * g)], [-n0 * g * s, c]])


def gap(length: float) -> np.ndarray:
    """Повітря: r росте лінійно — експонента нільпотентної матриці."""
    return np.array([[1.0, length], [0.0, 1.0]])


def working_distance(g: float, n0: float, length: float) -> float:
    """Де за стрижнем збирається паралельний пучок."""
    m = rod(g, n0, length)
    return -m[0, 0] / m[1, 0]


def edge_derivative(n: int) -> list[float]:
    """Коефіцієнти f′(0)·h за значеннями f(0), f(h), …, f((n−1)h): hD = ln(E + Δ) = Δ − Δ²/2 + …"""
    coef = [0.0] * n
    for k in range(1, n):
        for j in range(k + 1):
            coef[j] += (-1) ** (k + 1) / k * (-1) ** (k - j) * math.comb(k, j)
    return coef


def chain_tail(x, stages: int):
    """P(T > t) для stages послідовних етапів з однаковою інтенсивністю λ; x = λt."""
    x = np.asarray(x, dtype=float)
    return np.exp(-x) * sum(x**k / math.factorial(k) for k in range(stages))


def chain_quantile(stages: int, level: float) -> float:
    """x = λt, при якому P(T > t) = 1 − level."""
    a, b = 0.0, 50.0 + 5 * stages
    while b - a > 1e-12 * (1 + b):
        c = (a + b) / 2
        a, b = (c, b) if chain_tail(c, stages) > 1 - level else (a, c)
    return (a + b) / 2
