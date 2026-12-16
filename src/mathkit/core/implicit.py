"""Неявні й обернені функції (Шварц, III §8).

Розв'язок f(x, y) = c стиснюючим відображенням з доведення теореми 25 і методом Ньютона,
похідна неявної функції (III, 8; 16), похідна обернення u ↦ u⁻¹ (III, 8; 25–27), гілки кривої в
подвійній точці через m = y/x (с. 307–308), другі похідні неявної z(x, y) (III, 8; 48).
"""

from __future__ import annotations

from collections.abc import Callable

import numpy as np


def contraction_solve(
    f: Callable, q: np.ndarray, x, y0, c=0.0, iters: int = 60
) -> tuple[np.ndarray, list[float]]:
    """Ітерація Φ(λ, Y) = Y − Q⁻¹(f(x, b + Y) − c) з доведення теореми 25 (III, 8; 8–9).

    Q = ∂f/∂y(a, b) заморожено (спрощений Ньютон). Повертає y і кроки ‖y_{k+1} − y_k‖.
    """
    q = np.atleast_2d(np.asarray(q, dtype=float))
    qinv = np.linalg.inv(q)
    y = np.atleast_1d(np.asarray(y0, dtype=float))
    steps = []
    for _ in range(iters):
        new = y - qinv @ (np.atleast_1d(f(x, y)) - c)
        steps.append(float(np.linalg.norm(new - y)))
        y = new
        if steps[-1] < 1e-15:
            break
    return y, steps


def newton_solve(f: Callable, dfdy: Callable, x, y0, c=0.0, iters: int = 40) -> np.ndarray:
    """Розв'язок f(x, y) = c за y методом Ньютона з повною ∂f/∂y(x, y)."""
    y = np.atleast_1d(np.asarray(y0, dtype=float))
    for _ in range(iters):
        r = np.atleast_1d(f(x, y)) - c
        if np.linalg.norm(r) < 1e-14:
            break
        y = y - np.linalg.solve(np.atleast_2d(dfdy(x, y)), r)
    return y


def implicit_derivative(p: np.ndarray, q: np.ndarray) -> np.ndarray:
    """g'(a) = −Q⁻¹ ∘ P (III, 8; 16), P = ∂f/∂x(a, b), Q = ∂f/∂y(a, b)."""
    return -np.linalg.solve(np.atleast_2d(q), np.atleast_2d(p))


def inverse_derivative(u: np.ndarray, du: np.ndarray) -> np.ndarray:
    """Похідна u ↦ u⁻¹ у напрямку du: −u⁻¹ du u⁻¹ (III, 8; 25)."""
    ui = np.linalg.inv(u)
    return -ui @ du @ ui


def neumann_inverse(u0: np.ndarray, du: np.ndarray, terms: int) -> np.ndarray:
    """Частинна сума (III, 8; 26): (u₀ + du)⁻¹ = Σ (−u₀⁻¹ du)ᵏ u₀⁻¹ при ‖du‖ < ‖u₀⁻¹‖⁻¹."""
    ui = np.linalg.inv(u0)
    term = ui.copy()
    total = ui.copy()
    for _ in range(terms - 1):
        term = -ui @ du @ term
        total = total + term
    return total


def second_order_bound(u0: np.ndarray, du: np.ndarray) -> float:
    """Права частина (III, 8; 27): ‖u₀⁻¹‖²‖du‖² / (‖u₀⁻¹‖⁻¹ − ‖du‖) (спектральні норми)."""
    a = np.linalg.norm(np.linalg.inv(u0), 2)
    d = np.linalg.norm(du, 2)
    return a**2 * d**2 / (1 / a - d)


def branch_slopes(r: float, s: float, t: float) -> np.ndarray:
    """Кутові коефіцієнти гілок у подвійній точці: корені r + 2sm + tm² (III, 8; 38₃)."""
    if t == 0:
        return np.array([-r / (2 * s)]) if s != 0 else np.array([])
    disc = s * s - r * t
    if disc < 0:
        return np.array([])
    return np.sort(np.array([(-s - np.sqrt(disc)) / t, (-s + np.sqrt(disc)) / t]))


def implicit_second_partials(d: dict) -> tuple[float, float, float, float, float]:
    """(p, q, r, s, t) неявної z(x, y) з f(x, y, z) = 0 за (III, 8; 47–48).

    d — словник частинних похідних f: ключі 'x', 'y', 'z', 'xx', 'xy', 'yy', 'xz', 'yz', 'zz'.
    """
    fx, fy, fz = d["x"], d["y"], d["z"]
    p, q = -fx / fz, -fy / fz
    r = (-d["xx"] * fz**2 + 2 * d["xz"] * fx * fz - d["zz"] * fx**2) / fz**3
    s = (-d["xy"] * fz**2 + d["xz"] * fy * fz + d["yz"] * fx * fz - d["zz"] * fx * fy) / fz**3
    t = (-d["yy"] * fz**2 + 2 * d["yz"] * fy * fz - d["zz"] * fy**2) / fz**3
    return p, q, r, s, t


def inverse_matrix_second(m: np.ndarray, dm: np.ndarray, d2m: np.ndarray) -> np.ndarray:
    """d²(M⁻¹)/dt² = 2M⁻¹ M' M⁻¹ M' M⁻¹ − M⁻¹ M'' M⁻¹ (с. 316)."""
    mi = np.linalg.inv(m)
    return 2 * mi @ dm @ mi @ dm @ mi - mi @ d2m @ mi
