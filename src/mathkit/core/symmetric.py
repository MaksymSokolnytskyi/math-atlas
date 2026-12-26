"""Симетрична алгебра (Вінберг, гл. 8 §3): симетрування (44), симетричний добуток (46), поляризація
(48)–(49), перманент (51), симетричні степені операторів (52). Тензор типу (p, 0) або (0, p) — масив
форми (n, …, n); однорідний многочлен — словник {мультиіндекс степенів: коефіцієнт}."""

from __future__ import annotations

import math
from collections import Counter
from collections.abc import Mapping
from itertools import combinations_with_replacement, permutations, product

import numpy as np

Poly = Mapping[tuple[int, ...], float]


def symmetrize(t: np.ndarray) -> np.ndarray:
    """(44): Sym T = 1/p! Σ T^σ."""
    p = np.ndim(t)
    return sum(np.transpose(t, s) for s in permutations(range(p))) / math.factorial(p)


def is_symmetric(t: np.ndarray, tol: float = 1e-10) -> bool:
    """T^σ = T; досить транспозицій сусідніх індексів."""
    return all(np.allclose(t, np.swapaxes(t, k, k + 1), atol=tol) for k in range(np.ndim(t) - 1))


def vee(t: np.ndarray, u: np.ndarray) -> np.ndarray:
    """(46): T ∨ U = Sym(T ⊗ U)."""
    return symmetrize(np.multiply.outer(t, u))


def monomials(n: int, p: int) -> list[tuple[int, ...]]:
    """Індекси i₁ ≤ … ≤ i_p базису e_{i₁} ∨ … ∨ e_{i_p} простору S^p(V), dim V = n."""
    return list(combinations_with_replacement(range(n), p))


def dimension(n: int, p: int) -> int:
    """dim S^p(V) = C(n + p − 1, p)."""
    return math.comb(n + p - 1, p)


def restitution(t: np.ndarray) -> dict[tuple[int, ...], float]:
    """(48): f_α(x) = α(x, …, x) як многочлен."""
    n, out = t.shape[0], Counter()
    for idx in product(range(n), repeat=t.ndim):
        out[tuple(idx.count(i) for i in range(n))] += float(t[idx])
    return {k: v for k, v in out.items() if abs(v) > 1e-12}


def polarize(f: Poly) -> np.ndarray:
    """Поляризація однорідного f: коефіцієнт при x^a ділиться порівну між p!/a! тензорними індексами."""
    p = sum(next(iter(f)))
    n = len(next(iter(f)))
    t = np.zeros((n,) * p)
    for idx in product(range(n), repeat=p):
        a = tuple(idx.count(i) for i in range(n))
        count = math.factorial(p) / math.prod(map(math.factorial, a))
        t[idx] = f.get(a, 0.0) / count
    return t


def evaluate_poly(f: Poly, x) -> float:
    return float(
        sum(c * math.prod(float(v) ** k for v, k in zip(x, a, strict=True)) for a, c in f.items())
    )


def polarize_by_differences(f, xs) -> float:
    """α(x₁, …, x_p) = 1/p! Σ_{I ⊂ {1..p}} (−1)^{p−|I|} f(Σ_{i∈I} x_i) — поляризація за значеннями f."""
    xs = [np.asarray(x, float) for x in xs]
    p, total = len(xs), 0.0
    for bits in product((0, 1), repeat=p):
        s = sum((b * x for b, x in zip(bits, xs, strict=True)), np.zeros_like(xs[0]))
        total += (-1) ** (p - sum(bits)) * f(s)
    return total / math.factorial(p)


def permanent(a) -> float:
    """per A — «визначник без знаків», за формулою Райзера (2ⁿ·n² дій)."""
    a = np.asarray(a, float)
    n = a.shape[0]
    total = 0.0
    for bits in product((0, 1), repeat=n):
        if any(bits):
            total += (-1) ** (n - sum(bits)) * float(np.prod(a @ np.array(bits, float)))
    return total


def symmetric_power(a, p: int) -> np.ndarray:
    """Матриця S^p𝒜 у базисі e_{i₁} ∨ … ∨ e_{i_p}, i₁ ≤ … ≤ i_p: (52)."""
    a = np.asarray(a, float)
    basis = monomials(a.shape[0], p)
    where = {m: r for r, m in enumerate(basis)}
    out = np.zeros((len(basis),) * 2)
    for c, m in enumerate(basis):
        for idx in product(range(a.shape[0]), repeat=p):
            out[where[tuple(sorted(idx))], c] += math.prod(
                a[i, j] for i, j in zip(idx, m, strict=True)
            )
    return out


def newton_identity(a, p: int) -> float:
    """tr S^p𝒜 через сліди степенів: p·h_p = Σ_{k=1}^p tr(𝒜^k)·h_{p−k}; при p = 2 — (53)."""
    a = np.asarray(a, float)
    tr = [float(np.trace(np.linalg.matrix_power(a, k))) for k in range(p + 1)]
    h = [1.0]
    for m in range(1, p + 1):
        h.append(sum(tr[k] * h[m - k] for k in range(1, m + 1)) / m)
    return h[p]
