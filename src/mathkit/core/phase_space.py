"""Фазові простори (Арнольд, §1): рівняння на прямій, вилов, відображення послідовності,
вози Константинова, фазові криві сферичного маятника."""

from __future__ import annotations

from collections.abc import Callable

import numpy as np
from scipy.integrate import quad

PLANCK = 6.62607015e-34
NEUTRON_MASS = 1.67492750e-27
GRAVITY = 9.80665

# ── Одновимірний фазовий простір ────────────────────────────────────────────────


def barrow_time(speed: Callable[[float], float], start: float, end: float) -> float:
    """Формула (3): час руху від start до end для ẋ = v(x), v ≠ 0 між ними."""
    return float(quad(lambda x: 1 / speed(x), start, end, limit=200)[0])


def logistic(t, x0: float):
    """Розв'язок ẋ = (1 − x)x, x(0) = x₀; для x₀ > 1 існує лише при t > ln(1 − 1/x₀)."""
    grown = x0 * np.exp(t)
    return grown / (1 - x0 + grown)


def harvest_equilibria(quota: float) -> tuple[float, ...]:
    """Рівноваги ẋ = (1 − x)x − c: (поріг A, режим B), одна точка або жодної."""
    gap = 0.25 - quota
    if gap < 0:
        return ()
    if gap == 0:
        return (0.5,)
    return (0.5 - gap**0.5, 0.5 + gap**0.5)


def passage_time(excess: float, start: float, end: float) -> float:
    """Час спаду від start до end при квоті c = 1/4 + excess: ẏ = −y² − ε, y = x − 1/2."""
    root = excess**0.5
    return float((np.arctan((start - 0.5) / root) - np.arctan((end - 0.5) / root)) / root)


def blow_up_date(t1: float, x1: float, t2: float, x2: float) -> float:
    """Асимптота розв'язку ẋ = kx² через дві точки: 1/x спадає лінійно."""
    slope = (1 / x1 - 1 / x2) / (t2 - t1)
    return t2 + 1 / (x2 * slope)


# ── Фазова площина ──────────────────────────────────────────────────────────────


def neutron_height(n: int) -> float:
    """Висота підстрибування, за якої фазова крива падіння обмежує площу (n − 1/4)h, у метрах."""
    area = (n - 0.25) * PLANCK
    return (3 * area / (4 * NEUTRON_MASS * (2 * GRAVITY) ** 0.5)) ** (2 / 3)


def clock_return(speed, kept: float, push: float):
    """Відображення послідовності годинника: частка kept енергії лишається, поштовх додає push."""
    return np.sqrt(kept * np.asarray(speed, float) ** 2 + 2 * push)


def staircase(successor: Callable[[float], float], start: float, steps: int) -> np.ndarray:
    """Вершини сходів Ламерея: (A, A), (A, Φ(A)), (Φ(A), Φ(A)), …"""
    corners = [(start, start)]
    for _ in range(steps):
        image = float(successor(start))
        corners += [(start, image), (image, image)]
        start = image
    return np.array(corners)


# ── Вози й машини ───────────────────────────────────────────────────────────────


def first_road(x):
    return np.stack([x, 0.15 * np.sin(np.pi * x) + 0.12 * np.sin(2 * np.pi * x)])


def second_road(x):
    along = x + 0.13 * np.sin(2 * np.pi * x)
    return np.stack([along, -0.15 * np.sin(np.pi * along) + 0.12 * np.sin(2 * np.pi * along)])


def road_distance(x1, x2):
    """Відстань між екіпажами, що проїхали частки x₁ і x₂ своїх доріг."""
    return np.linalg.norm(
        first_road(np.asarray(x1, float)) - second_road(np.asarray(x2, float)), axis=0
    )


def common_point(first: np.ndarray, second: np.ndarray) -> tuple[int, int]:
    """Номери найближчих точок двох ламаних у квадраті."""
    gaps = np.linalg.norm(first[:, None] - second[None], axis=-1)
    i, j = np.unravel_index(np.argmin(gaps), gaps.shape)
    return int(i), int(j)


# ── Сферичний маятник ───────────────────────────────────────────────────────────


def swing(state, t) -> np.ndarray:
    """Розв'язок ẋ₁ = x₂, ẋ₂ = −x₁, ẋ₃ = x₄, ẋ₄ = −x₃; форма (…, 4)."""
    a = np.asarray(state, float)
    c, s = np.cos(np.asarray(t, float))[..., None], np.sin(np.asarray(t, float))[..., None]
    turned = np.stack([a[..., 1], -a[..., 0], a[..., 3], -a[..., 2]], axis=-1)
    return c * a + s * turned


def hopf(state) -> np.ndarray:
    """Точка двовимірної сфери, що нумерує фазову криву крізь state."""
    x1, x2, x3, x4 = np.moveaxis(np.asarray(state, float), -1, 0)
    z, w = x1 + 1j * x2, x3 + 1j * x4
    mixed = 2 * z * np.conj(w)
    return np.stack([mixed.real, mixed.imag, abs(z) ** 2 - abs(w) ** 2], axis=-1)


def stereographic(state) -> np.ndarray:
    """Проєкція S³ → ℝ³ з точки (0, 0, 0, 1)."""
    a = np.asarray(state, float)
    return a[..., :3] / (1 - a[..., 3:])


def hopf_circle(latitude: float, angle: float, t) -> np.ndarray:
    """Фазова крива z = cos η e^{−it}, w = sin η e^{i(α − t)} після стереографічної проєкції; форма (3, …)."""
    z, w = np.cos(latitude), np.sin(latitude) * np.exp(1j * angle)
    return np.moveaxis(stereographic(swing([z, 0, w.real, w.imag], t)), -1, 0)
