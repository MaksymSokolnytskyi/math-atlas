"""Розклад на прості множники (Вінберг, гл. 9 §7): кільця ℤ[√d], їхні ідеали як ґратки, класи ідеалів
і квадратичні форми, антисиметричні многочлени."""

from __future__ import annotations

import itertools
import math
from collections.abc import Iterable, Sequence
from dataclasses import dataclass

import numpy as np

from mathkit.core.mvpoly import MvPoly, elementary, mv_mul, mv_pow, mv_scale, mv_sub, permute, var

Quad = tuple[int, int]  # a + b√d


def q_mul(x: Quad, y: Quad, d: int) -> Quad:
    return x[0] * y[0] + d * x[1] * y[1], x[0] * y[1] + x[1] * y[0]


def q_norm(x: Quad, d: int) -> int:
    """N(a + b√d) = a² − d b²."""
    return x[0] * x[0] - d * x[1] * x[1]


def q_divides(x: Quad, y: Quad, d: int) -> Quad | None:
    """y/x, якщо частка лежить у ℤ[√d]."""
    n = q_norm(x, d)
    a, b = q_mul(y, (x[0], -x[1]), d)
    return (a // n, b // n) if a % n == 0 and b % n == 0 else None


def elements_of_norm(n: int, d: int) -> list[Quad]:
    """Усі a + b√d з нормою n; d < 0."""
    out = []
    for b in range(math.isqrt(n // -d) + 1):
        a = math.isqrt(n + d * b * b)
        if a * a == n + d * b * b:
            out += {(s * a, t * b) for s in (1, -1) for t in (1, -1)}
    return sorted(set(out))


def is_irreducible(x: Quad, d: int) -> bool:
    """Незвідність у ℤ[√d], d < −1: немає дільника з нормою строго між 1 і N(x)."""
    n = q_norm(x, d)
    return n > 1 and not any(
        q_divides(y, x, d)
        for m in range(2, n)
        if n % m == 0
        for y in elements_of_norm(m, d)
        if 1 < m < n
    )


def factorizations(x: Quad, d: int) -> set[tuple[Quad, ...]]:
    """Усі розклади x на незвідні в ℤ[√d], d < −1, з точністю до порядку та знаків."""

    def normal(y: Quad) -> Quad:
        return max(y, (-y[0], -y[1]))

    if is_irreducible(x, d):
        return {(normal(x),)}
    out = set()
    n = q_norm(x, d)
    for m in range(2, n):
        if n % m:
            continue
        for y in elements_of_norm(m, d):
            q = q_divides(y, x, d)
            if q and normal(y) == y and is_irreducible(y, d):
                out |= {tuple(sorted((*rest, y))) for rest in factorizations(q, d)}
    return out


@dataclass(frozen=True)
class Ideal:
    """Ідеал ℤ[√d] як ґратка ℤ·a + ℤ·(b + c√d), 0 ≤ b < a — ермітова нормальна форма."""

    a: int
    b: int
    c: int
    d: int

    @property
    def norm(self) -> int:
        """Індекс у ℤ[√d], тобто кількість елементів факторкільця."""
        return self.a * self.c

    @property
    def basis(self) -> tuple[Quad, Quad]:
        return (self.a, 0), (self.b, self.c)

    def __contains__(self, x: Quad) -> bool:
        return x[1] % self.c == 0 and (x[0] - x[1] // self.c * self.b) % self.a == 0

    def __mul__(self, other: Ideal) -> Ideal:
        return ideal((q_mul(x, y, self.d) for x in self.basis for y in other.basis), self.d)


def ideal(gens: Iterable[Quad], d: int) -> Ideal:
    """Ідеал, породжений набором: ґратка всіх g та g√d, зведена цілими перетвореннями рядків."""
    rows = [r for g in gens for r in (g, q_mul(g, (0, 1), d))]
    a, (b, c) = 0, (0, 0)
    for x, y in rows:
        while y:
            t = c // y
            (b, c), (x, y) = (x, y), (b - t * x, c - t * y)
        a = math.gcd(a, x)
    if c < 0:
        b, c = -b, -c
    return Ideal(a, b % a, c, d)


def principal_generator(i: Ideal) -> Quad | None:
    """Твірна ідеалу або None, якщо він не головний: шукаємо елемент ідеалу з нормою N(i)."""
    return next((x for x in elements_of_norm(i.norm, i.d) if x in i), None)


def reduced_form(i: Ideal) -> tuple[int, int, int]:
    """Зведена форма (A, B, C): N(x·a + y·β)/N(i) = Ax² + Bxy + Cy². Визначає клас ідеалу з точністю
    до спряження — це форма комірки ґратки."""
    (a, _), (b, c) = i.basis
    n = i.norm
    f = (a * a // n, 2 * a * b // n, (b * b - i.d * c * c) // n)
    while True:
        p, q, r = f
        k = (p - q) // (2 * p)
        p, q, r = p, q + 2 * p * k, p * k * k + q * k + r
        if p > r or (p == r and q < 0):
            f = (r, -q, p)
        else:
            return p, q, r


def reduced_forms(disc: int) -> list[tuple[int, int, int]]:
    """Зведені примітивні додатні форми дискримінанта B² − 4AC = disc < 0: їх h(disc)."""
    out = []
    for a in range(1, math.isqrt(-disc // 3) + 1):
        for b in range(-a + 1, a + 1):
            if (b * b - disc) % (4 * a) == 0:
                c = (b * b - disc) // (4 * a)
                if c >= a and not (b < 0 and a == c) and math.gcd(a, b, c) == 1:
                    out.append((a, b, c))
    return out


def represents(form: tuple[int, int, int], n: int) -> bool:
    """Чи має рівняння Ax² + Bxy + Cy² = n цілі розв'язки."""
    a, b, c = form
    bound = math.isqrt(4 * max(a, c) * n // (4 * a * c - b * b)) + 1
    return any(
        a * x * x + b * x * y + c * y * y == n
        for x, y in itertools.product(range(-bound, bound + 1), range(bound + 1))
    )


def primes(limit: int) -> list[int]:
    sieve = np.ones(limit + 1, dtype=bool)
    sieve[:2] = False
    for p in range(2, math.isqrt(limit) + 1):
        if sieve[p]:
            sieve[p * p :: p] = False
    return np.flatnonzero(sieve).tolist()


def ulam_spiral(size: int, start: int) -> np.ndarray:
    """Квадратна спіраль чисел start, start + 1, …; size непарне."""
    out = np.zeros((size, size), dtype=int)
    x = y = size // 2
    dx, dy, n, leg = 1, 0, start, 1
    out[y, x] = n
    while True:
        for _ in range(2):
            for _ in range(leg):
                x, y = x + dx, y + dy
                n += 1
                if not (0 <= x < size and 0 <= y < size):
                    return out
                out[y, x] = n
            dx, dy = -dy, dx
        leg += 1


def antisymmetrize(f: MvPoly, n: int) -> MvPoly:
    """Σ sgn(σ)·f(x_σ(1), …, x_σ(n))."""
    out: MvPoly = {}
    for s in itertools.permutations(range(n)):
        sign = (-1) ** sum(s[i] > s[j] for i in range(n) for j in range(i + 1, n))
        out = mv_sub(out, mv_scale(permute(f, s), -sign))
    return out


def divide_linear(f: MvPoly, i: int, j: int) -> tuple[MvPoly, MvPoly]:
    """f = (x_i − x_j)·q + r, де r не містить x_i. Лема 2: r = 0 ⇔ f зникає при x_i = x_j."""
    q: MvPoly = {}
    r = dict(f)
    while any(m[i] for m in r):
        m = max((m for m in r if m[i]), key=lambda u: u[i])
        c = r.pop(m)
        low = tuple(e - (k == i) for k, e in enumerate(m))
        q[low] = q.get(low, 0) + c
        up = tuple(e + (k == j) for k, e in enumerate(low))
        r[up] = r.get(up, 0) + c
        r = {k: v for k, v in r.items() if v}
    return {k: v for k, v in q.items() if v}, r


def norm_form() -> MvPoly:
    """x³ + y³ + z³ − 3xyz = σ₁(σ₁² − 3σ₂)."""
    s1, s2 = elementary(3, 1), elementary(3, 2)
    return mv_mul(s1, mv_sub(mv_pow(s1, 2, 3), mv_scale(s2, 3)))


def circulant(x: float, y: float, z: float) -> np.ndarray:
    return np.array([[x, y, z], [z, x, y], [y, z, x]])


def trapped_fermions(x: np.ndarray) -> np.ndarray:
    """Ненормований основний стан N ферміонів у гармонічній ямі: ∏_{i>j}(x_i − x_j)·e^{−|x|²/2};
    x — масив форми (N, …)."""
    out = np.exp(-np.sum(np.asarray(x) ** 2, axis=0) / 2)
    for i, j in itertools.combinations(range(len(x)), 2):
        out = out * (x[j] - x[i])
    return out


def linear_forms(n: int) -> list[MvPoly]:
    return [mv_sub(var(j, n), var(i, n)) for i, j in itertools.combinations(range(n), 2)]


def orders_on_cone(m: Sequence[int]) -> tuple[int, int]:
    """Конус xy = z²: параметризація u = s², v = t², w = st. Порядки нуля одночлена uᵃvᵇwᶜ на осях
    y (s = 0) та x (t = 0)."""
    a, b, c = m
    return 2 * a + c, 2 * b + c
