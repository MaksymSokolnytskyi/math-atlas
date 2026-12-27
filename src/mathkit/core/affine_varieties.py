"""Скінченнопороджені алгебри й афінні многовиди (Вінберг, гл. 9 §6): ступінь трансцендентності,
нормалізація Нетер, сертифікати несумісності, розмірність за точками."""

from __future__ import annotations

import itertools
import math
from collections.abc import Callable, Sequence
from fractions import Fraction

import numpy as np

from mathkit.core import gauss
from mathkit.core.mvpoly import (
    MvPoly,
    homogeneous_components,
    mv_add,
    mv_eval,
    mv_mul,
    mv_pow,
    mv_scale,
    nvars,
    total_degree,
    var,
)


def compose(f: MvPoly, subs: Sequence[MvPoly]) -> MvPoly:
    """f(g₁, …, g_n)."""
    n = nvars(subs[0])
    out: MvPoly = {}
    for m, c in f.items():
        term: MvPoly = {(0,) * n: c}
        for g, e in zip(subs, m, strict=True):
            term = mv_mul(term, mv_pow(g, e, n))
        out = mv_add(out, term)
    return out


def shear(f: MvPoly, a: Sequence) -> MvPoly:
    """Заміна з леми Нетер: x_i = y_i + a_i·y_n для i < n, x_n = y_n."""
    n = nvars(f)
    last = var(n - 1, n)
    subs = [mv_add(var(i, n), mv_scale(last, a[i])) for i in range(n - 1)]
    return compose(f, [*subs, last])


def top_value(f: MvPoly, a: Sequence):
    """f₀(a₁, …, a_{n−1}, 1) — коефіцієнт при y_nᵐ після заміни."""
    return mv_eval(homogeneous_components(f)[total_degree(f)], [*a, 1])


def nagata(f: MvPoly, base: int) -> MvPoly:
    """Заміна для скінченного поля: x_i = y_i + y_n^{base^i}, x_n = y_n (i = 1, …, n − 1)."""
    n = nvars(f)
    last = var(n - 1, n)
    subs = [mv_add(var(i, n), mv_pow(last, base ** (i + 1), n)) for i in range(n - 1)]
    return compose(f, [*subs, last])


def jacobian(f: Callable, x: Sequence[float], h: float = 1e-6) -> np.ndarray:
    """Матриця Якобі відображення f: Kⁿ → Kᵐ центральними різницями."""
    x = np.asarray(x, dtype=float)
    cols = []
    for e in np.eye(len(x)) * h:
        cols.append((np.asarray(f(x + e)) - np.asarray(f(x - e))) / (2 * h))
    return np.array(cols).T


def transcendence_degree(f: Callable, points: Sequence[Sequence[float]]) -> int:
    """Ступінь трансцендентності K[f₁, …, f_m] в характеристиці 0 — найбільший ранг матриці Якобі."""
    return max(gauss.numerical_rank(jacobian(f, x), rtol=1e-6) for x in points)


def monomials(n: int, d: int) -> list[tuple[int, ...]]:
    """Усі мономи від n змінних степеня ≤ d."""
    return [m for m in itertools.product(range(d + 1), repeat=n) if sum(m) <= d]


def hilbert_function(points: np.ndarray, d: int, rtol: float = 1e-9) -> int:
    """dim K[M]_{≤d} для многовиду M, заданого точками: ранг матриці значень мономів."""
    pts = np.asarray(points, dtype=float)
    pts = pts / np.abs(pts).max(axis=0)
    rows = np.array([np.prod(pts**m, axis=1) for m in monomials(pts.shape[1], d)])
    s = np.linalg.svd(rows, compute_uv=False)
    return int(np.sum(s > rtol * s[0]))


def certificate(fs: Sequence[MvPoly], degree: int) -> list[MvPoly] | None:
    """Многочлени g_i з Σ f_i g_i = 1, deg f_i g_i ≤ degree, або None. Це лінійна система на
    коефіцієнти g_i: теорема Гільберта про нулі обіцяє розв'язок для досить великого degree."""
    n = nvars(fs[0])
    rows = {m: k for k, m in enumerate(monomials(n, degree))}
    unknowns = [
        (i, m) for i, f in enumerate(fs) for m in monomials(n, max(degree - total_degree(f), 0))
    ]
    a = [[Fraction(0)] * len(unknowns) for _ in rows]
    for col, (i, m) in enumerate(unknowns):
        for k, c in fs[i].items():
            row = tuple(p + q for p, q in zip(k, m, strict=True))
            if row not in rows:
                return None
            a[rows[row]][col] += Fraction(c)
    b = [Fraction(int(sum(m) == 0)) for m in rows]
    sol = gauss.solve(a, b)
    if sol.particular is None:
        return None
    out: list[MvPoly] = [{} for _ in fs]
    for (i, m), c in zip(unknowns, sol.particular, strict=True):
        if c:
            out[i][m] = c
    return out


def combination(fs: Sequence[MvPoly], gs: Sequence[MvPoly]) -> MvPoly:
    """Σ f_i g_i."""
    out: MvPoly = {}
    for f, g in zip(fs, gs, strict=True):
        out = mv_add(out, mv_mul(f, g))
    return out


def line_circle(c: float) -> np.ndarray:
    """Абсциси двох (комплексних) точок перетину кола x² + y² = 1 з прямою x + y = c."""
    root = np.sqrt(complex(2 - c * c))
    return np.array([(c + root) / 2, (c - root) / 2])


def kepler_integrals(state: Sequence[float]) -> np.ndarray:
    """(E, L, A) для руху в полі −1/r: енергія, момент імпульсу, вектор Лапласа — Рунге — Ленца."""
    q, p = np.asarray(state[:3], dtype=float), np.asarray(state[3:], dtype=float)
    r = np.linalg.norm(q)
    ang = np.cross(q, p)
    return np.concatenate([[p @ p / 2 - 1 / r], ang, np.cross(p, ang) - q / r])


def orbit(
    state: Sequence[float], times: np.ndarray, delta: float = 0.0, substeps: int = 20
) -> np.ndarray:
    """Плоский рух у полі −1/r − δ/r³ (метод Рунге — Кутти). Стан (x, y, p_x, p_y)."""

    def rhs(s: np.ndarray) -> np.ndarray:
        r = math.hypot(s[0], s[1])
        return np.concatenate([s[2:], -s[:2] * (1 / r**3 + 3 * delta / r**5)])

    s = np.asarray(state, dtype=float)
    out = [s]
    for t0, t1 in itertools.pairwise(times):
        h = (t1 - t0) / substeps
        for _ in range(substeps):
            k1 = rhs(s)
            k2 = rhs(s + h / 2 * k1)
            k3 = rhs(s + h / 2 * k2)
            k4 = rhs(s + h * k3)
            s = s + h / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
        out.append(s)
    return np.array(out)


def lrl_vector(states: np.ndarray) -> np.ndarray:
    """Вектор Лапласа — Рунге — Ленца плоского руху (напрямок на перицентр)."""
    x, y, px, py = states.T
    ang = x * py - y * px
    r = np.hypot(x, y)
    return np.stack([py * ang - x / r, -px * ang - y / r], axis=1)


def hidden_class(params: Sequence[float], features: int) -> np.ndarray:
    """Наївний Баєс: прихований клас із ймовірністю w, ознаки 0/1 незалежні всередині класу.
    params = (w, p₁…p_n, q₁…q_n); результат — 2ⁿ ймовірностей спостережень."""
    w, p, q = params[0], params[1 : 1 + features], params[1 + features :]
    out = []
    for bits in itertools.product((0, 1), repeat=features):
        a = math.prod(s if b else 1 - s for b, s in zip(bits, p, strict=True))
        b_ = math.prod(s if b else 1 - s for b, s in zip(bits, q, strict=True))
        out.append(w * a + (1 - w) * b_)
    return np.array(out)


def tetrahedron(p: np.ndarray) -> np.ndarray:
    """Барицентричні координати (p₀₀, p₀₁, p₁₀, p₁₁) → точка правильного тетраедра."""
    corners = np.array([[1, 1, 1], [-1, 1, -1], [1, -1, -1], [-1, -1, 1]], dtype=float)
    return np.asarray(p) @ corners


def recover_hidden_class(table: Sequence[float]) -> np.ndarray:
    """Параметри (w, p, q) за точними ймовірностями трьох ознак: прихований клас із w ≤ 1/2."""
    bits = np.array(list(itertools.product((0, 1), repeat=3)), dtype=float)
    pr = np.asarray(table, dtype=float)
    mean = pr @ bits
    y = bits - mean
    c12, c13, c23 = (pr @ (y[:, i] * y[:, j]) for i, j in ((0, 1), (0, 2), (1, 2)))
    third = pr @ np.prod(y, axis=1)
    v = 1 / (4 + third**2 / (c12 * c13 * c23))  # v = w(1 − w)
    w = (1 - math.sqrt(max(1 - 4 * v, 0.0))) / 2
    d = np.sqrt(np.array([c12 * c13 / c23, c12 * c23 / c13, c13 * c23 / c12]) / v)
    d *= [1, np.sign(c12), np.sign(c13)]
    if np.prod(d) * third < 0:
        d = -d
    return np.concatenate([[w], mean + (1 - w) * d, mean - w * d])
