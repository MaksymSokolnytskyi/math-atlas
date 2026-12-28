"""Лінеаризація в особливій точці, лінійне поле за вимірами, обертання твердого тіла;
тектонічна плита, мікроакселерометр, хитавиця судна, час до зіткнення."""

from __future__ import annotations

import math
from collections.abc import Callable, Sequence

import numpy as np

# ── Лінеаризація ──────────────────────────────────────────────────────────────────────────


def linearize(field: Callable, point: Sequence[float], h: float = 1e-5) -> np.ndarray:
    """Матриця (∂vᵢ/∂xⱼ) у точці; центральні різниці. field: масив (n, …) → масив (n, …)."""
    x = np.asarray(point, dtype=float)
    steps = h * np.eye(len(x))
    return (np.asarray(field(x[:, None] + steps)) - np.asarray(field(x[:, None] - steps))) / (2 * h)


def pushforward(
    field: Callable, chart: Callable, inverse: Callable, jacobian: Callable
) -> Callable:
    """Поле в нових координатах y = chart(x): w(y) = chart′(x)·v(x). jacobian(x): (n, n, …)."""

    def image(y):
        x = np.asarray(inverse(y))
        return np.einsum("ij...,j...->i...", np.asarray(jacobian(x)), np.asarray(field(x)))

    assert callable(chart)
    return image


def fit_affine(points: np.ndarray, velocities: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
    """Поле v = b + Ax за швидкостями в точках (рядки — точки); найменші квадрати."""
    p = np.asarray(points, dtype=float)
    design = np.hstack([np.ones((len(p), 1)), p])
    coef = np.linalg.lstsq(design, np.asarray(velocities, dtype=float), rcond=None)[0]
    return coef[0], coef[1:].T


# ── Обертання ─────────────────────────────────────────────────────────────────────────────


def cross_matrix(w: Sequence[float]) -> np.ndarray:
    """Матриця оператора x ↦ [ω, x]."""
    a, b, c = w
    return np.array([[0, -c, b], [c, 0, -a], [-b, a, 0]], dtype=float)


def angular_velocity(points: np.ndarray, velocities: np.ndarray) -> np.ndarray:
    """ω за швидкостями двох чи більше точок твердого тіла: [ω, xᵢ] = vᵢ (найменші квадрати)."""
    rows = np.vstack([-cross_matrix(x) for x in np.asarray(points, dtype=float)])
    return np.linalg.lstsq(rows, np.asarray(velocities, dtype=float).ravel(), rcond=None)[0]


# ── Земна куля ────────────────────────────────────────────────────────────────────────────

EARTH_KM = 6371.0


def on_globe(lat: float, lon: float) -> np.ndarray:
    """Одиничний вектор за широтою й довготою в градусах."""
    p, q = math.radians(lat), math.radians(lon)
    return np.array([math.cos(p) * math.cos(q), math.cos(p) * math.sin(q), math.sin(p)])


def east_north(lat: float, lon: float) -> np.ndarray:
    """Рядки: одиничні вектори на схід і на північ."""
    p, q = math.radians(lat), math.radians(lon)
    return np.array(
        [
            [-math.sin(q), math.cos(q), 0.0],
            [-math.sin(p) * math.cos(q), -math.sin(p) * math.sin(q), math.cos(p)],
        ]
    )


def euler_pole(w: Sequence[float]) -> tuple[float, float, float]:
    """Широта, довгота полюса (градуси) і модуль ω."""
    size = float(np.linalg.norm(w))
    x, y, z = np.asarray(w, dtype=float) / size
    return math.degrees(math.asin(z)), math.degrees(math.atan2(y, x)), size


def plate_velocity(w: Sequence[float], lat: float, lon: float) -> np.ndarray:
    """(на схід, на північ) у мм/рік; ω — у рад/млн років (км за млн років = мм за рік)."""
    return east_north(lat, lon) @ np.cross(w, EARTH_KM * on_globe(lat, lon))


# ── Пластина на пружині під напругою ──────────────────────────────────────────────────────


def drive(u):
    """(V/V*)² як функція рівноважного зсуву u = x/d; найбільше значення 1 — при u = 1/3."""
    u = np.asarray(u, dtype=float)
    return 27 / 4 * u * (1 - u) ** 2


def stiffness(u):
    """Жорсткість лінеаризованого рівняння в частках k: (1 − 3u)/(1 − u)."""
    u = np.asarray(u, dtype=float)
    return (1 - 3 * u) / (1 - u)


def pull_in_voltage(k: float, gap: float, area: float) -> float:
    return math.sqrt(8 * k * gap**3 / (27 * 8.854e-12 * area))


# ── Хитавиця ──────────────────────────────────────────────────────────────────────────────


def metacentric_height(period: float, gyradius: float, g: float = 9.81) -> float:
    """Висота метацентра з періоду малих коливань: T = 2πκ/√(g·h)."""
    return (2 * math.pi * gyradius / period) ** 2 / g


def critical_load(t0: float, t1: float, load: float) -> float:
    """1/T² спадає лінійно з вантажем на палубі; вантаж, при якому воно стане нулем."""
    return load / (1 - (t0 / t1) ** 2)


# ── Реакція A + B ⇌ C ─────────────────────────────────────────────────────────────────────


def relaxation_rate(forward: float, backward: float, a: float, b: float) -> float:
    """1/τ біля рівноваги: k₊(a + b) + k₋."""
    return forward * (a + b) + backward
