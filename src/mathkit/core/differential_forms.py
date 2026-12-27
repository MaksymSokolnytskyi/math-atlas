"""Диференціальні форми на відкритих множинах (Шварц, т. 2, гл. VI §3): поле p-ковекторів, прообраз,
форми ↔ векторні поля; сферичні координати, поле рухомого заряду, перетворення Бокса — Мюллера.

Форма — функція x ↦ кососиметричний масив (n, …, n), як у `exterior_forms`."""

from __future__ import annotations

import math
from collections.abc import Callable, Sequence

import numpy as np

from mathkit.core import exterior_forms as X
from mathkit.core.derivatives import jacobian

Form = Callable[[np.ndarray], np.ndarray]


def differential(f: Callable) -> Form:
    """(VI, 3; 24): df = Σ ∂f/∂xᵢ dxᵢ."""
    return lambda x: jacobian(f, x)[0]


def wedge(u: Form, v: Form) -> Form:
    """(VI, 3; 21): (u ∧ v)(x) = u(x) ∧ v(x)."""
    return lambda x: X.wedge(u(x), v(x))


def pull(w: Form, h: Callable, jac: Callable | None = None) -> Form:
    """(VI, 3; 30): (H*ω)(x)·(X₁, …) = ω(H(x))·(H′(x)X₁, …)."""

    def out(x):
        x = np.asarray(x, float)
        return X.pullback(np.asarray(w(np.asarray(h(x), float))), jac(x) if jac else jacobian(h, x))

    return out


def along(w: Form, path: Callable, t: float) -> float:
    """Прообраз 1-форми при русі t ↦ path(t): коефіцієнт A(t) форми A dt."""
    return float(pull(w, lambda s: path(s[0]))(np.array([t]))[0])


# ── Форми ↔ поля ────────────────────────────────────────────────────────────────────────────


def flux_form(a: Sequence[float]) -> np.ndarray:
    """(VI, 3; 42), N = 3: поле A ↦ A₁ dy∧dz + A₂ dz∧dx + A₃ dx∧dy."""
    a, b, c = a
    return np.array([[0, c, -b], [-c, 0, a], [b, -a, 0]], float)


def field_of_flux(u: np.ndarray) -> np.ndarray:
    return np.array([u[1, 2], u[2, 0], u[0, 1]])


def field_of_top_minus_one(u: np.ndarray) -> np.ndarray:
    """(VI, 3; 42): поле ((−1)^{N−j} ω_j) для (N−1)-форми; ω_j — коефіцієнт без dx_j."""
    n = u.shape[0]
    return np.array(
        [(-1) ** (n - 1 - j) * u[tuple(i for i in range(n) if i != j)] for j in range(n)]
    )


# ── Відомі форми ────────────────────────────────────────────────────────────────────────────


def polar(x) -> np.ndarray:
    return np.array([x[0] * math.cos(x[1]), x[0] * math.sin(x[1])])


def spherical(x) -> np.ndarray:
    """(r, θ, φ) ↦ (x, y, z)."""
    r, t, p = x
    return np.array([r * math.sin(t) * math.cos(p), r * math.sin(t) * math.sin(p), r * math.cos(t)])


def angle_form(x) -> np.ndarray:
    """(x dy − y dx)/(x² + y²) — «dφ» на площині без нуля."""
    return np.array([-x[1], x[0]]) / (x[0] ** 2 + x[1] ** 2)


def solid_angle_form(x) -> np.ndarray:
    """(x dy∧dz + y dz∧dx + z dx∧dy)/r³ — тілесний кут, поле точкового джерела."""
    x = np.asarray(x, float)
    return flux_form(x / np.linalg.norm(x) ** 3)


def coulomb(x) -> np.ndarray:
    """F = E ∧ dt нерухомого одиничного заряду; x = (t, x, y, z), c = 1."""
    r = np.asarray(x, float)[1:]
    return X.faraday(r / np.linalg.norm(r) ** 3, (0, 0, 0))


def moving_charge(v: Sequence[float]) -> Form:
    """Поле заряду, що рухається зі швидкістю v, — прообраз кулонівського."""
    m = np.linalg.inv(X.boost(v))
    return pull(coulomb, lambda x: m @ x, lambda _x: m)


def box_muller(u) -> np.ndarray:
    """(u₁, u₂) ∈ (0, 1)² ↦ пара незалежних стандартних нормальних."""
    r = math.sqrt(-2 * math.log(u[0]))
    return np.array([r * math.cos(2 * math.pi * u[1]), r * math.sin(2 * math.pi * u[1])])


def gauss_form(x) -> np.ndarray:
    """(1/2π) e^{−r²/2} dx ∧ dy."""
    c = math.exp(-(x[0] ** 2 + x[1] ** 2) / 2) / (2 * math.pi)
    return np.array([[0, c], [-c, 0]])
