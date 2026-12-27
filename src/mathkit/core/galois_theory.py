"""Основна теорема теорії Галуа (Вінберг, гл. 10 §7): решітки підгруп, періоди Гаусса, квадратична
сума Гаусса й дифузор, норма в полях із 2ⁿ елементів, геометрична медіана."""

from __future__ import annotations

import itertools
import math

import numpy as np

from mathkit.core.groups import generate, identity, mul

# ── Решітка підгруп ─────────────────────────────────────────────────────────────────────────


def subgroups(group) -> list[frozenset]:
    """Усі підгрупи малої групи підстановок: замикаємо циклічні підгрупи відносно породження."""
    group = list(group)
    e = identity(len(group[0]))
    found = {frozenset(generate([g], mul, e)) for g in group}
    queue = list(found)
    while queue:
        h = queue.pop()
        for g in group:
            if g not in h:
                k = frozenset(generate([*h, g], mul, e))
                if k not in found:
                    found.add(k)
                    queue.append(k)
    return sorted(found, key=lambda s: (len(s), sorted(s)))


def is_normal(sub, group) -> bool:
    inverse = {g: h for g in group for h in group if mul(g, h) == identity(len(g))}
    return all(mul(mul(g, h), inverse[g]) in sub for g in group for h in sub)


# ── Періоди Гаусса ──────────────────────────────────────────────────────────────────────────


def primitive_root(p: int) -> int:
    for r in range(2, p):
        if len({pow(r, k, p) for k in range(p - 1)}) == p - 1:
            return r
    return 1


def periods(p: int, count: int) -> tuple[list[list[int]], np.ndarray]:
    """Орбіти підгрупи індексу count у Z_p^* на показниках і суми відповідних коренів з 1."""
    r = primitive_root(p)
    orbits = [[pow(r, j + count * k, p) for k in range((p - 1) // count)] for j in range(count)]
    sums = np.array([sum(np.exp(2j * np.pi * k / p) for k in o) for o in orbits])
    return orbits, sums


def seventeen() -> float:
    """cos(2π/17) чотирма вкладеними квадратними коренями: щоразу половина суми й різниці."""

    def split(total: float, product: float) -> tuple[float, float]:
        d = math.sqrt(total * total / 4 - product)
        return total / 2 + d, total / 2 - d

    a, b = split(-1, -4)
    c, _ = split(a, -1)
    d, _ = split(b, -1)
    e, _ = split(c, d)
    return e / 2


def legendre(k: int, p: int) -> int:
    if k % p == 0:
        return 0
    return 1 if pow(k, (p - 1) // 2, p) == 1 else -1


def gauss_sum(p: int) -> complex:
    return complex(sum(legendre(k, p) * np.exp(2j * np.pi * k / p) for k in range(p)))


# ── Дифузор Шредера ─────────────────────────────────────────────────────────────────────────


def wells(p: int) -> list[int]:
    """Глибини колодязів у частках: n² mod p."""
    return [n * n % p for n in range(p)]


def scattering(phases: np.ndarray, u, periods_count: int = 3, width: float = 1.0) -> np.ndarray:
    """Відбите поле в напрямі u = (d/λ)·sin θ для ґратки з указаними фазами смуг."""
    a = np.tile(np.exp(1j * np.asarray(phases)), periods_count)
    n = np.arange(len(a))
    u = np.asarray(u, float)
    return abs(np.exp(-2j * np.pi * np.outer(u, n)) @ a) / len(a) * abs(np.sinc(width * u))


# ── Норма: поле 256 над полем 16 ────────────────────────────────────────────────────────────


def gf256_mul(a: int, b: int) -> int:
    """Множення в полі AES: x⁸ + x⁴ + x³ + x + 1."""
    out = 0
    while b:
        if b & 1:
            out ^= a
        a <<= 1
        if a & 0x100:
            a ^= 0x11B
        b >>= 1
    return out


def gf256_pow(a: int, n: int) -> int:
    out = 1
    while n:
        if n & 1:
            out = gf256_mul(out, a)
        a = gf256_mul(a, a)
        n >>= 1
    return out


def norm16(a: int) -> int:
    """N(a) = a · a¹⁶: добуток спряжених над підполем із 16 елементів."""
    return gf256_mul(a, gf256_pow(a, 16))


# ── Геометрична медіана ─────────────────────────────────────────────────────────────────────


def weiszfeld(points: np.ndarray, start, steps: int) -> np.ndarray:
    """Кроки методу Вайсфельда: зважене середнє з вагами 1/відстань."""
    path = [np.asarray(start, float)]
    for _ in range(steps):
        w = 1 / np.maximum(np.linalg.norm(points - path[-1], axis=1), 1e-300)
        path.append((points * w[:, None]).sum(0) / w.sum())
    return np.array(path)


def median_polynomial(a: tuple[int, int], b: tuple[int, int]) -> list[int]:
    """Рівняння на абсцису медіани точок (a₁, ±b₁), (a₂, ±b₂) і ще однієї на осі абсцис.

    Після усунення коренів: (D₁D₂ − 4X₁²D₂ − 4X₂²D₁)² = 64 X₁²X₂² D₁D₂, X = x − a, D = X² + b².
    """
    x = [np.array([1, -t], dtype=object) for t in a]
    sq = [np.convolve(t, t) for t in x]
    d = [np.polyadd(s, np.array([t * t], dtype=object)) for s, t in zip(sq, b, strict=True)]
    dd = np.convolve(d[0], d[1])
    left = np.polysub(np.polysub(dd, 4 * np.convolve(sq[0], d[1])), 4 * np.convolve(sq[1], d[0]))
    right = 64 * np.convolve(np.convolve(sq[0], sq[1]), dd)
    f = [int(c) for c in np.polysub(np.convolve(left, left), right)][::-1]
    g = math.gcd(*f)
    return [c // g * (1 if f[-1] > 0 else -1) for c in f]


def pentagon(a: tuple[int, int], b: tuple[int, int], c: float) -> np.ndarray:
    pairs = itertools.chain.from_iterable(((s, t), (s, -t)) for s, t in zip(a, b, strict=True))
    return np.array([*pairs, (c, 0)], float)


# ── Згин паперу: кубічне рівняння ───────────────────────────────────────────────────────────


def fold(t: float, k: float, m: float, n: float) -> tuple[np.ndarray, np.ndarray]:
    """Згин y = tx − t² кладе (0, 1) на пряму y = −1. Повертає образи (0, 1) і (k + n, m).

    Другий образ лежить на прямій x = k − n рівно тоді, коли t³ − kt² + mt + n = 0.
    """

    def reflect(q):  # пряма tx − y − t² = 0
        x, y = q
        s = 2 * (t * x - y - t * t) / (t * t + 1)
        return np.array([x - s * t, y + s])

    return reflect((0, 1)), reflect((k + n, m))
