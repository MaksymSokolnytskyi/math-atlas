"""Наслідки формули Коші (Шварц, гл. VII §3): коефіцієнти Тейлора з кола, ряд Кеплера за
ексцентриситетом, балансування стрижня, степені матриці за резольвентою."""

from __future__ import annotations

import math
from collections.abc import Callable

import numpy as np

Function = Callable[[np.ndarray], np.ndarray]


def taylor(f: Function, a: complex, radius: float, n: int) -> np.ndarray:
    """Коефіцієнти Тейлора c₀…c₍ₙ₋₁₎ у точці a за n значеннями на колі (правило трапецій = FFT)."""
    z = a + radius * np.exp(2j * np.pi * np.arange(n) / n)
    return np.fft.fft(f(z)) / n / radius ** np.arange(n)


def partial_sum(coefficients, z) -> np.ndarray:
    return np.polyval(np.asarray(coefficients)[::-1], z)


def central_difference(f: Function, a: float, h: float, order: int) -> float:
    """Похідна порядку order центральними різницями: похибка O(h²) + округлення/h^order."""
    k = np.arange(order + 1)
    signs = np.array([(-1) ** int(j) * math.comb(order, int(j)) for j in k], float)
    return float((signs * np.real(f(a + (order / 2 - k) * h))).sum() / h**order)


# ── Рівняння Кеплера ────────────────────────────────────────────────────────────────────────


def kepler(mean, ecc: float) -> np.ndarray:
    """Розв'язок E = M + e·sin E методом Ньютона (з половинним кроком на старті)."""
    m = np.asarray(mean, float)
    x = m + ecc * np.sin(m)
    for _ in range(60):
        x = x - np.clip((x - ecc * np.sin(x) - m) / (1 - ecc * np.cos(x)), -0.5, 0.5)
    return x


def kepler_coefficient(n: int, mean) -> np.ndarray:
    """Коефіцієнт при eⁿ у розкладі E(e): формула Лагранжа, точні цілі до ділення."""
    m = np.asarray(mean, float)
    out = np.zeros_like(m)
    base = 2 ** (n - 1) * math.factorial(n)
    for k in range(n // 2 + 1):
        j = n - 2 * k
        if j > 0:
            c = (-1) ** k * math.comb(n, k) * j ** (n - 1)
            out = out + c / base * np.sin(j * m)
    return out


def kepler_series(mean, ecc: float, terms: int) -> np.ndarray:
    return np.asarray(mean, float) + sum(
        kepler_coefficient(n, mean) * ecc**n for n in range(1, terms + 1)
    )


def kepler_singularities(mean: float, count: int = 3) -> np.ndarray:
    """Особливі e: 1 = e·cos E, тобто M = E − tg E; комплексні розв'язки методом Ньютона."""
    found: list[complex] = []
    for x in np.linspace(-6 * np.pi, 6 * np.pi, 120):
        for y in (0.3, 0.8, 1.2, 1.8, 2.6):
            z = complex(x, y)
            for _ in range(80):
                if abs(z.imag) > 20:
                    break
                t = np.tan(z)
                if abs(t) < 1e-9 or not np.isfinite(t):
                    break
                z = z + (z - t - mean) / t**2
                if abs(z.imag) > 20 or abs(z) > 1e6:
                    break
            if abs(z.imag) < 20 and abs(z - np.tan(z) - mean) < 1e-10 and abs(np.cos(z)) > 1e-9:
                e = 1 / np.cos(z)
                if all(abs(e - w) > 1e-7 for w in found):
                    found += [e, e.conjugate()] if abs(e.imag) > 1e-9 else [e]
    return np.array(sorted(found, key=abs)[: 2 * count])


def laplace_limit() -> float:
    """e = 1/sh y, де y·th y = 1."""
    y = 1.2
    for _ in range(50):
        y -= (y * math.tanh(y) - 1) / (math.tanh(y) + y / math.cosh(y) ** 2)
    return 1 / math.sinh(y)


def orbit(anomaly, ecc: float) -> np.ndarray:
    """Точка еліпса з великою піввіссю 1; фокус (Сонце) у нулі."""
    x = np.asarray(anomaly)
    return np.array([np.cos(x) - ecc, math.sqrt(1 - ecc * ecc) * np.sin(x)])


# ── Балансування й степені матриць ──────────────────────────────────────────────────────────


def balance_bound(length, delay: float, g: float = 9.81) -> np.ndarray:
    """Найменше можливе підсилення похибки ока: exp(τ·√(g/l))."""
    return np.exp(delay * np.sqrt(g / np.asarray(length, float)))


def resolvent_norm(a: np.ndarray, z) -> np.ndarray:
    z = np.asarray(z, complex)
    eye = np.eye(len(a))
    return np.linalg.norm(np.linalg.inv(z[..., None, None] * eye - a), 2, axis=(-2, -1))


def kreiss_constant(a: np.ndarray) -> float:
    """sup (|λ| − 1)·‖(λ − A)⁻¹‖ за |λ| > 1, на сітці."""
    r = 1 + np.geomspace(1e-3, 10, 240)
    z = r[:, None] * np.exp(1j * np.linspace(0, 2 * np.pi, 181))
    return float(((r - 1)[:, None] * resolvent_norm(a, z)).max())


def power_norms(a: np.ndarray, count: int) -> np.ndarray:
    out, p = [], np.eye(len(a))
    for _ in range(count):
        out.append(np.linalg.norm(p, 2))
        p = p @ a
    return np.array(out)
