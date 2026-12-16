"""Умовні екстремуми (Шварц, III §10).

Розв'язувач системи Лагранжа (III, 10; 5) Ньютоном, найближча точка гіперповерхні (III, 10; 8–9),
зважені «норми» порядку p (III, 10; 10), середні порядку p, ліміти p → 0, ∞ (III, 10; 12, 17),
нерівності Гельдера (III, 10; 28) і Мінковського (III, 10; 18).
"""

from __future__ import annotations

from collections.abc import Callable

import numpy as np

from mathkit.core.derivatives import jacobian


def lagrange_newton(
    grad_f: Callable, g: Callable, x0: np.ndarray, lam0: np.ndarray | None = None, iters: int = 50
) -> tuple[np.ndarray, np.ndarray]:
    """Розв'язує ∇f(x) = Σ λᵢ ∇gᵢ(x), g(x) = 0 — m + n рівнянь (III, 10; 5) + (III, 10; 1).

    Якобіан системи береться чисельно. Повертає (x, λ).
    """
    x = np.asarray(x0, dtype=float)
    m = len(np.atleast_1d(g(x)))
    lam = np.zeros(m) if lam0 is None else np.asarray(lam0, dtype=float)
    n = len(x)

    def residual(z):
        xx, ll = z[:n], z[n:]
        jg = np.atleast_2d(jacobian(g, xx))
        return np.r_[grad_f(xx) - jg.T @ ll, np.atleast_1d(g(xx))]

    z = np.r_[x, lam]
    for _ in range(iters):
        r = residual(z)
        nr = np.linalg.norm(r)
        if nr < 1e-12:
            break
        step = np.linalg.lstsq(jacobian(residual, z), r, rcond=None)[0]
        t = 1.0
        with np.errstate(invalid="ignore", divide="ignore"):
            while t > 1e-6:  # демпфування: крок, що не дає NaN і зменшує нев'язку
                r_new = residual(z - t * step)
                if np.all(np.isfinite(r_new)) and np.linalg.norm(r_new) < nr:
                    break
                t /= 2
        z = z - t * step
    return z[:n], z[n:]


def weighted_norm(x: np.ndarray, p: float, c: np.ndarray | None = None) -> float:
    """‖X‖_p = (Σ cᵢ|Xᵢ|ᵖ)^{1/p} (III, 10; 10); p = ∞ — max, p = 0 — Π|Xᵢ|^{cᵢ} (Σcᵢ = 1)."""
    x = np.abs(np.asarray(x, dtype=complex))
    c = np.ones(len(x)) if c is None else np.asarray(c, dtype=float)
    if np.isinf(p):
        return float(x.max())
    if p == 0:
        return float(np.prod(x**c))
    return float(np.sum(c * x**p) ** (1 / p))


def power_mean_curve(x: np.ndarray, c: np.ndarray, ps: np.ndarray) -> np.ndarray:
    """Середні порядку p для набору p (наслідок 2: неспадна функція p)."""
    return np.array([weighted_norm(x, p, c) for p in ps])


def holder_gap(x, y, p, q, c=None) -> float:
    """‖X‖_p ‖Y‖_q − ‖XY‖_r при 1/r = 1/p + 1/q (≥ 0 за теоремою 36)."""
    r = 1 / (1 / p + 1 / q)
    return weighted_norm(x, p, c) * weighted_norm(y, q, c) - weighted_norm(
        np.asarray(x) * np.asarray(y), r, c
    )


def minkowski_gap(x, y, p, c=None) -> float:
    """‖X‖_p + ‖Y‖_p − ‖X + Y‖_p (≥ 0 при p ≥ 1 за теоремою 35)."""
    return (
        weighted_norm(x, p, c)
        + weighted_norm(y, p, c)
        - weighted_norm(np.asarray(x) + np.asarray(y), p, c)
    )


def holder_extremal(x: np.ndarray, p: float, c: np.ndarray | None = None) -> np.ndarray:
    """Вектор Y, на якому |Σ cᵢXᵢYᵢ| = ‖X‖_p‖Y‖_{p'}: Yᵢ = |Xᵢ|^{p−1} sign Xᵢ (виноска с. 366)."""
    x = np.asarray(x, dtype=float)
    return np.sign(x) * np.abs(x) ** (p - 1)


def closest_point_ellipse(a: float, b: float, pt: np.ndarray) -> list[np.ndarray]:
    """Основи нормалей з pt до еліпса x²/a² + y²/b² = 1 (III, 10; 8): xᵢ − bᵢ = λ ∂g/∂xᵢ.

    З (x − p₁) = λ x/a², (y − p₂) = λ y/b² маємо x = p₁a²/(a² − λ), y = p₂b²/(b² − λ). Корені
    рівняння g = 0 за λ шукаємо через многочлен четвертого степеня.
    """
    p1, p2 = float(pt[0]), float(pt[1])
    a2, b2 = a * a, b * b
    # (p₁a/(a² − λ))² + (p₂b/(b² − λ))² = 1  ⇔  p₁²a²(b² − λ)² + p₂²b²(a² − λ)² = (a² − λ)²(b² − λ)²
    u = np.poly1d([-1.0, a2])
    v = np.poly1d([-1.0, b2])
    poly = v**2 * (p1**2 * a2) + u**2 * (p2**2 * b2) - u**2 * v**2
    feet = []
    for lam in poly.roots:
        if abs(lam.imag) > 1e-9:
            continue
        lam = lam.real
        feet.append(np.array([p1 * a2 / (a2 - lam), p2 * b2 / (b2 - lam)]))
    return feet
