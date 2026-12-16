"""Мультиіндекси та формула Лейбніца (Шварц, III §6, (III, 6; 26–27), (III, 6; 36)).

Многочлени від n змінних зберігаються як n-вимірні масиви коефіцієнтів c[i₁, …, iₙ] при x^i.
"""

from __future__ import annotations

from itertools import product
from math import comb, factorial

import numpy as np


def mfactorial(p) -> int:
    """p! = p₁!·…·pₙ! (III, 6; 27)."""
    return int(np.prod([factorial(int(k)) for k in p]))


def mbinom(p, q) -> int:
    """(p over q) = Π (pᵢ over qᵢ) для q ≤ p (III, 6; 27)."""
    return int(np.prod([comb(int(a), int(b)) for a, b in zip(p, q, strict=True)]))


def below(p):
    """Усі мультиіндекси q ≤ p (покомпонентний порядок на ℕⁿ)."""
    return list(product(*(range(int(k) + 1) for k in p)))


def mpower(x, p) -> float:
    """x^p = x₁^{p₁}·…·xₙ^{pₙ}."""
    return float(np.prod(np.asarray(x, dtype=float) ** np.asarray(p)))


def poly_eval(c: np.ndarray, x) -> float:
    """Значення многочлена з масивом коефіцієнтів c у точці x."""
    return float(sum(c[idx] * mpower(x, idx) for idx in np.ndindex(c.shape) if c[idx] != 0))


def poly_deriv(c: np.ndarray, p) -> np.ndarray:
    """D^p многочлена (III, 6; 26) — точно, через коефіцієнти."""
    out = np.asarray(c, dtype=float)
    for axis, k in enumerate(p):
        for _ in range(int(k)):
            if out.shape[axis] <= 1:
                shape = list(out.shape)
                shape[axis] = 1
                out = np.zeros(shape)
                break
            idx = np.arange(1, out.shape[axis]).reshape(
                [-1 if a == axis else 1 for a in range(out.ndim)]
            )
            out = np.take(out, range(1, out.shape[axis]), axis=axis) * idx
    return out


def poly_mul(a: np.ndarray, b: np.ndarray) -> np.ndarray:
    """Добуток многочленів (n-вимірна згортка коефіцієнтів)."""
    shape = tuple(sa + sb - 1 for sa, sb in zip(a.shape, b.shape, strict=True))
    out = np.zeros(shape)
    for idx in np.ndindex(a.shape):
        if a[idx] == 0:
            continue
        sl = tuple(slice(i, i + s) for i, s in zip(idx, b.shape, strict=True))
        out[sl] += a[idx] * b
    return out


def poly_add(a: np.ndarray, b: np.ndarray) -> np.ndarray:
    """Сума многочленів різних форм."""
    shape = tuple(max(sa, sb) for sa, sb in zip(a.shape, b.shape, strict=True))
    out = np.zeros(shape)
    out[tuple(slice(0, s) for s in a.shape)] += a
    out[tuple(slice(0, s) for s in b.shape)] += b
    return out


def leibniz(a: np.ndarray, b: np.ndarray, p) -> np.ndarray:
    """Права частина (III, 6; 36₂): Σ_{q ≤ p} (p over q) D^q a · D^{p−q} b."""
    total = np.zeros([1] * a.ndim)
    for q in below(p):
        rest = tuple(int(pi) - qi for pi, qi in zip(p, q, strict=True))
        term = mbinom(p, q) * poly_mul(poly_deriv(a, q), poly_deriv(b, rest))
        total = poly_add(total, term)
    return total


def n_mixed_partials(n: int, m: int) -> tuple[int, int]:
    """(nᵐ, C(n+m−1, m)): усього частинних похідних порядку m і різних після теореми 16₂."""
    return n**m, comb(n + m - 1, m)
