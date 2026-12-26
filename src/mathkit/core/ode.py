"""Звичайні диференціальні рівняння y' = L(x, y) (Шварц, т. 2, гл. V): зведення рівняння порядку p до
системи першого порядку, автономізація, чисельне інтегрування, приклади з явними розв'язками."""

from __future__ import annotations

from collections.abc import Callable, Sequence

import numpy as np

Field = Callable[[float, np.ndarray], np.ndarray]

# ── Розв'язок і його перевірка ─────────────────────────────────────────────────────────────


def rk4(field: Field, x0: float, y0, x1: float, n: int = 400) -> tuple[np.ndarray, np.ndarray]:
    """Метод Рунге — Кутти 4-го порядку для y' = L(x, y), y(x₀) = y₀, на [x₀, x₁] (x₁ може бути < x₀)."""
    xs = np.linspace(x0, x1, n + 1)
    h = (x1 - x0) / n
    y = np.atleast_1d(np.asarray(y0, float))
    out = [y]
    for x in xs[:-1]:
        k1 = np.asarray(field(x, y), float)
        k2 = np.asarray(field(x + h / 2, y + h / 2 * k1), float)
        k3 = np.asarray(field(x + h / 2, y + h / 2 * k2), float)
        k4 = np.asarray(field(x + h, y + h * k3), float)
        y = y + h / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
        out.append(y)
    return xs, np.array(out)


def residual(f: Callable, field: Field, xs: Sequence[float], h: float = 1e-5) -> float:
    """max |f'(x) − L(x, f(x))| на сітці xs; f' — центральна різниця."""
    worst = 0.0
    for x in xs:
        d = (np.asarray(f(x + h), float) - np.asarray(f(x - h), float)) / (2 * h)
        worst = max(worst, float(np.max(np.abs(d - np.asarray(field(x, f(x)), float)))))
    return worst


# ── Зведення до першого порядку: (V, 1; 6)–(8) ─────────────────────────────────────────────


def first_order(rhs: Callable[..., np.ndarray], p: int) -> Field:
    """ℒ(x, (y₀, …, y_{p−1})) = (y₁, …, y_{p−1}, L(x, y₀, …, y_{p−1})); z — p блоків однакової довжини."""

    def field(x, z):
        parts = np.split(np.asarray(z, float), p)
        return np.concatenate([*parts[1:], np.atleast_1d(rhs(x, *parts))])

    return field


def autonomous(field: Field) -> Field:
    """y' = L(x, y) як автономне рівняння для w = (x, y): w' = (1, L(w))."""
    return lambda _, w: np.concatenate([[1.0], np.atleast_1d(field(w[0], w[1:]))])


# ── Приклади ───────────────────────────────────────────────────────────────────────────────


def pendulum(_, z: np.ndarray) -> np.ndarray:
    """Маятник θ'' = −sin θ, z = (θ, θ')."""
    return np.array([z[1], -np.sin(z[0])])


def pendulum_energy(z) -> np.ndarray:
    z = np.asarray(z, float)
    return z[..., 1] ** 2 / 2 - np.cos(z[..., 0])


def kepler(_, z: np.ndarray) -> np.ndarray:
    """r'' = −r/|r|³ на площині, z = (r, r')."""
    r = z[:2]
    return np.concatenate([z[2:], -r / np.dot(r, r) ** 1.5])


def kepler_invariants(z) -> tuple[np.ndarray, np.ndarray]:
    """Енергія і момент імпульсу."""
    z = np.asarray(z, float)
    r = np.hypot(z[..., 0], z[..., 1])
    energy = (z[..., 2] ** 2 + z[..., 3] ** 2) / 2 - 1 / r
    return energy, z[..., 0] * z[..., 3] - z[..., 1] * z[..., 2]


def blow_up(x, y0: float, x0: float = 0.0):
    """Розв'язок y' = y², y(x₀) = y₀: y₀/(1 − y₀(x − x₀)); існує лише з одного боку від полюса."""
    return y0 / (1 - y0 * (np.asarray(x, float) - x0))


def glued_parabola(x, a: float, b: float) -> np.ndarray:
    """Розв'язок y'² = 4y: (x − a)² при x < a, 0 на [a, b], (x − b)² при x > b."""
    x = np.asarray(x, float)
    return np.where(x < a, (x - a) ** 2, 0.0) + np.where(x > b, (x - b) ** 2, 0.0)
