"""Геометричні принципи (Шабат, ч. 1, §10): кількість нулів за обертами, теорема Руше, ряд Бюрмана — Лагранжа;
прикладне — вібрація верстата, округлення коефіцієнтів фільтра, розміри спалахів, екстраполяція многочленом."""

from __future__ import annotations

import math

import numpy as np

# ── принцип аргументу ───────────────────────────────────────────────────────────────────────


def turns(values) -> float:
    """Кількість обертів навколо нуля вздовж ламаної values (сусідні точки — ближче ніж пів оберту)."""
    v = np.asarray(values)
    return float(np.angle(v[1:] / v[:-1]).sum() / (2 * np.pi))


def count_zeros(f, centre: complex = 0, radius: float = 1.0, n: int = 4096) -> int:
    """Нулі мінус полюси f у крузі."""
    return round(turns(f(centre + radius * np.exp(2j * np.pi * np.arange(n + 1) / n))))


def leash_ratio(f, g, centre: complex = 0, radius: float = 1.0, n: int = 4096) -> float:
    """max |g/f| на колі; менше за одиницю — умова Руше."""
    z = centre + radius * np.exp(2j * np.pi * np.arange(n) / n)
    return float(np.abs(g(z) / f(z)).max())


# ── ряд Бюрмана — Лагранжа ──────────────────────────────────────────────────────────────────


def inverse_series(f, z0: complex, count: int, radius: float, n: int = 1024) -> np.ndarray:
    """Коефіцієнти d₀, …, d_{count−1} оберненої функції в точці f(z₀): d_k = 1/(2πik) ∮ dζ/(f(ζ) − w₀)^k."""
    step = radius * np.exp(2j * np.pi * np.arange(n) / n)
    shift = f(z0 + step) - f(np.asarray(z0, dtype=complex))
    return np.array([z0] + [(step / shift**k).mean() / k for k in range(1, count)])


# ── вібрація верстата ───────────────────────────────────────────────────────────────────────


def chatter(s, damping: float, cut: float, delay: float):
    """Характеристична функція s² + 2ζs + 1 + κ(1 − e^{−sT}); час — в одиницях 1/ω₀."""
    return s * s + 2 * damping * s + 1 + cut * (1 - np.exp(-s * delay))


def unstable_roots(damping: float, cut: float, delay: float, top: float = 60.0) -> int:
    """Корені в правій півплощині: оберти chatter/(s + 1)² уздовж уявної осі згори вниз."""
    y = np.concatenate([np.linspace(0, 3, 6001), np.geomspace(3, top, 4000)[1:]])
    y = np.concatenate([y[:0:-1], -y])
    values = chatter(1j * y, damping, cut, delay) / (1j * y + 1) ** 2
    return round(turns(np.concatenate([[1.0], values, [1.0]])))


def border(damping: float, frequency):
    """Межа стійкості за частотою коливань (> 1): пара (κ, фаза ωT у [0, 2π))."""
    w = np.asarray(frequency, dtype=float)
    a, b = 1 - w * w, 2 * damping * w
    cut = -(a * a + b * b) / (2 * a)
    return cut, np.angle(1 + (a + 1j * b) / cut) * -1 % (2 * np.pi)


# ── округлення коефіцієнтів ─────────────────────────────────────────────────────────────────


def rounded(a, bits: int) -> np.ndarray:
    return np.round(np.asarray(a, dtype=float) * 2**bits) / 2**bits


def denominator_floor(a, n: int = 20001) -> float:
    """min |A| на одиничному колі, A(u) = Σ a_k u^k (дійсні коефіцієнти)."""
    return float(
        np.abs(np.polynomial.polynomial.polyval(np.exp(1j * np.linspace(0, np.pi, n)), a)).min()
    )


def safe_bits(a) -> int:
    """Скільки двійкових знаків після коми гарантують стійкість за теоремою Руше (a₀ = 1 не округлюється)."""
    return math.floor(math.log2((len(a) - 1) / (2 * denominator_floor(a)))) + 1


def is_stable(a) -> bool:
    return bool(np.abs(np.roots(a)).max() < 1)


# ── розмір спалаху ──────────────────────────────────────────────────────────────────────────


def outbreak(rate: float, size) -> np.ndarray:
    """Імовірність, що спалах від одного хворого охопить рівно size людей (розподіл Бореля)."""
    n = np.asarray(size, dtype=float)
    logs = np.array([math.lgamma(k + 1) for k in np.atleast_1d(n)]).reshape(n.shape)
    return np.exp(-rate * n + (n - 1) * np.log(rate * n) - logs)


def simulate_outbreaks(rate: float, count: int, cap: int, rng: np.random.Generator) -> np.ndarray:
    total = np.ones(count, dtype=int)
    active = total.copy()
    while active.any():
        active = np.where(total < cap, rng.poisson(rate * active), 0)
        total = total + active
    return np.minimum(total, cap)


# ── екстраполяція ───────────────────────────────────────────────────────────────────────────


def growth(degree: int, x) -> np.ndarray:
    """T_n(x) при x ≥ 1: найбільше значення многочлена степеня n, обмеженого одиницею на [−1, 1]."""
    return np.cosh(degree * np.arccosh(np.asarray(x, dtype=float)))


def walsh_bound(degree: int, z) -> np.ndarray:
    """|ζ|ⁿ, де z = (ζ + 1/ζ)/2, |ζ| ≥ 1: оцінка з принципу максимуму."""
    z = np.asarray(z, dtype=complex)
    root = np.sqrt(z - 1) * np.sqrt(z + 1)
    return np.maximum(np.abs(z + root), np.abs(z - root)) ** degree
