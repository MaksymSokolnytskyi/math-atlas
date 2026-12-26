"""Функції, задані рядами й добутками (Шварц, гл. IV §11, с. 777–791): почленне диференціювання
(теорема 111), логарифмічна похідна добутку (теорема 112), приклади Вейєрштрасса й пилки."""

from __future__ import annotations

import math
from collections.abc import Callable, Sequence

import numpy as np

# ── Рівномірна збіжність функцій нічого не каже про похідні ────────────────────────────────


def fast_oscillation(x, n: int):
    """(IV, 11; 2)–(3): f_n(x) = e^{in²x}/n та її похідна in·e^{in²x}."""
    e = np.exp(1j * n * n * np.asarray(x, float))
    return e / n, 1j * n * e


def weierstrass_sine(x, terms: int = 30, a: float = 0.5, b: float = 3.0):
    """(IV, 11; 4): S(x) = Σ_{n<terms} aⁿ sin(bⁿx)."""
    x = np.asarray(x, float)
    return sum(a**n * np.sin(b**n * x) for n in range(terms))


def _bump_hat(w):
    """Гладка функція з носієм [1/2, 2] і значенням 1 у точці 1."""
    u = (np.asarray(w, float) - 1.25) / 0.75
    inside = np.abs(u) < 1 - 1e-12
    out = np.zeros_like(u)
    out[inside] = np.exp(1 / (1 - 1 / 9) - 1 / (1 - u[inside] ** 2))
    return out


def lacunary_kernel(t: np.ndarray, nodes: int = 600) -> np.ndarray:
    """φ(t) = (1/2π)∫ φ̂(ω)e^{−iωt}dω: ∫φ(t)e^{iωt}dt = φ̂(ω) дорівнює 1 при ω = 1 і 0 поза [1/2, 2]."""
    w = np.linspace(0.5, 2.0, nodes)
    return (
        (_bump_hat(w)[None, :] * np.exp(-1j * np.outer(t, w))).sum(axis=1)
        * (w[1] - w[0])
        / (2 * math.pi)
    )


def extract_term(x0: float, n: int, a: float = 0.5, b: float = 3.0) -> complex:
    """∫ φ(t) S(x₀ + b^{−n}t) dt = aⁿ e^{ibⁿx₀}/(2i): ядро «вирізає» з ряду один доданок.

    Для функції, диференційовної в x₀, цей інтеграл був би o(b^{−n})."""
    t = np.linspace(-300, 300, 12001)
    vals = weierstrass_sine(x0 + t * b**-n, terms=n + 4, a=a, b=b)
    return complex(np.sum(lacunary_kernel(t) * vals) * (t[1] - t[0]))


# ── Теорема 111 ────────────────────────────────────────────────────────────────────────────


def term_by_term(u: Callable[[int, np.ndarray], np.ndarray], x, terms: Sequence[int]) -> np.ndarray:
    """Часткова сума Σ_{n ∈ terms} u(n, x)."""
    x = np.asarray(x, float)
    return sum(u(n, x) for n in terms)


def fourier_derivative(x, k: int, s: float, terms: int) -> np.ndarray:
    """k-та похідна часткової суми Σ_{1≤n≤terms} sin(nx)/n^s: Σ n^{k−s} sin(nx + kπ/2), (IV, 11; 16)."""
    x = np.asarray(x, float)
    n = np.arange(1.0, terms + 1)
    return (n ** (k - s) * np.sin(np.multiply.outer(x, n) + k * math.pi / 2)).sum(axis=-1)


def sine_cubes(x):
    """Σ sin(nx)/n³ на [0, 2π]: π²x/6 − πx²/4 + x³/12."""
    x = np.asarray(x, float)
    return math.pi**2 * x / 6 - math.pi * x**2 / 4 + x**3 / 12


# ── Пилка: (IV, 11; 17)–(18) ───────────────────────────────────────────────────────────────


def sawtooth_partial(x, m: int) -> np.ndarray:
    """Σ_{1≤n≤m} sin(2πnx)/(πn)."""
    x = np.asarray(x, float)
    n = np.arange(1, m + 1)
    return (np.sin(2 * math.pi * np.multiply.outer(x, n)) / (math.pi * n)).sum(axis=-1)


def sawtooth(x) -> np.ndarray:
    """(IV, 11; 18): 1/2 − x на ]0, 1[ і 0 на кінцях."""
    x = np.asarray(x, float)
    return np.where((x > 0) & (x < 1), 0.5 - x, 0.0)


def sawtooth_remainder_bound(m: int, delta: float) -> float:
    """Оцінка Абеля залишку на [δ, 1 − δ]: 2/(π(m + 1)|e^{2iπδ} − 1|)."""
    return 2 / (math.pi * (m + 1) * abs(np.exp(2j * math.pi * delta) - 1))


def sawtooth_derivative_partial(x, m: int) -> np.ndarray:
    """(IV, 11; 17₂): 2Σ_{1≤n≤m} cos 2πnx = sin((2m + 1)πx)/sin πx − 1."""
    x = np.asarray(x, float)
    n = np.arange(1, m + 1)
    return 2 * np.cos(2 * math.pi * np.multiply.outer(x, n)).sum(axis=-1)


# ── Логарифмічна похідна: теорема 112 ──────────────────────────────────────────────────────


def exp_log_derivative(g: Callable[[float], complex], a: float, x: float) -> complex:
    """(IV, 11; 24): f(x)/f(a) = exp ∫_a^x g, якщо f'/f = g."""
    t, w = np.polynomial.legendre.leggauss(60)
    s = 0.5 * (x - a) * t + 0.5 * (x + a)
    return complex(np.exp(0.5 * (x - a) * sum(wi * g(si) for wi, si in zip(w, s, strict=True))))


def cotangent_partial(x, m: int) -> np.ndarray:
    """1/x + Σ_{1≤n≤m} 2x/(x² − n²) — почленна логарифмічна похідна πxΠ(1 − x²/n²)."""
    x = np.asarray(x, float)
    n = np.arange(1, m + 1)
    return 1 / x + (2 * x[..., None] / (x[..., None] ** 2 - n**2)).sum(axis=-1)


def gamma_reciprocal_partial(x: float, m: int) -> float:
    """Добуток Вейєрштрасса 1/Γ(1 + x) = e^{γx}Π(1 + x/n)e^{−x/n}, m множників."""
    n = np.arange(1, m + 1)
    return float(math.exp(np.euler_gamma * x) * np.prod((1 + x / n) * np.exp(-x / n)))


def digamma_partial(x: float, m: int) -> float:
    """ψ(1 + x) = −γ + Σ_{n≥1}(1/n − 1/(n + x)), m доданків."""
    n = np.arange(1, m + 1)
    return float(-np.euler_gamma + np.sum(1 / n - 1 / (n + x)))


def cosine_product(x, m: int) -> np.ndarray:
    """Π_{1≤n≤m} cos(x/2ⁿ) → sin x/x."""
    x = np.asarray(x, float)
    return np.prod([np.cos(x / 2**n) for n in range(1, m + 1)], axis=0)


def tangent_sum(x, m: int) -> np.ndarray:
    """Σ_{1≤n≤m} 2^{−n} tg(x/2ⁿ) → 1/x − ctg x (|x| < π)."""
    x = np.asarray(x, float)
    return sum(np.tan(x / 2**n) / 2**n for n in range(1, m + 1))


# ── Рівняння теплопровідності ──────────────────────────────────────────────────────────────


def heat_series(t: float, x, b: Sequence[float], dt: int = 0, dx: int = 0) -> np.ndarray:
    """∂_t^{dt}∂_x^{dx} Σ b_n e^{−n²t} sin nx (почленно), n = 1, …, len(b)."""
    x = np.asarray(x, float)
    n = np.arange(1, len(b) + 1)
    c = np.asarray(b, float) * (-(n.astype(float) ** 2)) ** dt * np.exp(-(n**2) * t) * n**dx
    return (c * np.sin(np.multiply.outer(x, n) + dx * math.pi / 2)).sum(axis=-1)
