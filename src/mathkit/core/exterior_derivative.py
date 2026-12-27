"""Зовнішній диференціал (Шварц, т. 2, гл. VI §4): d, градієнт — ротор — дивергенція, лапласіан в ортогональних
координатах, зовнішня первісна двома способами, магнітний монополь, контактна форма й паркування.

Форма — функція x ↦ кососиметричний масив, як у `differential_forms`."""

from __future__ import annotations

import math
from collections.abc import Callable, Sequence

import numpy as np

from mathkit.core.derivatives import jacobian
from mathkit.core.differential_forms import Form
from mathkit.core.grassmann import alternate

NODES, WEIGHTS = np.polynomial.legendre.leggauss(24)


def partials(w: Callable, x: Sequence[float], h: float = 1e-5) -> np.ndarray:
    """T[a, …] = ∂w/∂x_a."""
    x = np.asarray(x, float)
    return np.stack(
        [(np.asarray(w(x + h * e)) - np.asarray(w(x - h * e))) / (2 * h) for e in np.eye(x.size)]
    )


def ext_d(w: Callable, h: float = 1e-5) -> Form:
    """(VI, 4; 1): dω = Σ dx_a ∧ ∂ω/∂x_a."""

    def out(x):
        t = partials(w, x, h)
        return alternate(t) * t.ndim

    return out


# ── Поля ────────────────────────────────────────────────────────────────────────────────────


def div(a: Callable, x) -> float:
    """(VI, 4; 24)."""
    return float(np.trace(jacobian(a, x)))


def rot(a: Callable, x) -> np.ndarray:
    """(VI, 4; 26)."""
    j = jacobian(a, x)
    return np.array([j[2, 1] - j[1, 2], j[0, 2] - j[2, 0], j[1, 0] - j[0, 1]])


def laplacian_orthogonal(f: Callable, lame: Callable, u: Sequence[float], h: float = 1e-3) -> float:
    """Δf = 1/H Σ ∂ᵢ(H/hᵢ² ∂ᵢf), H = h₁…h_n, у координатах u з ds² = Σ hᵢ² duᵢ²."""
    u = np.asarray(u, float)

    def big(v):
        return float(np.prod(lame(v)))

    total = 0.0
    for i, e in enumerate(np.eye(u.size)):

        def flux(v, i=i, e=e):
            return big(v) / lame(v)[i] ** 2 * (f(v + h / 2 * e) - f(v - h / 2 * e)) / h

        total += (flux(u + h / 2 * e) - flux(u - h / 2 * e)) / h
    return total / big(u)


# ── Зовнішня первісна ───────────────────────────────────────────────────────────────────────


def primitive_book(w: Form) -> Form:
    """Доведення теореми 19: (44) Λ = ∫₀^{x₁} L dξ, далі те саме для M(0, x₂, …), і так за всіма змінними."""

    def out(x):
        x = np.asarray(x, float)
        total = 0.0
        for k in range(x.size):
            y = np.concatenate([np.zeros(k), x[k:]])
            for t, c in zip((NODES + 1) / 2, WEIGHTS / 2, strict=True):
                z = y.copy()
                z[k] *= t
                part = np.array(w(z), float)[k]
                for axis in range(part.ndim):
                    part = np.moveaxis(part, axis, 0)
                    part[: k + 1] = 0
                    part = np.moveaxis(part, 0, axis)
                total = total + c * x[k] * part
        return total

    return out


def primitive_cone(w: Form, center: Sequence[float] | None = None) -> Form:
    """Зіркова область: (Kω)(x)(X₂, …) = ∫₀¹ t^{p−1} ω(c + t(x − c))(x − c, X₂, …) dt."""

    def out(x):
        x = np.asarray(x, float)
        c = np.zeros_like(x) if center is None else np.asarray(center, float)
        total = 0.0
        for t, g in zip((NODES + 1) / 2, WEIGHTS / 2, strict=True):
            v = np.asarray(w(c + t * (x - c)))
            total = total + g * t ** (v.ndim - 1) * np.tensordot(x - c, v, axes=(0, 0))
        return total

    return out


def loop_integral(w: Form, path: Callable, n: int = 400) -> float:
    """∮ прообразу 1-форми, path має період 1."""
    ts = np.arange(n) / n
    return float(
        np.mean([np.asarray(w(path(t))) @ (path(t + 1e-5) - path(t - 1e-5)) / 2e-5 for t in ts])
    )


# ── Приклади ────────────────────────────────────────────────────────────────────────────────


def dirac_potential(x: Sequence[float]) -> np.ndarray:
    """A = (1 − cos θ) dφ = (x dy − y dx)/(r(r + z)); особлива на промені z ≤ 0, x = y = 0."""
    a, b, c = x
    r = math.sqrt(a * a + b * b + c * c)
    return np.array([-b, a, 0.0]) / (r * (r + c))


def skate_form(q: Sequence[float]) -> np.ndarray:
    """sin θ dx − cos θ dy: колесо не ковзає вбік; q = (x, y, θ)."""
    return np.array([math.sin(q[2]), -math.cos(q[2]), 0.0])


def parking(eps: float, n: int = 60) -> np.ndarray:
    """Чотири маневри: повернути на ε, вперед, повернути назад, назад; результат — зсув убік ≈ ε."""
    s = np.linspace(0, 1, n)
    q, out = np.zeros(3), []
    for turn, go in ((eps, 0), (0, 1), (-eps, 0), (0, -1)):
        d = np.array([go * math.cos(q[2]), go * math.sin(q[2]), turn])
        out.append(q + s[:, None] * d)
        q = q + d
    return np.concatenate(out)
