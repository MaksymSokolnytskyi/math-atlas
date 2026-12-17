"""Вимірні функції, нуль-множини й «майже всюди» за Шварцом (гл. IV §3, с. 506–519): міра рівнів
канторової множини й канторова міра (сама множина, драбина — у ``cardinality``; функція Томе —
у ``logic``), щільна нуль-множина типу G_δ, «сендвіч»
(IV, 3; 13) для поточкової границі, ступінчасті (μ-етажні) наближення з теореми 23₂,
щільна послідовність ван дер Корпута.

Числа на [0, 1] — ``Fraction`` там, де важлива точність (трійкові цифри, раціональні точки).
"""

from __future__ import annotations

from collections.abc import Callable, Sequence
from fractions import Fraction

import numpy as np

from mathkit.core.cardinality import cantor_intervals

# ── канторова множина (с. 506–508) ────────────────────────────────────────────


def cantor_measure_level(n: int) -> Fraction:
    """dx-міра Eₙ = (2/3)ⁿ → 0."""
    return sum((b - a for a, b in cantor_intervals(n)), Fraction(0))


def cantor_point(bits: Sequence[int]) -> Fraction:
    """x = Σ bₙ/3ⁿ, bₙ = 2·(n-та «адреса» 0/1): бієкція {0, 1}^ℕ → E (обрізана до len(bits))."""
    return sum((Fraction(2 * b, 3 ** (k + 1)) for k, b in enumerate(bits)), Fraction(0))


def ternary_digits(x: Fraction, n: int) -> list[int]:
    """Перші n трійкових цифр x ∈ [0, 1[ (розклад, що не закінчується нескінченними двійками)."""
    out = []
    for _ in range(n):
        x *= 3
        d = int(x)
        out.append(d)
        x -= d
    return out


def cantor_sample(rng: np.random.Generator, size: int, depth: int = 40) -> np.ndarray:
    """Вибірка з канторової міри: x = Σ 2Bₖ/3ᵏ, Bₖ — незалежні рівноймовірні біти."""
    bits = rng.integers(0, 2, size=(size, depth))
    return (2 * bits / 3.0 ** np.arange(1, depth + 1)).sum(axis=1)


# ── щільна нуль-множина (с. 508) ──────────────────────────────────────────────


def dense_null_cover(
    points: Sequence[float], weights: Sequence[float], eps: float
) -> list[tuple[float, float]]:
    """E_ε = ∪ ]aₙ − εcₙ, aₙ + εcₙ[: відкрита, щільна, μ(E_ε) ≤ 2εΣcₙ. ∩_ε E_ε — нуль-множина."""
    return [(a - eps * c, a + eps * c) for a, c in zip(points, weights, strict=True)]


# ── «майже всюди»: Томе й Діріхле (с. 508–509) ────────────────────────────────


# ── поточкова границя і «сендвіч» (IV, 3; 13) ─────────────────────────────────


def sandwich_sets(
    fns: Sequence[Callable], interval: tuple[float, float], xs: np.ndarray, m: int
) -> np.ndarray:
    """Маска 𝒜ₘ = ∩_{n≥m} fₙ⁻¹(B) для відкритого B = ]lo, hi[ на сітці xs (fns — f₀, f₁, …)."""
    lo, hi = interval
    mask = np.ones_like(xs, dtype=bool)
    for f in fns[m:]:
        v = f(xs)
        mask &= (v > lo) & (v < hi)
    return mask


# ── ступінчасті наближення: теорема 23₂ ──────────────────────────────────────


def ball_index(y: float, centres: Sequence[float], eps: float) -> int | None:
    """Індекс k «диз'юнктизованої» кулі C_{k,ε} = B(a_k, ε) ∖ ∪_{j<k} B(a_j, ε), що містить y."""
    for k, a in enumerate(centres):
        if abs(y - a) < eps:
            return k
    return None


def step_approx(
    f: Callable, centres: Sequence[float], eps: float, n_max: int, default: float
) -> Callable:
    """fₙ з доведення теореми 23₂: a_k на D_{k,ε} = f⁻¹(C_{k,ε}) при k ≤ N, інакше default.
    Скінченна кількість значень — μ-етажна функція; |f − fₙ| < ε там, де k ≤ N."""
    cs = list(centres)

    def g(x):
        x = np.atleast_1d(np.asarray(x, dtype=float))
        out = np.full_like(x, default)
        for i, y in enumerate(f(x)):
            k = ball_index(float(y), cs, eps)
            if k is not None and k <= n_max:
                out[i] = cs[k]
        return out

    return g


def dyadic_simple(f_vals: np.ndarray, n: int) -> np.ndarray:
    """Стандартне наближення невід'ємної f: φₙ = min(n, ⌊2ⁿf⌋/2ⁿ) — зростає до f поточково."""
    return np.minimum(n, np.floor(np.asarray(f_vals) * 2**n) / 2**n)


def van_der_corput(n: int) -> list[float]:
    """Щільна в [0, 1] послідовність (бітове обернення) — роль a₀, a₁, … у теоремі 23₂."""
    out = []
    for k in range(n):
        x, denom, kk = 0.0, 1.0, k
        while kk:
            denom *= 2
            kk, r = divmod(kk, 2)
            x += r / denom
        out.append(x)
    return out
