"""Простори 𝓛ᵖ (Шварц, гл. IV §4, с. 561–572): норма Nₚ(f) = (∫* |f|ᵖ)^(1/p), Мінковський і Гельдер
для функцій, вкладення 𝓛ᵖ ⊂ 𝓛ʳ при скінченній мірі й контрприклади, нееквівалентність норм Nₚ на
C[0, 1], інтерполяційна нерівність (наслідок 4) і логарифмічна опуклість ξ ↦ ln N_(1/ξ)(f);
задачі — степеневі функції x^(−a)(1 + x)^(−b) і моменти розподілу Стьюдента."""

from __future__ import annotations

import math
from collections.abc import Callable

import numpy as np
from scipy import integrate, special

# ── норми ─────────────────────────────────────────────────────────────────────


def lp_norm(f: Callable[[float], float], a: float, b: float, p: float, points=None) -> float:
    """Nₚ(f) на [a, b] (b може бути ∞) відносно dx — адаптивна квадратура scipy."""
    val, _ = integrate.quad(lambda x: abs(f(x)) ** p, a, b, points=points, limit=400)
    return val ** (1 / p)


def grid_norm(values: np.ndarray, dx: float, p: float) -> float:
    """Nₚ сіткової функції: (Σ |fᵢ|ᵖ dx)^(1/p) — інтеграл від етажної функції."""
    return float((np.sum(np.abs(values) ** p) * dx) ** (1 / p))


def minkowski_gap(f: np.ndarray, g: np.ndarray, dx: float, p: float) -> float:
    """Nₚ(f) + Nₚ(g) − Nₚ(f + g) ≥ 0 (теорема 40)."""
    return grid_norm(f, dx, p) + grid_norm(g, dx, p) - grid_norm(f + g, dx, p)


def holder_gap(f: np.ndarray, g: np.ndarray, dx: float, p: float, q: float) -> float:
    """Nₚ(f)·N_q(g) − N_r(fg) ≥ 0, 1/r = 1/p + 1/q (теорема 46)."""
    r = 1 / (1 / p + 1 / q)
    return grid_norm(f, dx, p) * grid_norm(g, dx, q) - grid_norm(f * g, dx, r)


def conjugate(p: float) -> float:
    """p′ з 1/p + 1/p′ = 1, тобто p′ = p/(p − 1) (у Шварца на с. 568 — друкарська помилка 1/(1 − p))."""
    return math.inf if p == 1 else p / (p - 1)


def cauchy_schwarz_gap(f: np.ndarray, g: np.ndarray, dx: float) -> float:
    """N₂(f)N₂(g) − |∫ f ḡ| ≥ 0 для комплексних f, g (IV, 4; 58)."""
    inner = np.sum(f * np.conj(g)) * dx
    return grid_norm(f, dx, 2) * grid_norm(g, dx, 2) - abs(inner)


# ── вкладення і контрприклади ─────────────────────────────────────────────────


def inclusion_constant(mass: float, r: float, p: float) -> float:
    """‖μ‖^(1/r − 1/p): N_r(f) ≤ ‖μ‖^(1/r − 1/p) Nₚ(f) при r ≤ p (IV, 4; 61₂)."""
    return mass ** (1 / r - 1 / p)


def power_in_lp_near0(a: float, p: float) -> bool:
    """x^(−a) ∈ 𝓛ᵖ(]0, 1]) ⇔ ap < 1."""
    return a * p < 1


def power_in_lp_at_inf(a: float, p: float) -> bool:
    """x^(−a) ∈ 𝓛ᵖ([1, ∞[) ⇔ ap > 1."""
    return a * p > 1


def lp_interval(a: float, b: float) -> tuple[float, float]:
    """Задача 1: f = x^(−a)(1 + x)^(−b) на ]0, ∞[ (0 ≤ a, a + b > 0) лежить у 𝓛ᵖ ⇔ ap < 1 < (a + b)p,
    тобто p ∈ ]1/(a + b), 1/a[ ∩ [1, ∞[ (при a = 0 права межа ∞)."""
    lo = 1 / (a + b)
    hi = math.inf if a == 0 else 1 / a
    return max(lo, 1.0), hi


def power_tail_norm_p(a: float, b: float, p: float) -> float:
    """∫₀^∞ x^(−ap)(1 + x)^(−bp) dx = B(1 − ap, (a + b)p − 1) — бета-функція (скінченна в інтервалі)."""
    return float(special.beta(1 - a * p, (a + b) * p - 1))


# ── нееквівалентність норм на C[0, 1] ────────────────────────────────────────


def tent(n: int, x: np.ndarray) -> np.ndarray:
    """fₙ(x) = n(1 − nx) на [0, 1/n], 0 далі (IV, 4; 61₂), рис. 16."""
    return np.where(x <= 1 / n, n * (1 - n * x), 0.0)


def tent_norm(n: int, p: float) -> float:
    """Nₚ(fₙ) = n^(1 − 1/p) (p + 1)^(−1/p) (IV, 4; 61₃)."""
    return n ** (1 - 1 / p) * (p + 1) ** (-1 / p)


def tent_ratio(n: int, p: float, q: float) -> float:
    """N_q(fₙ)/Nₚ(fₙ) → ∞ при q > p: жодної сталої k з N_q ≤ k Nₚ."""
    return tent_norm(n, q) / tent_norm(n, p)


# ── наслідок 4: інтерполяція ─────────────────────────────────────────────────


def interpolation_weights(p: float, q: float, r: float) -> tuple[float, float]:
    """α, β ≥ 0, α + β = 1 з 1/r = α/p + β/q (IV, 4; 61₄)."""
    alpha = (1 / r - 1 / q) / (1 / p - 1 / q)
    return alpha, 1 - alpha


def interpolation_gap(values: np.ndarray, dx: float, p: float, q: float, r: float) -> float:
    """Nₚ^α N_q^β − N_r ≥ 0."""
    al, be = interpolation_weights(p, q, r)
    return grid_norm(values, dx, p) ** al * grid_norm(values, dx, q) ** be - grid_norm(
        values, dx, r
    )


def log_norm_curve(norm_of_p: Callable[[float], float], xis: np.ndarray) -> np.ndarray:
    """ξ ↦ ln N_(1/ξ)(f) — опукла на інтервалі, де f ∈ 𝓛^(1/ξ)."""
    return np.array([math.log(norm_of_p(1 / xi)) for xi in xis])


# ── задача 2: моменти Стьюдента ──────────────────────────────────────────────


def student_abs_moment(nu: float, p: float) -> float:
    """E|T|ᵖ для t-розподілу з ν ступенями свободи, p < ν:
    ν^(p/2) Γ((p + 1)/2) Γ((ν − p)/2) / (√π Γ(ν/2)); при p ≥ ν — ∞."""
    if p >= nu:
        return math.inf
    lg = (
        (p / 2) * math.log(nu)
        + math.lgamma((p + 1) / 2)
        + math.lgamma((nu - p) / 2)
        - 0.5 * math.log(math.pi)
        - math.lgamma(nu / 2)
    )
    return math.exp(lg)


def student_abs_moment_numeric(nu: float, p: float) -> float:
    """E|T|ᵖ для Стьюдента квадратурою — незалежна перевірка формули через Γ-функції."""
    log_c = math.lgamma((nu + 1) / 2) - math.lgamma(nu / 2) - 0.5 * math.log(nu * math.pi)

    def pdf(t: float) -> float:
        return math.exp(log_c) * (1 + t * t / nu) ** (-(nu + 1) / 2)

    val, _ = integrate.quad(lambda t: 2 * abs(t) ** p * pdf(t), 0, math.inf, limit=400)
    return val


def student_lp_norm(nu: float, p: float) -> float:
    """Nₚ(T) = (E|T|ᵖ)^(1/p) — неспадна по p (наслідок 3 для ймовірнісної міри)."""
    return student_abs_moment(nu, p) ** (1 / p)
