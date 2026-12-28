"""Квазімногочлени: частинний розв'язок із резонансом, простори, інваріантні щодо зсувів, комплексна амплітуда,
період слабко нелінійних коливань; віброізоляція, згасання чорної діри, рекурсії, теплове розширення."""

from __future__ import annotations

import math

import numpy as np
from scipy.special import ellipk

# ── Неоднорідні рівняння ─────────────────────────────────────────────────────────────────


def taylor_at(coeffs, lam: complex) -> np.ndarray:
    """c_j = a⁽ʲ⁾(λ)/j! для a(z) = zⁿ + a₁zⁿ⁻¹ + … (coeffs = [1, a₁, …, aₙ])."""
    p, out = np.poly1d(np.asarray(coeffs, dtype=complex)), []
    for j in range(p.order + 1):
        out.append(np.polyval(p.deriv(j).coeffs if j else p.coeffs, lam) / math.factorial(j))
    return np.array(out)


def particular(coeffs, lam: complex, p, tol: float = 1e-9) -> tuple[int, np.ndarray]:
    """(ν, q): x = tᵛ·e^{λt}·q(t) — розв'язок a(D)x = e^{λt}·p(t); p, q — коефіцієнти за зростанням степенів."""
    c = taylor_at(coeffs, lam)
    nu = int(np.argmax(np.abs(c) > tol))
    k = len(p)
    m = np.zeros((k, k), dtype=complex)
    for col in range(k):
        for j in range(nu, min(len(c), nu + col + 1)):
            m[nu + col - j, col] += c[j] * math.perm(nu + col, j)
    return nu, np.linalg.solve(m, np.asarray(p, dtype=complex))


def quasi(lam: complex, q, t: np.ndarray, nu: int = 0) -> np.ndarray:
    return (
        np.exp(lam * np.asarray(t)) * np.asarray(t) ** nu * np.polynomial.polynomial.polyval(t, q)
    )


def shift_dimension(f, t: np.ndarray, shifts: np.ndarray, tol: float = 1e-8) -> int:
    """Розмірність простору, натягнутого на зсуви f(t + s)."""
    s = np.linalg.svd(np.array([f(t + a) for a in shifts]), compute_uv=False)
    return int(np.sum(s > tol * s[0]))


# ── Коливання під дією сили ──────────────────────────────────────────────────────────────


def amplitude(nu, omega: float = 1.0, k: float = 0.0) -> np.ndarray:
    """Комплексна амплітуда C = 1/(ω² − ν² + ikν) рівняння ẍ + kẋ + ω²x = cos νt."""
    nu = np.asarray(nu, dtype=float)
    return 1 / (omega**2 - nu**2 + 1j * k * nu)


def from_rest(t: np.ndarray, nu: float, omega: float = 1.0) -> np.ndarray:
    """Розв'язок ẍ + ω²x = cos νt, x(0) = ẋ(0) = 0, без ділення на нуль при ν = ω."""
    half, mean = (omega - nu) / 2, (omega + nu) / 2
    return (
        np.asarray(t)
        / (2 * mean)
        * np.sinc(half * np.asarray(t) / math.pi)
        * np.sin(mean * np.asarray(t))
    )


def pendulum_period(a) -> np.ndarray:
    """Точний період ẍ = −sin x з амплітудою a."""
    return 4 * ellipk(np.sin(np.asarray(a) / 2) ** 2)


def pendulum_cubic(a: float, t: np.ndarray) -> np.ndarray:
    """A·cos t + A³[(cos t − cos 3t)/192 + t·sin t/16]."""
    return a * np.cos(t) + a**3 * ((np.cos(t) - np.cos(3 * t)) / 192 + t * np.sin(t) / 16)


def weak_period(a: float, omega: float, square: float, cube: float) -> float:
    """Період ẍ + ω²x + square·x² + cube·x³ = 0 з точністю до A²."""
    return (
        2
        * math.pi
        / omega
        * (1 + (5 * square**2 / (12 * omega**4) - 3 * cube / (8 * omega**2)) * a**2)
    )


# ── Задачі ───────────────────────────────────────────────────────────────────────────────


def transmission(nu, k: float, omega: float = 1.0) -> np.ndarray:
    """Яка частка сили машини на пружинах із тертям k доходить до підлоги."""
    nu = np.asarray(nu, dtype=float)
    return np.abs((omega**2 + 1j * k * nu) * amplitude(nu, omega, k))


def prony(x: np.ndarray, order: int, step: float) -> tuple[np.ndarray, np.ndarray]:
    """(λ, c): x_j ≈ Σ c·e^{λ·j·step}; рекурентне рівняння — методом найменших квадратів."""
    x = np.asarray(x, dtype=complex)
    h = np.array([x[j : j + order] for j in range(len(x) - order)])
    a = np.linalg.lstsq(h, x[order:], rcond=None)[0]
    z = np.roots(np.concatenate([[1], -a[::-1]]))
    v = np.power(z[None, :], np.arange(len(x))[:, None])
    return np.log(z) / step, np.linalg.lstsq(v, x, rcond=None)[0]


def black_hole(frequency: float, decay: float) -> tuple[float, float]:
    """(маса в масах Сонця, спін) за частотою й часом згасання основної моди (наближення Берті та ін., 2006)."""
    quality = math.pi * frequency * decay
    spin = 1 - ((quality - 0.7) / 1.4187) ** (-1 / 0.4990)
    mass = (1.5251 - 1.1568 * (1 - spin) ** 0.1292) / (2 * math.pi * frequency * 4.925491e-6)
    return mass, spin


def divide_and_conquer(a: int, power: float, levels: int, b: int = 2) -> np.ndarray:
    """Робота T(bᵏ) = a·T(bᵏ⁻¹) + bᵏᵖ, T(1) = 1, розкладена за рівнями дерева рекурсії (корінь — перший)."""
    return np.array(
        [
            a**j * float(b ** (levels - j)) ** power if j < levels else float(a**levels)
            for j in range(levels + 1)
        ]
    )


def mean_shift(square: float, omega: float, a: float) -> float:
    """Середнє зміщення коливань ẍ + ω²x + square·x² = 0 з амплітудою a, у другому порядку."""
    return -square * a**2 / (2 * omega**2)


def lennard_jones(r):
    """(U, U′) в одиницях глибини ями й рівноважної відстані."""
    r = np.asarray(r, dtype=float)
    return r**-12 - 2 * r**-6, -12 * r**-13 + 12 * r**-7


def mean_bond(temperature: float) -> float:
    """Середня довжина зв'язку Леннарда-Джонса за Больцманом (температура — у частках глибини ями)."""
    r = np.linspace(0.7, 1.6, 6001)
    w = np.exp(-(lennard_jones(r)[0] + 1) / temperature)
    return float((r * w).sum() / w.sum())
