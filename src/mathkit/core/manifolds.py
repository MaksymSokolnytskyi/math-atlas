"""Диференційовні многовиди в ℝᴺ (Шварц, III §9).

Карти сфери (графіки (III, 9; 4) і стереографічні (III, 9; 10)), перехідні відображення,
дотичний простір двома способами (образ Φ'(α) і ядро F'(a)), випрямлення (III, 9; 3₂),
числовий ранг, параметризації лемніскати (III, 9; 29) і конуса (III, 9; 30).
"""

from __future__ import annotations

from collections.abc import Callable

import numpy as np

from mathkit.core.derivatives import jacobian


def stereo_inv(u: np.ndarray, eps: int = 1) -> np.ndarray:
    """Обернена стереографічна проєкція ℝᴺ⁻¹ → Sᴺ⁻¹ з полюса ε eᴺ (III, 9; 10)."""
    u = np.asarray(u, dtype=float)
    s = float(u @ u)
    return np.r_[2 * u / (s + 1), eps * (s - 1) / (s + 1)]


def stereo(x: np.ndarray, eps: int = 1) -> np.ndarray:
    """Стереографічна проєкція Sᴺ⁻¹ ∖ {ε eᴺ} → ℝᴺ⁻¹ — обернена до stereo_inv."""
    x = np.asarray(x, dtype=float)
    return x[:-1] / (1 - eps * x[-1])


def stereo_transition(u: np.ndarray) -> np.ndarray:
    """Φ₋⁻¹ ∘ Φ₊: u ↦ u/‖u‖² — перехід між картами з північного й південного полюсів."""
    u = np.asarray(u, dtype=float)
    return u / float(u @ u)


def graph_chart(j: int, sign: int, n_dim: int) -> Callable[[np.ndarray], np.ndarray]:
    """Карта (III, 9; 4) сфери S^{N−1} ⊂ ℝᴺ: x_j = ±√(1 − Σ_{i≠j} x_i²)."""

    def phi(u):
        u = np.asarray(u, dtype=float)
        xj = sign * np.sqrt(1 - float(u @ u))
        return np.insert(u, j, xj)

    phi.n_dim = n_dim
    return phi


def chart_index(x: np.ndarray) -> tuple[int, int]:
    """Номер карти атласу з 2N графіків, яка покриває x: найбільша за модулем координата."""
    j = int(np.argmax(np.abs(x)))
    return j, int(np.sign(x[j]))


def numerical_rank(a: np.ndarray, tol: float = 1e-8) -> int:
    """Ранг матриці через сингулярні числа."""
    s = np.linalg.svd(np.atleast_2d(a), compute_uv=False)
    return int(np.sum(s > tol * max(1.0, s[0] if len(s) else 0.0)))


def tangent_from_param(phi: Callable, alpha: np.ndarray) -> np.ndarray:
    """Ортонормований базис T(a; V) як образу Φ'(α) (наслідок 1 теореми 33₄)."""
    j = jacobian(phi, np.asarray(alpha, dtype=float))
    q, _ = np.linalg.qr(j)
    return q[:, : j.shape[1]]


def tangent_from_equations(f: Callable, a: np.ndarray, n: int) -> np.ndarray:
    """Ортонормований базис T(a; V) = ker F'(a) (наслідок 4 теореми 33₄, (III, 9; 21))."""
    j = np.atleast_2d(jacobian(f, np.asarray(a, dtype=float)))
    _, _, vt = np.linalg.svd(j)
    return vt[-n:].T


def same_subspace(b1: np.ndarray, b2: np.ndarray, tol: float = 1e-6) -> bool:
    """Чи породжують стовпці b1 і b2 той самий підпростір (порівняння проєкторів)."""
    p1 = b1 @ np.linalg.pinv(b1)
    p2 = b2 @ np.linalg.pinv(b2)
    return bool(np.allclose(p1, p2, atol=tol))


def straighten(g: Callable, n: int) -> tuple[Callable, Callable]:
    """Випрямлення (III, 9; 3₂–3₃): Φ̃(u) = (u', u'' + G(u')) і Φ̃⁻¹(x) = (x', x'' − G(x'))."""

    def fwd(u):
        u = np.asarray(u, dtype=float)
        return np.r_[u[:n], u[n:] + g(u[:n])]

    def inv(x):
        x = np.asarray(x, dtype=float)
        return np.r_[x[:n], x[n:] - g(x[:n])]

    return fwd, inv


def lemniscate_param(u: float | np.ndarray) -> np.ndarray:
    """(III, 9; 29): ін'єктивна C^∞-параметризація лемніскати, Φ(±∞) = Φ(0) = 0."""
    u = np.asarray(u, dtype=float)
    d = 1 + u**4
    return np.stack([u * (1 + u**2) / d, u * (1 - u**2) / d], axis=-1)


def cone_param(p: np.ndarray) -> np.ndarray:
    """(III, 9; 30): (r, φ) ↦ (r cos φ, r sin φ, r) — образ — конус x² + y² = z²."""
    r, phi = p
    return np.array([r * np.cos(phi), r * np.sin(phi), r])


def rank_field(phi: Callable, points: np.ndarray, tol: float = 1e-8) -> np.ndarray:
    """Ранг Φ'(α) у кожній точці набору (для напівнеперервності знизу)."""
    return np.array([numerical_rank(jacobian(phi, p), tol) for p in points])
