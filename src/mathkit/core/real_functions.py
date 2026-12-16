"""Дійсні функції дійсної змінної (Шварц, гл. III §2): однобічні границі, коливання, розриви першого
роду, однобічні похідні, Ролль/Лагранж/Тейлор, монотонні функції зі зліченними розривами,
функція Дарбу, опуклі функції з однобічними похідними."""

from __future__ import annotations

import math
from collections.abc import Callable
from fractions import Fraction

import numpy as np

from mathkit.core.cardinality import rationals_in_unit

Fn = Callable[[float], float]


# ── Однобічні границі, коливання, стрибок ───────────────────────────────────────


def one_sided(f: Fn, a: float, side: int, hs=None) -> float:
    """Наближення f(a ± 0): значення f(a + side·h) для малого h (береться останнє з hs)."""
    hs = hs or [10.0**-k for k in range(3, 9)]
    return float(f(a + side * hs[-1]))


def oscillation(left: float, value: float, right: float) -> float:
    """Коливання в точці розриву першого роду: max попарних відстаней f(a−0), f(a), f(a+0)."""
    return max(abs(value - left), abs(value - right), abs(left - right))


def jump(left: float, right: float) -> float:
    """Стрибок f(a+0) − f(a−0); значення f(a) в нього не входить."""
    return right - left


# ── Монотонна функція зі зліченною щільною множиною розривів (III, 2; 6) ───────────


def staircase(x, n_terms: int = 400) -> float:
    """f(x) = Σ_{r ∈ ℚ∩]0,1[, r < x} h(r), h(r_k) = 2⁻ᵏ (переліком Калкіна — Вілфа).
    Строго зростає, неперервна зліва, у кожному rₖ стрибок 2⁻ᵏ (с. 202–203)."""
    return float(sum(2.0**-k for k, r in enumerate(rationals_in_unit(n_terms), 1) if r < x))


def staircase_jumps(n_terms: int = 400) -> list[tuple[Fraction, float]]:
    """(rₖ, h(rₖ)) — точки розриву (точні дроби: float(2/5) > 2/5!) і стрибки."""
    return [(r, 2.0**-k) for k, r in enumerate(rationals_in_unit(n_terms), 1)]


def big_jumps(threshold: float, n_terms: int = 400) -> list[float]:
    """Розриви з коливанням ≥ threshold — їх скінченно багато (ядро доведення теореми 3)."""
    return [float(r) for r, h in staircase_jumps(n_terms) if h >= threshold]


# ── Похідні: однобічні, теореми про середнє ─────────────────────────────────────


def right_derivative(f: Fn, a: float, h: float = 1e-7) -> float:
    return (f(a + h) - f(a)) / h


def left_derivative(f: Fn, a: float, h: float = 1e-7) -> float:
    return (f(a) - f(a - h)) / h


def roots_on_grid(
    g: Callable[[np.ndarray], np.ndarray], a: float, b: float, n: int = 20001
) -> list[float]:
    """Корені g на ]a, b[ за зміною знаку (уточнення бісекцією)."""
    x = np.linspace(a, b, n)[1:-1]
    y = g(x)
    out = []
    for i in np.flatnonzero(np.sign(y[:-1]) * np.sign(y[1:]) <= 0):
        lo, hi = x[i], x[i + 1]
        if y[i] == 0:
            out.append(float(lo))
            continue
        for _ in range(60):
            mid = (lo + hi) / 2
            if np.sign(g(np.array([mid]))[0]) == np.sign(g(np.array([lo]))[0]):
                lo = mid
            else:
                hi = mid
        out.append((lo + hi) / 2)
    return sorted(set(np.round(out, 12)))


def mean_value_points(f, df, a: float, b: float) -> list[float]:
    """Усі c ∈ ]a, b[ з f'(c) = (f(b) − f(a))/(b − a) — теорема 5 гарантує хоча б одну."""
    slope = (f(b) - f(a)) / (b - a)
    return roots_on_grid(lambda x: df(x) - slope, a, b)


def taylor_poly(derivs: list[float], h: float) -> float:
    """f(x) + h f'(x) + … + hᵐ/m! f⁽ᵐ⁾(x) за списком похідних у точці x."""
    return sum(d * h**k / math.factorial(k) for k, d in enumerate(derivs))


def taylor_theta(f, derivs_at_x: list[float], d_next, x: float, h: float) -> list[float]:
    """θ ∈ ]0, 1[ у (III, 2; 4): f(x+h) − Tₘ = hᵐ⁺¹/(m+1)! f⁽ᵐ⁺¹⁾(x + θh)."""
    m = len(derivs_at_x) - 1
    rem = f(x + h) - taylor_poly(derivs_at_x, h)
    lam = rem * math.factorial(m + 1) / h ** (m + 1)
    return roots_on_grid(lambda t: d_next(x + t * h) - lam, 0.0, 1.0)


def taylor_aux(f_derivs: list[Callable], b: float, lam: float) -> Callable[[float], float]:
    """Допоміжна функція (III, 2; 5): g(x) = f(b) − Σ_{k≤m} (b−x)ᵏ/k! f⁽ᵏ⁾(x) − (b−x)ᵐ⁺¹/(m+1)! λ."""
    m = len(f_derivs) - 1

    def g(x):
        s = sum((b - x) ** k / math.factorial(k) * f_derivs[k](x) for k in range(m + 1))
        return f_derivs[0](b) - s - (b - x) ** (m + 1) / math.factorial(m + 1) * lam

    return g


# ── Похідна без неперервності: функція Дарбу ───────────────────────────────────


def darboux(x):
    """f(x) = x² sin(1/x), f(0) = 0: диференційовна всюди, f' розривна в 0."""
    x = np.asarray(x, float)
    with np.errstate(divide="ignore", invalid="ignore"):
        return np.where(x == 0, 0.0, x**2 * np.sin(1 / np.where(x == 0, 1, x)))


def darboux_prime(x):
    """f'(x) = 2x sin(1/x) − cos(1/x) при x ≠ 0, f'(0) = 0."""
    x = np.asarray(x, float)
    safe = np.where(x == 0, 1, x)
    return np.where(x == 0, 0.0, 2 * x * np.sin(1 / safe) - np.cos(1 / safe))


# ── Опуклі функції ────────────────────────────────────────────────────────────────


def chord_gap(f, a: float, b: float, t) -> np.ndarray:
    """t f(a) + (1−t) f(b) − f(ta + (1−t)b) — для опуклої ≥ 0 (III, 2; 6)."""
    t = np.asarray(t, float)
    return t * f(a) + (1 - t) * f(b) - f(t * a + (1 - t) * b)


def is_convex_sampled(f, lo: float, hi: float, rng, trials: int = 400, tol: float = 1e-10) -> bool:
    a, b = rng.uniform(lo, hi, (2, trials))
    t = rng.uniform(0, 1, trials)
    return bool(np.all(chord_gap(f, a, b, t) >= -tol))


def jensen_gap(f, xs, ws) -> float:
    """Σwᵢf(xᵢ)/Σwᵢ − f(Σwᵢxᵢ/Σwᵢ) ≥ 0 (III, 2; 7) — f векторизована."""
    xs, ws = np.asarray(xs, float), np.asarray(ws, float)
    return float((ws * f(xs)).sum() / ws.sum() - f((ws * xs).sum() / ws.sum()))


def kinked_convex(n_terms: int = 60):
    """g(x) = Σ 2⁻ᵏ |x − rₖ| по раціональних rₖ ∈ ]0,1[: опукла, недиференційовна на щільній
    зліченній множині (у rₖ злам 2·2⁻ᵏ) — межовий випадок теореми 7₂, 2°."""
    pts = np.array([float(r) for r in rationals_in_unit(n_terms)])
    wts = 2.0 ** -np.arange(1, n_terms + 1)

    def g(x):
        x = np.asarray(x, float)
        return (wts * np.abs(x[..., None] - pts)).sum(-1)

    def right(x):
        x = np.asarray(x, float)
        return (wts * np.where(x[..., None] >= pts, 1.0, -1.0)).sum(-1)

    def left(x):
        x = np.asarray(x, float)
        return (wts * np.where(x[..., None] > pts, 1.0, -1.0)).sum(-1)

    return g, left, right, pts, wts
