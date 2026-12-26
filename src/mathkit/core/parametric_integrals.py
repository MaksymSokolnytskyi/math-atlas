"""Інтеграли, залежні від параметра (Шварц, гл. IV §11, с. 792–810): неперервність (теореми 114, 116),
диференціювання під знаком інтеграла (теореми 115, 117), інтеграл Діріхле (теорема 118),
подільність диференційовних функцій (теореми 119–120)."""

from __future__ import annotations

import math
from collections.abc import Callable, Sequence

import numpy as np
from scipy.integrate import quad, quad_vec

# ── Теореми 114–115 і контрприклади без мажоранти ──────────────────────────────────────────


def integral(h: Callable[[float, float], float], x: float, a: float, b: float) -> float:
    """f(x) = ∫_a^b h(x, t) dt (межі можуть бути нескінченні)."""
    return quad(lambda t: h(x, t), a, b, limit=400)[0]


def escaping_mass(x: float, t):
    """h(x, t) = x³e^{−x²t} і ∂h/∂x на t ≥ 0: f(x) = x, але ∫∂h/∂x(0, t)dt = 0 ≠ f'(0) = 1."""
    t = np.asarray(t, float)
    e = np.exp(-x * x * t)
    return x**3 * e, (3 * x * x - 2 * x**4 * t) * e


def leibniz(
    h: Callable[[float, float], float],
    hx: Callable[[float, float], float],
    lo: tuple[Callable, Callable],
    hi: tuple[Callable, Callable],
    x: float,
) -> float:
    """d/dx ∫_{α(x)}^{β(x)} h(x, t)dt = ∫ ∂h/∂x + h(x, β)β' − h(x, α)α'; lo = (α, α'), hi = (β, β')."""
    a, b = lo[0](x), hi[0](x)
    inner = quad(lambda t: hx(x, t), a, b, limit=400)[0]
    return inner + h(x, b) * hi[1](x) - h(x, a) * lo[1](x)


# ── Невласні інтеграли з параметром: приклад 1 ─────────────────────────────────────────────


def cauchy_transform(x, c: float, order: int = 0) -> np.ndarray:
    """(IV, 11; 48) і її похідна: ∫_{−c}^{c} (it)^{order} e^{itx}/(1 + t²) dt, order = 0 або 1."""
    x = np.atleast_1d(np.asarray(x, float))
    n = max(4001, int(40 * c * (1 + np.abs(x).max())) | 1)
    t = np.linspace(0, c, n)
    w = np.full(n, 2.0)
    w[1::2] = 4.0
    w[[0, -1]] = 1.0
    w *= t[1] / 3
    if order == 0:
        return np.array([2 * np.sum(w * np.cos(t * xi) / (1 + t * t)) for xi in x])
    return np.array([-2 * np.sum(w * t * np.sin(t * xi) / (1 + t * t)) for xi in x])


def cauchy_tail_bound(c: float, delta: float) -> float:
    """(IV, 11; 47₂): |∫_{|c, →∞[} it e^{itx}/(1 + t²)dt| ≤ c/(1 + c²) · 2/δ при c ≥ 1, |x| ≥ δ."""
    return c / (1 + c * c) * 2 / delta


# ── Теорема 118 ────────────────────────────────────────────────────────────────────────────


def _sinc(t):
    return np.sinc(np.asarray(t, float) / math.pi)


def damped_dirichlet(x: float, c: float) -> float:
    """∫_0^c e^{−xt} sin t/t dt (по півперіодах)."""
    t, w = np.polynomial.legendre.leggauss(16)
    k = max(1, math.ceil(c / math.pi))
    edges = np.linspace(0, c, k + 1)
    half = np.diff(edges) / 2
    s = (edges[:-1] + half)[:, None] + half[:, None] * t
    return float(np.sum(half[:, None] * w * np.exp(-x * s) * _sinc(s)))


def damped_tail_bound(x: float, c: float) -> float:
    """(IV, 11; 54): |∫_c^{→∞} e^{−xt} sin t/t dt| ≤ 2e^{−xc}/c."""
    return 2 * math.exp(-x * c) / c


def damped_dirichlet_exact(x: float) -> float:
    """(IV, 11; 59): J(x) = π/2 − arctg x."""
    return math.pi / 2 - math.atan(x)


# ── Подільність: теореми 119–120 ───────────────────────────────────────────────────────────


def hadamard_quotient(dk: Callable[[np.ndarray], float], x: Sequence[float], k: int):
    """(IV, 11; 62): V(x) = ∫₀¹ ∂^kU/∂x_N^k(x', t x_N)(1 − t)^{k−1}/(k − 1)! dt; dk — це ∂^kU/∂x_N^k."""
    x = np.asarray(x, float)

    def integrand(t):
        y = x.copy()
        y[-1] *= t
        return np.asarray(dk(y), float) * (1 - t) ** (k - 1) / math.factorial(k - 1)

    return quad_vec(integrand, 0, 1, epsabs=1e-12)[0]


def hadamard_components(grad: Callable[[np.ndarray], np.ndarray], x: Sequence[float], n: int):
    """(IV, 11; 69): V_i(x) = ∫₀¹ ∂U/∂x_i(x_1..x_n, t x_{n+1}..t x_N) dt, i = n + 1, …, N."""
    x = np.asarray(x, float)
    scale = np.arange(x.size) >= n
    return quad_vec(lambda t: grad(np.where(scale, t * x, x))[n:], 0, 1, epsabs=1e-12)[0]


def circle_quotient(x, y) -> np.ndarray:
    """V = (cos f − 1)/f², f = x² + y² − 1: на колі f = 0 дорівнює −1/2 (наслідок 1 теореми 119)."""
    f = np.asarray(x, float) ** 2 + np.asarray(y, float) ** 2 - 1
    return -0.5 * np.sinc(f / (2 * math.pi)) ** 2
