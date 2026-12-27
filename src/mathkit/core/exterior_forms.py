"""Зовнішні форми на векторному просторі (Шварц, т. 2, гл. VI §1): антисиметризація (13), зовнішній добуток
(32) і (54), координати (23); поле Фарадея, симплектична форма, частинні похідні як відношення форм.

p-форма — масив форми (N, …, N): u[i₁, …, i_p] = u(e_{i₁}, …, e_{i_p}). Нормування Шварца: без 1/(p+q)!,
тож (u₁ ∧ … ∧ u_p)(X) = det u_i(X_j)."""

from __future__ import annotations

import math
from collections.abc import Callable, Sequence
from itertools import permutations

import numpy as np

from mathkit.core.grassmann import alternate, basis, sign


def symmetrize(f: Callable, n: int) -> Callable:
    """(12): Sf(x) = Σ f(x_{σ1}, …, x_{σN})."""
    return lambda *x: sum(f(*(x[i] for i in s)) for s in permutations(range(n)))


def antisymmetrize(f: Callable, n: int) -> Callable:
    """(14): Af(x) = Σ ε_σ f(x_{σ1}, …, x_{σN}); f — будь-яка функція, не обов'язково лінійна."""
    return lambda *x: sum(sign(s) * f(*(x[i] for i in s)) for s in permutations(range(n)))


def wedge(*forms: np.ndarray) -> np.ndarray:
    """(32), (35): антисиметризація (1/p!q!…) u ⊗ v ⊗ …"""
    t, c = np.array(1.0), 1.0
    for u in forms:
        t = np.multiply.outer(t, np.asarray(u))
        c *= math.factorial(np.ndim(u))
    return alternate(t) * math.factorial(t.ndim) / c


def wedge_b(u: np.ndarray, v: np.ndarray, p: int, q: int, b: Callable) -> np.ndarray:
    """(54): u ∧_B v для форм зі значеннями у векторних просторах (останні осі — значення)."""
    n = u.shape[0]
    out = None
    for idx in np.ndindex(*(n,) * (p + q)):
        val = sum(
            sign(s)
            * np.asarray(b(u[tuple(idx[i] for i in s[:p])], v[tuple(idx[i] for i in s[p:])]))
            for s in permutations(range(p + q))
        ) / (math.factorial(p) * math.factorial(q))
        if out is None:
            out = np.zeros((n,) * (p + q) + val.shape, dtype=complex)
        out[idx] = val
    return out


def evaluate(u: np.ndarray, *xs: Sequence[float]):
    """u(X₁, …, X_p)."""
    for x in xs:
        u = np.tensordot(np.asarray(x), u, axes=(0, 0))
    return u


def coefficients(u: np.ndarray) -> dict[tuple[int, ...], float]:
    """(24): a_J = u(e_{j₁}, …, e_{j_p}), j₁ < … < j_p."""
    return {j: float(u[j]) for j in basis(u.shape[0], u.ndim)}


def from_coefficients(a: dict[tuple[int, ...], float], n: int) -> np.ndarray:
    """(36): Σ a_J ξ_{j₁} ∧ … ∧ ξ_{j_p}."""
    e = np.eye(n)
    return sum(c * wedge(*(e[i] for i in j)) for j, c in a.items())


# ── Електромагнітне поле: F = E ∧ dt + B, координати (t, x, y, z), c = 1 ───────────────────


def faraday(e: Sequence[float], b: Sequence[float]) -> np.ndarray:
    f = np.zeros((4, 4))
    f[1:, 0] = e
    f[0, 1:] = -np.asarray(e, float)
    f[2, 3], f[3, 1], f[1, 2] = b
    f[3, 2], f[1, 3], f[2, 1] = -np.asarray(b, float)
    return f


def fields(f: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
    return f[1:, 0].copy(), np.array([f[2, 3], f[3, 1], f[1, 2]])


def boost(v: Sequence[float]) -> np.ndarray:
    """Матриця X = Λ X′: X′ — координати в системі, що рухається зі швидкістю v, |v| < 1."""
    v = np.asarray(v, float)
    s = float(v @ v)
    g = 1 / math.sqrt(1 - s)
    out = np.eye(4)
    out[0, 0], out[0, 1:], out[1:, 0] = g, g * v, g * v
    if s:
        out[1:, 1:] += (g - 1) * np.outer(v, v) / s
    return out


def pullback(u: np.ndarray, m: np.ndarray) -> np.ndarray:
    """(m*u)(X, …) = u(mX, …)."""
    for _ in range(u.ndim):
        u = np.tensordot(u, m, axes=(0, 0))
    return u


# ── Фазовий простір і термодинаміка ────────────────────────────────────────────────────────


def symplectic(n: int) -> np.ndarray:
    """ω = Σ dqᵢ ∧ dpᵢ, координати (q₁, …, q_n, p₁, …, p_n)."""
    z, e = np.zeros((n, n)), np.eye(n)
    return np.block([[z, e], [-e, z]])


def partial(a: Sequence[float], b: Sequence[float], c: Sequence[float]) -> float:
    """(∂a/∂b)_c = (da ∧ dc)/(db ∧ dc) для 1-форм на двовимірному просторі."""
    return (a[0] * c[1] - a[1] * c[0]) / (b[0] * c[1] - b[1] * c[0])


def henon_heiles(z0: np.ndarray, h: float, steps: int) -> np.ndarray:
    """Траєкторії (q₁, q₂, p₁, p₂) для V = (q₁² + q₂²)/2 + q₁²q₂ − q₂³/3, схема leapfrog (симплектична)."""

    def force(q):
        return -np.stack([q[0] + 2 * q[0] * q[1], q[1] + q[0] ** 2 - q[1] ** 2])

    q, p = np.array(z0[:2], float), np.array(z0[2:], float)
    out = [np.concatenate([q, p])]
    for _ in range(steps):
        p = p + h / 2 * force(q)
        q = q + h * p
        p = p + h / 2 * force(q)
        out.append(np.concatenate([q, p]))
    return np.array(out)


def loop_area(q: np.ndarray, p: np.ndarray) -> float:
    """Орієнтована площа замкненої ламаної: ½ Σ (qᵢ pᵢ₊₁ − qᵢ₊₁ pᵢ)."""
    return 0.5 * float(np.sum(q * np.roll(p, -1) - np.roll(q, -1) * p))
