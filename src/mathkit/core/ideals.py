"""Ідеали й факторкільця (Вінберг, гл. 9 §2): ідеали скінченних кілець, K[t]/(f), ℤ[i]/(u), суми двох
квадратів, китайська теорема для многочленів, циклічні коди."""

from __future__ import annotations

import itertools
import math
from collections.abc import Sequence

import numpy as np

from mathkit.core import polynomials as P
from mathkit.core.rings import FiniteRing, prime_factors

Gauss = tuple[int, int]


# ── Скінченні кільця ───────────────────────────────────────────────────────────


def compatible_with_product(sides: int, subgroup: set, mul, elements) -> bool:
    """Пропозиція 1: чи поглинає підгрупа множення; sides: 1 — лише зліва, 2 — з обох боків."""
    left = all(mul(a, x) in subgroup for a in elements for x in subgroup)
    return left and (sides == 1 or all(mul(x, a) in subgroup for a in elements for x in subgroup))


def generated_ideal(ring: FiniteRing, gens: Sequence) -> frozenset:
    """(S) у комутативному кільці з одиницею: найменша множина з 0, замкнена щодо + a·s."""
    steps = {ring.mul(a, s) for a in ring.elements for s in gens}
    seen = {ring.zero}
    todo = list(seen)
    while todo:
        x = todo.pop()
        for s in steps:
            y = ring.add(x, s)
            if y not in seen:
                seen.add(y)
                todo.append(y)
    return frozenset(seen)


def all_ideals(ring: FiniteRing) -> set[frozenset]:
    """Усі ідеали: замикаємо головні щодо суми."""
    ideals = {generated_ideal(ring, [x]) for x in ring.elements}
    while True:
        more = {generated_ideal(ring, [*i, *j]) for i, j in itertools.combinations(ideals, 2)}
        if more <= ideals:
            return ideals
        ideals |= more


# ── K[t]/(f) над ℤ_p ───────────────────────────────────────────────────────────


def poly_mulmod(a: Sequence, b: Sequence, f: Sequence, p: int | None = None) -> list:
    return P.divmod_poly(P.mul(a, b, p), f, p)[1]


def poly_ext_gcd(a: Sequence, b: Sequence, p: int | None = None) -> tuple[list, list, list]:
    """(d, x, y): d = ax + by (теорема 3 у K[t])."""
    r0, r1, x0, x1, y0, y1 = P.norm(a, p), P.norm(b, p), [1], [], [], [1]
    while r1:
        q, r = P.divmod_poly(r0, r1, p)
        r0, r1 = r1, r
        x0, x1 = x1, P.sub(x0, P.mul(q, x1, p), p)
        y0, y1 = y1, P.sub(y0, P.mul(q, y1, p), p)
    return r0, x0, y0


def poly_inverse(a: Sequence, f: Sequence, p: int) -> list | None:
    """[a]⁻¹ у ℤ_p[t]/(f) або None (теорема 4)."""
    d, x, _ = poly_ext_gcd(a, f, p)
    if len(d) != 1:
        return None
    return P.divmod_poly(P.scale(pow(d[0], -1, p), x, p), f, p)[1]


def quotient_table(f: Sequence, p: int) -> np.ndarray:
    """Таблиця множення ℤ_p[t]/(f); елемент a₀ + a₁t + … має номер Σ aᵢpⁱ."""
    n = len(f) - 1

    def dec(k):
        return P.norm([k // p**i % p for i in range(n)], p)

    def enc(a):
        return sum(c * p**i for i, c in enumerate(a))

    q = p**n
    return np.array([[enc(poly_mulmod(dec(i), dec(j), f, p)) for j in range(q)] for i in range(q)])


def poly_crt(residues: Sequence, moduli: Sequence, p: int | None = None) -> list:
    """Теорема 5 у K[t]: g ≡ residues[i] (mod moduli[i]), модулі попарно взаємно прості."""
    g, m = list(residues[0]), list(moduli[0])
    for r, n in zip(residues[1:], moduli[1:], strict=True):
        d, x, _ = poly_ext_gcd(m, n, p)
        if len(d) != 1:
            raise ValueError("модулі не взаємно прості")
        c = pow(d[0], -1, p) if p else 1 / d[0]
        step = P.divmod_poly(P.mul(P.scale(c, x, p), P.sub(r, g, p), p), n, p)[1]
        g, m = P.add(g, P.mul(m, step, p), p), P.mul(m, n, p)
    return P.norm(g, p)


# ── Гауссові цілі ──────────────────────────────────────────────────────────────


def g_mul(a: Gauss, b: Gauss) -> Gauss:
    return a[0] * b[0] - a[1] * b[1], a[0] * b[1] + a[1] * b[0]


def g_norm(a: Gauss) -> int:
    return a[0] ** 2 + a[1] ** 2


def g_divmod(a: Gauss, b: Gauss) -> tuple[Gauss, Gauss]:
    n = g_norm(b)
    x, y = g_mul(a, (b[0], -b[1]))
    q = ((2 * x + n) // (2 * n), (2 * y + n) // (2 * n))
    c = g_mul(q, b)
    return q, (a[0] - c[0], a[1] - c[1])


def g_gcd(a: Gauss, b: Gauss) -> Gauss:
    while b != (0, 0):
        a, b = b, g_divmod(a, b)[1]
    return a


def two_squares_prime(p: int) -> Gauss:
    """Приклад 13: p = a² + b² для простого p ≡ 1 (mod 4) — НСД p і c + i, де c² ≡ −1 (mod p)."""
    c = next(pow(a, (p - 1) // 4, p) for a in range(2, p) if pow(a, (p - 1) // 2, p) == p - 1)
    a, b = g_gcd((p, 0), (c, 1))
    return max(abs(a), abs(b)), min(abs(a), abs(b))


def r2(n: int) -> int:
    """Задача 5: кількість (a, b) ∈ ℤ² з a² + b² = n за формулою 4∏(k_p + 1)."""
    out = 4
    for p in prime_factors(n):
        k = 0
        while n % p == 0:
            n, k = n // p, k + 1
        if p % 4 == 3 and k % 2:
            return 0
        if p % 4 == 1:
            out *= k + 1
    return out


def representations(n: int) -> list[Gauss]:
    s = math.isqrt(n)
    return [(a, b) for a in range(-s, s + 1) for b in range(-s, s + 1) if a * a + b * b == n]


def is_carmichael(n: int) -> bool:
    """Критерій Корсельта (задача 3): n складене, вільне від квадратів і p − 1 | n − 1 для всіх p | n."""
    ps = prime_factors(n)
    return len(ps) > 1 and math.prod(ps) == n and all((n - 1) % (p - 1) == 0 for p in ps)


# ── Циклічні коди: ідеали в 𝔽₂[t]/(tⁿ − 1) ─────────────────────────────────────


def cyclic_code(g: Sequence[int], n: int) -> np.ndarray:
    """Усі слова ідеалу (g) ⊂ 𝔽₂[t]/(tⁿ − 1), g | tⁿ − 1."""
    k = n - (len(g) - 1)
    rows = [np.roll(np.r_[g, np.zeros(k - 1, int)], i) for i in range(k)]
    return np.array([np.array(c) @ rows % 2 for c in itertools.product((0, 1), repeat=k)])


def min_distance(code: np.ndarray) -> int:
    w = code.sum(axis=1)
    return int(w[w > 0].min())


def correct_single(word: Sequence[int], g: Sequence[int]) -> list[int]:
    """Виправляє одну помилку: остача від ділення на g дорівнює остачі tⁱ."""
    n = len(word)
    s = P.divmod_poly(P.norm(word, 2), g, 2)[1]
    if not s:
        return list(word)
    i = next(i for i in range(n) if P.divmod_poly(P.monomial(i), g, 2)[1] == s)
    return [b ^ (j == i) for j, b in enumerate(word)]
