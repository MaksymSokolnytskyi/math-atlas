"""Алгебраїчні розширення (Вінберг, гл. 9 §5): оператор множення, слід і мінімальний многочлен у K[x]/(h),
скінченні поля, регістр зсуву, коди Ріда — Соломона, цілі елементи, проєкції ґраток Z[φ] і Z[ε₅].

Многочлен — список коефіцієнтів від вільного члена, як у `polynomials`."""

from __future__ import annotations

import math
from collections.abc import Sequence
from fractions import Fraction
from itertools import product

import numpy as np

from mathkit.core import polynomials as P
from mathkit.core.ideals import poly_mulmod

PHI = (1 + math.sqrt(5)) / 2
Matrix = list[list]


# ── K[x]/(h) ────────────────────────────────────────────────────────────────────────────────


def coords(u: Sequence, h: Sequence, p: int | None = None) -> list:
    """Координати класу u в базисі 1, x, …, x^{n−1} (теорема 1)."""
    r = list(P.divmod_poly(u, h, p)[1])
    return r + [0] * (P.deg(h) - len(r))


def mult_matrix(u: Sequence, h: Sequence, p: int | None = None) -> Matrix:
    """T(u)x = ux; стовпець j — координати u·x^j."""
    n = P.deg(h)
    cols = [coords(poly_mulmod(u, P.monomial(j), h, p), h, p) for j in range(n)]
    return [[cols[j][i] for j in range(n)] for i in range(n)]


def trace(u: Sequence, h: Sequence, p: int | None = None):
    t = sum(row[i] for i, row in enumerate(mult_matrix(u, h, p)))
    return t % p if p else t


def trace_form(h: Sequence, p: int | None = None) -> Matrix:
    """(22): (xⁱ, xʲ) = tr x^{i+j}."""
    n = P.deg(h)
    return [[trace(P.monomial(i + j), h, p) for j in range(n)] for i in range(n)]


def char_poly(m: Matrix) -> list:
    """det(xE − m) за Леверʼє — Фаддєєвим; точно в Fraction."""
    n = len(m)
    a = [[Fraction(x) for x in row] for row in m]
    c, b = [Fraction(1)], [[Fraction(int(i == j)) for j in range(n)] for i in range(n)]
    for k in range(1, n + 1):
        ab = [[sum(a[i][s] * b[s][j] for s in range(n)) for j in range(n)] for i in range(n)]
        t = -sum(ab[i][i] for i in range(n)) / k
        c.append(t)
        b = [[ab[i][j] + (t if i == j else 0) for j in range(n)] for i in range(n)]
    return c[::-1]


def sum_and_product(f: Sequence, g: Sequence) -> tuple[list, list]:
    """Многочлени, що анулюють α + β та αβ для коренів f(α) = 0, g(β) = 0 (старші коефіцієнти 1):
    характеристичні многочлени операторів множення на α ⊗ 1 + 1 ⊗ β і α ⊗ β."""
    a, b = (np.array(mult_matrix([0, 1], w), dtype=object) for w in (f, g))
    ea, eb = (
        np.array([[int(i == j) for j in range(len(m))] for i in range(len(m))], dtype=object)
        for m in (a, b)
    )
    s = np.kron(a, eb) + np.kron(ea, b)
    return char_poly(s.tolist()), char_poly(np.kron(a, b).tolist())


# ── Скінченні поля ──────────────────────────────────────────────────────────────────────────


class GF:
    """𝔽_q = Z_p[x]/(h); елемент — кортеж координат довжини n."""

    def __init__(self, h: Sequence[int], p: int):
        self.h, self.p, self.n = list(h), p, P.deg(h)
        self.zero = (0,) * self.n
        self.one = (1, *(0,) * (self.n - 1))
        self.x = tuple(coords([0, 1], h, p))

    def elements(self) -> list[tuple[int, ...]]:
        return [t[::-1] for t in product(range(self.p), repeat=self.n)]

    def add(self, a, b):
        return tuple((s + t) % self.p for s, t in zip(a, b, strict=True))

    def sub(self, a, b):
        return tuple((s - t) % self.p for s, t in zip(a, b, strict=True))

    def mul(self, a, b):
        return tuple(coords(P.mul(a, b, self.p), self.h, self.p))

    def power(self, a, k: int):
        out = self.one
        while k:
            if k & 1:
                out = self.mul(out, a)
            a, k = self.mul(a, a), k >> 1
        return out

    def inv(self, a):
        """a^{q−2}: порядок групи F* дорівнює q − 1."""
        return self.power(a, self.p**self.n - 2)

    def frobenius(self, a):
        return self.power(a, self.p)

    def powers(self) -> list[tuple[int, ...]]:
        """1, x, x², … до повторення."""
        out, a = [self.one], self.x
        while a != self.one:
            out.append(a)
            a = self.mul(a, self.x)
        return out

    def value(self, f: Sequence, a):
        """Значення многочлена з коефіцієнтами з поля."""
        out = self.zero
        for c in reversed(f):
            out = self.add(self.mul(out, a), c)
        return out

    def interpolate(self, xs: Sequence, ys: Sequence, at):
        """Значення в точці at многочлена степеня < len(xs) через (xs, ys)."""
        total = self.zero
        for i, (xi, yi) in enumerate(zip(xs, ys, strict=True)):
            t = yi
            for j, xj in enumerate(xs):
                if j != i:
                    t = self.mul(t, self.mul(self.sub(at, xj), self.inv(self.sub(xi, xj))))
            total = self.add(total, t)
        return total


def lfsr(taps: Sequence[int], seed: Sequence[int], count: int) -> list[int]:
    """s_{k+n} = Σ taps[i]·s_{k+i} mod 2 — регістр зсуву зі зворотним зв'язком."""
    s = list(seed)
    while len(s) < count:
        s.append(sum(t * v for t, v in zip(taps, s[-len(taps) :], strict=True)) % 2)
    return s[:count]


# ── Цілі елементи ───────────────────────────────────────────────────────────────────────────


def is_quadratic_integer(a: Fraction, b: Fraction, d: int) -> bool:
    """a + b√d цілий над Z ⇔ 2a і a² − db² цілі (b ≠ 0); для b = 0 — a ціле."""
    if b == 0:
        return a.denominator == 1
    return (2 * a).denominator == 1 and (a * a - d * b * b).denominator == 1


def lattice_symmetry_orders(dim: int, limit: int = 60) -> list[int]:
    """Порядки n, для яких поворот порядку n вміщується в GL(dim, Z) одним блоком: φ(n) ≤ dim."""
    return [n for n in range(1, limit) if sum(math.gcd(k, n) == 1 for k in range(1, n + 1)) <= dim]


# ── Квазікристали: спряжене вкладення й вікно ───────────────────────────────────────────────


def fibonacci_points(lo: float, hi: float, shift: float = 0.0) -> np.ndarray:
    """a + bφ ∈ [lo, hi], спряжене a + bφ′ ∈ [shift, shift + 1); стовпці: a, b, x, x′."""
    m = int(max(abs(lo), abs(hi))) + 3
    a, b = (g.ravel() for g in np.meshgrid(np.arange(-m, m + 1), np.arange(-m, m + 1)))
    x, y = a + b * PHI, a + b * (1 - PHI)
    keep = (x >= lo) & (x <= hi) & (y >= shift) & (y < shift + 1)
    out = np.stack([a, b, x, y], axis=1)[keep]
    return out[np.argsort(out[:, 2])]


def _in_pentagon(z: np.ndarray, scale: float) -> np.ndarray:
    """Правильний п'ятикутник із вершинами scale·ε₅ʲ (scale < 0 — перевернутий)."""
    w = z / scale
    normals = np.exp(1j * np.pi * (2 * np.arange(5) + 1) / 5)
    return np.all((w[:, None] * normals.conj()).real <= math.cos(math.pi / 5), axis=1)


def penrose_vertices(radius: float, shift: complex = 0.03 + 0.05j) -> tuple[np.ndarray, np.ndarray]:
    """Вершини мозаїки Пенроуза: Σ nⱼεʲ ∈ Z[ε₅], образ Σ nⱼε²ʲ при ε ↦ ε² — у вікні-п'ятикутнику,
    своєму для кожного рівня Σ nⱼ = 1, …, 4 (де Брейн). Повертає точки й рівні."""
    r = int(radius) + 2
    g = np.stack(np.meshgrid(*[np.arange(-r, r + 1)] * 4, indexing="ij"), axis=-1).reshape(-1, 4)
    e = np.exp(2j * np.pi * np.arange(5) / 5)
    pts, lev = [], []
    for k, scale in ((1, 1.0), (2, -PHI), (3, PHI), (4, -1.0)):
        n0 = k - g.sum(axis=1)
        z = n0 + g @ e[1:]
        near = np.abs(z) <= radius
        inner = n0[near] + g[near] @ (e**2)[1:]
        keep = _in_pentagon(inner - shift, scale)
        pts.append(z[near][keep])
        lev.append(np.full(int(keep.sum()), k))
    return np.concatenate(pts), np.concatenate(lev)


def unit_edges(z: np.ndarray, tol: float = 1e-9) -> np.ndarray:
    """Пари індексів точок на відстані 1."""
    d = np.abs(z[:, None] - z[None, :])
    i, j = np.nonzero(np.triu(np.abs(d - 1) < tol))
    return np.stack([i, j], axis=1)
