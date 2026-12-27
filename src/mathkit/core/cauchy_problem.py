"""Задача Коші y' = L(x, y), y(x₀) = y₀ (Шварц, т. 2, гл. V §2): послідовні наближення (V, 2; 13) з
оцінкою (14), система безпеки, рівняння Вольтерри (19), апріорна оцінка (36), яка є нерівністю
Гронуолла, похідні розв'язку в початковій точці (71)."""

from __future__ import annotations

import math
from collections.abc import Callable

import numpy as np

# ── Послідовні наближення ──────────────────────────────────────────────────────────────────


def cumulative(values: np.ndarray, xs: np.ndarray, i0: int) -> np.ndarray:
    """∫_{x₀}^x g на сітці xs, x₀ = xs[i0]: формула Сімпсона по парах вузлів із поправкою, порядок 4."""
    h = xs[1] - xs[0]
    g = np.asarray(values, float)
    mid = np.empty_like(g[:-1])  # значення посередині комірок — кубічна інтерполяція
    mid[1:-1] = (9 * (g[1:-2] + g[2:-1]) - (g[:-3] + g[3:])) / 16
    mid[0] = (5 * g[0] + 15 * g[1] - 5 * g[2] + g[3]) / 16
    mid[-1] = (5 * g[-1] + 15 * g[-2] - 5 * g[-3] + g[-4]) / 16
    cells = h / 6 * (g[:-1] + 4 * mid + g[1:])
    total = np.concatenate([np.zeros_like(g[:1]), np.cumsum(cells, axis=0)])
    return total - total[i0]


def picard(field: Callable, xs: np.ndarray, i0: int, y0, n: int) -> list[np.ndarray]:
    """(13): f₀ ≡ y₀, f_k = y₀ + ∫ L(ξ, f_{k−1}(ξ)) dξ, k ≤ n, на рівномірній сітці xs, x₀ = xs[i0]."""
    y0 = np.atleast_1d(np.asarray(y0, float))
    f = np.tile(y0, (len(xs), 1))
    out = [f]
    for _ in range(n):
        g = np.array([np.atleast_1d(field(x, y)) for x, y in zip(xs, f, strict=True)], float)
        f = y0 + cumulative(g, xs, i0)
        out.append(f)
    return out


def picard_bound(k: float, length: float, first: float, n: int) -> float:
    """(14): ‖f_n − f_{n−1}‖ ≤ (k·length)^{n−1}/(n−1)! · ‖f₁ − f₀‖, length = sup(α, β)."""
    return (k * length) ** (n - 1) / math.factorial(n - 1) * first


def volterra(kernel: Callable, h: Callable, xs: np.ndarray, n: int) -> np.ndarray:
    """(19): f(x) = h(x) + ∫_{x₀}^x L(x, ξ, f(ξ)) dξ, x₀ = xs[0]; n послідовних наближень."""
    hx = np.array([h(x) for x in xs], float)
    f = hx
    for _ in range(n):
        new = hx.copy()
        for i in range(1, len(xs)):
            vals = np.array([kernel(xs[i], xs[j], f[j]) for j in range(len(xs))], float)
            new[i] += cumulative(vals, xs, 0)[i]
        f = new
    return f


# ── Система безпеки й апріорна оцінка ──────────────────────────────────────────────────────


def safe_length(bound: Callable[[float], float], radii: np.ndarray) -> tuple[float, float]:
    """Найбільше R/M(R) за радіусами radii: (довжина, радіус); bound(R) = sup ‖L‖ на кулі радіуса R."""
    values = np.array([r / bound(r) for r in radii])
    i = int(np.argmax(values))
    return float(values[i]), float(radii[i])


def gronwall(y0: float, mu: float, nu: float, t) -> np.ndarray:
    """(36): (‖y₀‖ + ν/μ)e^{μt} − ν/μ; при μ = 0 — границя ‖y₀‖ + νt."""
    t = np.asarray(t, float)
    if mu == 0:
        return y0 + nu * t
    return (y0 + nu / mu) * np.exp(mu * t) - nu / mu


# ── Приклади ───────────────────────────────────────────────────────────────────────────────


def cubic_family(x, a: float, b: float) -> np.ndarray:
    """Розв'язок y' = 3y^{2/3}: (x − a)³ при x < a, 0 на [a, b], (x − b)³ при x > b."""
    x = np.asarray(x, float)
    return np.where(x < a, (x - a) ** 3, 0.0) + np.where(x > b, (x - b) ** 3, 0.0)


def lotka_volterra(_, z: np.ndarray) -> np.ndarray:
    """x' = x(1 − y), y' = y(x − 1)."""
    return np.array([z[0] * (1 - z[1]), z[1] * (z[0] - 1)])


def lotka_volterra_integral(z) -> np.ndarray:
    """Перший інтеграл H = x − ln x + y − ln y."""
    z = np.asarray(z, float)
    return z[..., 0] - np.log(z[..., 0]) + z[..., 1] - np.log(z[..., 1])


def oja(a: np.ndarray) -> Callable:
    """x' = 𝒜x − (𝒜x, x)x — поле, дотичне до сфери |x| = 1 (потік Ойї)."""
    a = np.asarray(a, float)
    return lambda _, x: a @ x - (x @ a @ x) * x


def oja_solution(a: np.ndarray, x0: np.ndarray, t: float) -> np.ndarray:
    """e^{t𝒜}x₀ / |e^{t𝒜}x₀| для симетричної 𝒜."""
    w, u = np.linalg.eigh(np.asarray(a, float))
    y = u @ (np.exp(t * (w - w.max())) * (u.T @ np.asarray(x0, float)))
    return y / np.linalg.norm(y)
