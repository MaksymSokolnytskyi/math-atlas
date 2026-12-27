"""Рівняння вищих порядків: фазовий простір, різницеві рівняння, рух відносно станції, камінь у шахті,
рівняння Клеро, перетворення Лежандра; коридор, інерціальна навігація, ядра з вежі."""

from __future__ import annotations

import itertools
import math
from collections.abc import Callable

import numpy as np

# ── Зведення до системи ───────────────────────────────────────────────────────────────────


def companion(rhs: Callable) -> Callable:
    """x⁽ⁿ⁾ = F(t; x, …, x⁽ⁿ⁻¹⁾) як система: зсув координат, а в останню пишемо F."""

    def field(t, z):
        z = np.asarray(z, dtype=float)
        return np.concatenate([z[1:], np.asarray(rhs(t, z), dtype=float).reshape(1, *z.shape[1:])])

    return field


def differences(values) -> list[list[int]]:
    """Таблиця різниць: рядок k — Δᵏφ."""
    table = [list(values)]
    while len(table[-1]) > 1:
        row = table[-1]
        table.append([b - a for a, b in itertools.pairwise(row)])
    return table


def newton_forward(start, k: int) -> float:
    """φ(k) за φ(0), Δφ(0), Δ²φ(0), …: Σ C(k, i) Δⁱφ(0)."""
    return sum(math.comb(k, i) * d for i, d in enumerate(start))


# ── Механіка ──────────────────────────────────────────────────────────────────────────────


def orbit_field(_t, z) -> np.ndarray:
    """Рівняння Ньютона в полярних координатах, γ = 1: z = (r, φ, ṙ, φ̇)."""
    r, _, u, w = z
    return np.array([u, w, r * w**2 - 1 / r**2, -2 * u * w / r])


def relative_motion(t, radial: float = 0.0, along: float = 0.0) -> np.ndarray:
    """(r₁, φ₁) після поштовху від станції: `radial` — угору, `along` — уперед; одиниці R і 1/ω."""
    t = np.asarray(t, dtype=float)
    r = radial * np.sin(t) + 2 * along * (1 - np.cos(t))
    phi = -2 * radial * (1 - np.cos(t)) + along * (4 * np.sin(t) - 3 * t)
    return np.stack([r, phi])


def coriolis_deflection(
    depth: float, latitude: float, g: float = 9.81, spin: float = 7.292e-5
) -> float:
    """Відхилення на схід каменя, що падає без опору: (2t/3)·h·Ω·cos λ."""
    return 2 / 3 * math.sqrt(2 * depth / g) * depth * spin * math.cos(latitude)


def shaft_orbit(t, spin: float) -> np.ndarray:
    """Камінь усередині однорідної Землі (R = 1, ω = 1), кинутий з екватора, що обертається зі швидкістю spin."""
    t = np.asarray(t, dtype=float)
    return np.stack([np.cos(t), spin * np.sin(t)])


# ── Клеро й Лежандр ───────────────────────────────────────────────────────────────────────


def clairaut_envelope(df: Callable, f: Callable, p) -> np.ndarray:
    """Дискримінантна крива рівняння x = tẋ − f(ẋ): t = f′(p), x = p f′(p) − f(p)."""
    p = np.asarray(p, dtype=float)
    return np.stack([df(p), p * df(p) - f(p)])


def legendre(p, values, t) -> np.ndarray:
    """g(t) = max_p (pt − f(p)) для опуклої f, заданої значеннями в точках p."""
    p, values, t = (np.asarray(a, dtype=float) for a in (p, values, t))
    return (np.multiply.outer(t, p) - values).max(axis=-1)


# ── Задачі ────────────────────────────────────────────────────────────────────────────────


def longest_ladder(a: float, b: float) -> float:
    """Найдовша драбина, яку пронесуть через прямий кут коридорів a і b."""
    return (a ** (2 / 3) + b ** (2 / 3)) ** 1.5


def schuler_error(t, bias: float, radius: float = 6.371e6, g: float = 9.81) -> np.ndarray:
    """Похибка місця, коли акселерометр систематично бреше на `bias`: ë = bias − (g/R)e."""
    omega = math.sqrt(g / radius)
    return bias / omega**2 * (1 - np.cos(omega * np.asarray(t, dtype=float)))


def ball_radius(mass: float, density: float = 7870.0) -> float:
    return (3 * mass / (4 * math.pi * density)) ** (1 / 3)


def drag_rate(mass: float, density: float = 7870.0, air: float = 1.2, cd: float = 0.47) -> float:
    """k у ẍ = −g + kẋ² для кулі: ½ρ C S/m."""
    return air * cd * math.pi * ball_radius(mass, density) ** 2 / (2 * mass)


def fall_time(height: float, k: float, g: float = 9.81) -> float:
    """Точний час падіння з квадратичним опором."""
    return math.acosh(math.exp(k * height)) / math.sqrt(k * g)
