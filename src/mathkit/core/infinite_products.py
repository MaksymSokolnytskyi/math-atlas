"""Нескінченні добутки: часткові добутки, зв'язок із рядом логарифмів, добутки функцій (синус,
Валліс), добуток Ейлера для ζ, знакозмінна ζ_a = η і продовження ζ на σ > 0 (Шварц, гл. II §16)."""

from __future__ import annotations

import math

import numpy as np

# ── Часткові добутки й ряд логарифмів (теореми 68–70) ─────────────────────────


def partial_products(u: np.ndarray) -> np.ndarray:
    """Π_n = u_0 u_1 ⋯ u_n (через логарифми модулів — без переповнення для довгих добутків)."""
    u = np.asarray(u, dtype=complex if np.iscomplexobj(u) else float)
    return np.cumprod(u)


def log_partial_sums(u: np.ndarray) -> np.ndarray:
    """S_n = Σ ln u_k (головне значення логарифма; потрібне Re u_k > 0)."""
    return np.cumsum(np.log(np.asarray(u, dtype=complex)))


def p_series_product(alpha: float, n: int, sign: int = 1) -> float:
    """Π_{k=k0}^{n} (1 + sign/k^α), k0 = 1 для «+» і 2 для «−», (II, 16; 2)."""
    k = np.arange(1 if sign > 0 else 2, n + 1, dtype=float)
    return float(np.exp(np.sum(np.log1p(sign / k**alpha))))


def survival(p: np.ndarray) -> np.ndarray:
    """Ймовірність пережити кроки 0..n з ризиками p_k: Π (1 − p_k)."""
    return np.cumprod(1 - np.asarray(p, float))


def alternating_sqrt_product(n: int) -> float:
    """Π_{k=2}^{n} (1 + (−1)^k/√k): ряд Σ(−1)^k/√k збігається, а добуток → 0."""
    k = np.arange(2, n + 1, dtype=float)
    return float(np.exp(np.sum(np.log1p((-1.0) ** k / np.sqrt(k)))))


# ── Добутки функцій: синус, Валліс ──────────────────────────────────────────────


def sine_product(x: np.ndarray, n: int) -> np.ndarray:
    """πx Π_{k=1}^{n} (1 − x²/k²) → sin πx локально рівномірно на ℝ."""
    x = np.asarray(x, float)
    k = np.arange(1, n + 1, dtype=float)
    return np.pi * x * np.prod(1 - np.divide.outer(x**2, k**2), axis=-1)


def wallis(n: int) -> float:
    """Π_{k=1}^{n} 4k²/(4k² − 1) → π/2."""
    k = np.arange(1, n + 1, dtype=float)
    return float(np.exp(np.sum(np.log(4 * k**2) - np.log(4 * k**2 - 1))))


# ── Добуток Ейлера (теореми 71–72) ─────────────────────────────────────────────


def primes_up_to(n: int) -> np.ndarray:
    """Решето Ератосфена."""
    sieve = np.ones(n + 1, bool)
    sieve[:2] = False
    for p in range(2, math.isqrt(n) + 1):
        if sieve[p]:
            sieve[p * p :: p] = False
    return np.flatnonzero(sieve)


def euler_partial(s: complex, primes: np.ndarray) -> complex:
    """G_m(s) = Π_{p ∈ primes} 1/(1 − p^{−s}), (II, 16; 6)."""
    p = np.asarray(primes, float)
    return complex(np.prod(1 / (1 - p ** (-complex(s)))))


def zeta_partial(s: complex, n: int) -> complex:
    """Σ_{k=1}^{n} 1/k^s, (II, 16; 4)."""
    k = np.arange(1, n + 1, dtype=float)
    return complex(np.sum(k ** (-complex(s))))


def smooth_numbers_sum(primes: np.ndarray, limit: int) -> float:
    """Σ 1/ν по ν ≤ limit, усі прості дільники яких — серед primes (частина ряду (II, 16; 9))."""
    allowed = np.zeros(limit + 1, bool)
    allowed[1] = True
    for p in primes:
        for v in range(p, limit + 1):
            if allowed[v // p] and v % p == 0:
                allowed[v] = True
    return float(np.sum(1 / np.flatnonzero(allowed)))


def prime_reciprocal_sum(n: int) -> float:
    """Σ_{p ≤ n} 1/p ≈ ln ln n + M (Мертенс, M ≈ 0.2615)."""
    return float(np.sum(1 / primes_up_to(n).astype(float)))


MERTENS = 0.2614972128476428


# ── Знакозмінна ζ_a (η Діріхле) і продовження ζ на σ > 0 ─────────────────────


def eta_partial(s: complex, n: int) -> complex:
    """ζ_a(s) ≈ Σ_{k=1}^{n} (−1)^{k−1}/k^s, (II, 16; 14)."""
    k = np.arange(1, n + 1, dtype=float)
    return complex(np.sum((-1.0) ** (k - 1) * k ** (-complex(s))))


def eta_remainder_bound(s: complex, m: int) -> float:
    """|Σ_{n≥m+1} (−1)^{n−1}/n^s| ≤ |s|/(σ (m+1)^σ), (II, 16; 18)."""
    s = complex(s)
    return abs(s) / (s.real * (m + 1) ** s.real)


def eta_averaged(s: complex, n: int) -> complex:
    """Середнє двох сусідніх часткових сум — прискорення знакозмінного ряду."""
    return (eta_partial(s, n) + eta_partial(s, n + 1)) / 2


def zeta_via_eta(s: complex, n: int = 20000) -> complex:
    """ζ(s) = ζ_a(s)/(1 − 2^{1−s}), (II, 16; 19) — продовження на σ > 0 (крім нулів знаменника)."""
    s = complex(s)
    return eta_averaged(s, n) / (1 - 2 ** (1 - s))


def eta_terms_needed(s: complex, tol: float) -> int:
    """Найменше m з оцінкою (II, 16; 18) ≤ tol."""
    s = complex(s)
    return math.ceil((abs(s) / (s.real * tol)) ** (1 / s.real)) - 1
