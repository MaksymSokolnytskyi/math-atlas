"""Області голоморфності та опуклість відносно класу функцій.

Застосування: виявлення аномалій многочленами, межа екстраполяції, скільки різних значень у таблиці,
похідна матричної функції при збігу власних чисел.
"""

from __future__ import annotations

from math import comb

import numpy as np

# ── оболонка за скінченним запасом многочленів ──────────────────────────────────────────────


def orthonormal(columns: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
    """QR для матриці ознак: стовпці, ортонормовані в середньому по точках, і трикутний множник."""
    q, r = np.linalg.qr(columns)
    root = np.sqrt(len(columns))
    return q * root, r / root


def powers(z, degree: int) -> np.ndarray:
    """1, z, …, z^degree."""
    return np.asarray(z)[..., None] ** np.arange(degree + 1)


def plane_monomials(z, degree: int) -> np.ndarray:
    """Усі x^a y^b, a + b ≤ degree: многочлени від z та z̄."""
    x, y = np.real(z), np.imag(z)
    return np.stack(
        [x**a * y**b for a in range(degree + 1) for b in range(degree + 1 - a)], axis=-1
    )


def largest_square(features, data, points) -> np.ndarray:
    """max |p(z)|² серед комбінацій p ознак із середнім |p|² = 1 на даних (обернена функція Крістоффеля)."""
    _, r = orthonormal(features(data))
    shape = np.shape(points)
    v = np.linalg.solve(r.T, features(np.ravel(points)).T)
    return (np.abs(v) ** 2).sum(axis=0).reshape(shape)


# ── екстраполяція ───────────────────────────────────────────────────────────────────────────


def green_segment(z) -> np.ndarray:
    """g(z) = log|z + √(z² − 1)|: |p(z)| ≤ e^{deg p · g(z)}, якщо |p| ≤ 1 на [−1, 1]."""
    z = np.asarray(z, dtype=complex)
    w = z + np.sqrt(z - 1) * np.sqrt(z + 1)
    # другий корінь дає 1/w: модуль логарифма не залежить від гілки (і від знака нуля в Im z)
    return np.abs(np.log(np.abs(w)))


def reach(degree: int, factor: float) -> float:
    """Де T_degree досягає factor: далі похибка даних може зрости більше ніж у factor разів."""
    return float(np.cosh(np.arccosh(factor) / degree))


# ── небачені значення ───────────────────────────────────────────────────────────────────────


def repeats(sample) -> np.ndarray:
    """Φ₁, Φ₂, …: скільки різних значень трапилося рівно i разів."""
    return np.bincount(np.bincount(sample))[1:]


def unseen_series(phi, t: float) -> float:
    """Гуд — Тулмін: очікувана кількість нових значень у вибірці, більшій ще в t разів; −Σ(−t)^i Φ_i."""
    i = np.arange(1, len(phi) + 1)
    return float(-(((-1.0) ** i) * float(t) ** i * phi).sum())


def unseen_continued(phi, t: float, terms: int = 7) -> float:
    """Та сама функція, розкладена за w = t/(t + 2): півплощина Re t > −1 стає одиничним кругом."""
    w = t / (t + 2)
    a = [0.0] + [-((-1.0) ** i) * p for i, p in enumerate(phi[:terms], start=1)]
    c = [
        sum(a[i] * 2.0**i * comb(k - 1, i - 1) for i in range(1, min(k, len(a) - 1) + 1))
        for k in range(1, terms + 1)
    ]
    return float(sum(v * w**k for k, v in enumerate(c, start=1)))


# ── поділені різниці ────────────────────────────────────────────────────────────────────────


def naive_difference(f, a, b):
    with np.errstate(invalid="ignore", divide="ignore"):
        return (f(a) - f(b)) / (np.asarray(a) - b)


def cauchy_difference(f, a, b, nodes: int = 32):
    """f[a, b] = (1/2πi)∮ f(ζ)/((ζ − a)(ζ − b)) dζ: формула не помічає, чи a = b."""
    a, b = np.asarray(a, dtype=float)[..., None], np.asarray(b, dtype=float)[..., None]
    radius = 1 + np.abs(a - b)
    step = radius * np.exp(2j * np.pi * (np.arange(nodes) + 0.5) / nodes)
    z = (a + b) / 2 + step
    return (f(z) * step / ((z - a) * (z - b))).mean(axis=-1).real


def matrix_function(f, h: np.ndarray) -> np.ndarray:
    level, v = np.linalg.eigh(h)
    return (v * f(level)) @ v.T


def matrix_derivative(
    f, h: np.ndarray, direction: np.ndarray, difference=cauchy_difference
) -> np.ndarray:
    """Похідна f(H) уздовж E (Далецький — Крейн): V(f[λ_i, λ_j] ∘ VᵀEV)Vᵀ."""
    level, v = np.linalg.eigh(h)
    a, b = np.meshgrid(level, level, indexing="ij")
    return v @ (difference(f, a, b) * (v.T @ direction @ v)) @ v.T
