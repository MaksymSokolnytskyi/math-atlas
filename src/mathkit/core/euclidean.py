"""Евклідові кільця (Вінберг, гл. 3 §5): одне рішення для ℤ, K[x] і гауссових цілих ℤ[i].

Кільце задаємо об'єктом :class:`Ring` з операціями й нормою; алгоритм Евкліда, розширений алгоритм
(коефіцієнти Безу), НСК і розклад на прості пишуться один раз. Гауссове ціле — пара ``(a, b)``
для ``a + bi`` (цілі числа, без похибок округлення).
"""

from __future__ import annotations

import itertools
import math
from collections.abc import Callable, Sequence
from dataclasses import dataclass
from typing import Any

from mathkit.core import polynomials as P


@dataclass(frozen=True)
class Ring:
    """Евклідове кільце: нуль, одиниця, операції, ділення з остачею, норма й «нормалізація»
    (вибір представника серед асоційованих — додатне число, нормований многочлен, …)."""

    name: str
    zero: Any
    one: Any
    add: Callable
    sub: Callable
    mul: Callable
    divmod: Callable
    norm: Callable
    normalize: Callable

    def is_zero(self, a) -> bool:
        return a == self.zero

    def divides(self, b, a) -> bool:
        """b | a."""
        if self.is_zero(b):
            return self.is_zero(a)
        return self.is_zero(self.divmod(a, b)[1])


# ── ℤ ───────────────────────────────────────────────────────────────────────────


INT = Ring(
    "ℤ",
    0,
    1,
    lambda a, b: a + b,
    lambda a, b: a - b,
    lambda a, b: a * b,
    lambda a, b: divmod(a, b),
    abs,
    abs,
)


# ── K[x] ────────────────────────────────────────────────────────────────────────


def poly_ring(p: int | None = None) -> Ring:
    """K[x] з нормою deg (Вінберг: «у другому випадку — степінь многочлена»); ℚ або 𝔽ₚ."""

    def normalize(f):
        f = P.norm(f, p)
        if not f:
            return f
        lead = f[-1]
        inv = pow(lead, -1, p) if p else 1 / P.norm([lead])[0]
        return P.scale(inv, f, p)

    return Ring(
        "K[x]" if p is None else f"F{p}[x]",
        [],
        [1],
        lambda f, g: P.add(f, g, p),
        lambda f, g: P.sub(f, g, p),
        lambda f, g: P.mul(f, g, p),
        lambda f, g: P.divmod_poly(f, g, p),
        lambda f: len(P.norm(f, p)) - 1,
        normalize,
    )


# ── ℤ[i] ────────────────────────────────────────────────────────────────────────

Gauss = tuple[int, int]


def g_mul(z: Gauss, w: Gauss) -> Gauss:
    return (z[0] * w[0] - z[1] * w[1], z[0] * w[1] + z[1] * w[0])


def g_norm(z: Gauss) -> int:
    """N(a + bi) = a² + b² = |z|²; мультиплікативна."""
    return z[0] ** 2 + z[1] ** 2


def _round_div(n: int, d: int) -> int:
    """Найближче ціле до n/d (d > 0)."""
    return (2 * n + d) // (2 * d)


def g_divmod(z: Gauss, w: Gauss) -> tuple[Gauss, Gauss]:
    """Приклад 1: q — гауссове ціле, найближче до z/w; |z/w − q| ≤ 1/√2, тож N(r) ≤ N(w)/2."""
    nw = g_norm(w)
    num = g_mul(z, (w[0], -w[1]))  # z·w̄, тоді z/w = num / N(w)
    q = (_round_div(num[0], nw), _round_div(num[1], nw))
    qw = g_mul(q, w)
    return q, (z[0] - qw[0], z[1] - qw[1])


UNITS_GAUSS: tuple[Gauss, ...] = ((1, 0), (0, 1), (-1, 0), (0, -1))


def g_normalize(z: Gauss) -> Gauss:
    """Представник серед асоційованих ±z, ±iz: перший квадрант (a > 0, b ≥ 0)."""
    if z == (0, 0):
        return z
    for u in UNITS_GAUSS:
        a, b = g_mul(u, z)
        if a > 0 and b >= 0:
            return (a, b)
    raise AssertionError


GAUSS = Ring(
    "Z[i]",
    (0, 0),
    (1, 0),
    lambda z, w: (z[0] + w[0], z[1] + w[1]),
    lambda z, w: (z[0] - w[0], z[1] - w[1]),
    g_mul,
    g_divmod,
    g_norm,
    g_normalize,
)


# ── Алгоритм Евкліда (теорема 1) ─────────────────────────────────────────────────


def euclid_chain(ring: Ring, a, b) -> list[tuple]:
    """Ланцюжок a = q₁b + r₁, b = q₂r₁ + r₂, … : список (ділене, дільник, частка, остача)."""
    out = []
    while not ring.is_zero(b):
        q, r = ring.divmod(a, b)
        out.append((a, b, q, r))
        a, b = b, r
    return out


def ext_gcd(ring: Ring, a, b) -> tuple:
    """Розширений алгоритм: (d, u, v) з d = au + bv — останній ненульовий остача (теорема 1).
    Інваріант кожного кроку: r_k = a·u_k + b·v_k («рух згори вниз» у доведенні)."""
    r0, r1 = a, b
    u0, u1 = ring.one, ring.zero
    v0, v1 = ring.zero, ring.one
    while not ring.is_zero(r1):
        q, r = ring.divmod(r0, r1)
        r0, r1 = r1, r
        u0, u1 = u1, ring.sub(u0, ring.mul(q, u1))
        v0, v1 = v1, ring.sub(v0, ring.mul(q, v1))
    return r0, u0, v0


def gcd(ring: Ring, a, b):
    """НСД, нормалізований (визначений з точністю до асоційованості)."""
    return ring.normalize(ext_gcd(ring, a, b)[0])


def lcm(ring: Ring, a, b):
    """НСК (задача 3): [a, b] = ab / (a, b)."""
    if ring.is_zero(a) or ring.is_zero(b):
        return ring.zero
    q, r = ring.divmod(ring.mul(a, b), ext_gcd(ring, a, b)[0])
    assert ring.is_zero(r)
    return ring.normalize(q)


# ── Прості елементи й розклад (теорема 2) ─────────────────────────────────────────


def factor_int(n: int) -> list[int]:
    """Розклад натурального n > 1 на прості (з повтореннями, за зростанням)."""
    out, d = [], 2
    while d * d <= n:
        while n % d == 0:
            out.append(d)
            n //= d
        d += 1
    if n > 1:
        out.append(n)
    return out


def is_gauss_prime(z: Gauss) -> bool:
    """Простота в ℤ[i]: N(z) — просте число, або z ∼ p, де p — просте ≡ 3 (mod 4)."""
    n = g_norm(z)
    if n < 2:
        return False
    if len(factor_int(n)) == 1:
        return True
    a, b = g_normalize(z)
    return b == 0 and len(factor_int(a)) == 1 and a % 4 == 3


def factor_gauss(z: Gauss) -> tuple[Gauss, list[Gauss]]:
    """Розклад гауссового цілого: (оборотний множник, прості в першому квадранті).
    Прості дільники z лежать над простими p | N(z): перебираємо π з N(π) ∈ {p, p²}."""
    rest = z
    primes: list[Gauss] = []
    for p in sorted(set(factor_int(g_norm(z)))) if g_norm(z) > 1 else []:
        cands = (
            [(a, b) for a in range(1, p) for b in range(p) if a * a + b * b == p]
            if p % 4 != 3
            else [(p, 0)]
        )
        for pi in {g_normalize(c) for c in cands}:
            while GAUSS.divides(pi, rest):
                rest = g_divmod(rest, pi)[0]
                primes.append(pi)
    assert rest in UNITS_GAUSS
    return rest, sorted(primes)


# ── Незвідні многочлени над 𝔽ₚ (задача 5) ─────────────────────────────────────────


def monic_polys(n: int, p: int):
    """Усі нормовані многочлени степеня n над 𝔽ₚ."""
    for tail in itertools.product(range(p), repeat=n):
        yield [*tail, 1]


def irreducibles(n: int, p: int) -> list[list[int]]:
    """Нормовані незвідні степеня n над 𝔽ₚ: решето — викреслюємо добутки менших."""
    reducible = set()
    for k in range(1, n // 2 + 1):
        for f in irreducibles(k, p):
            for g in monic_polys(n - k, p):
                reducible.add(tuple(P.mul(f, g, p)))
    return [f for f in monic_polys(n, p) if tuple(f) not in reducible]


def mobius(n: int) -> int:
    fs = factor_int(n) if n > 1 else []
    return 0 if len(fs) != len(set(fs)) else (-1) ** len(fs)


def count_irreducible(n: int, q: int) -> int:
    """Формула Гаусса: кількість нормованих незвідних степеня n над 𝔽_q = (1/n) Σ_{d|n} μ(d) q^{n/d}."""
    total = sum(mobius(d) * q ** (n // d) for d in range(1, n + 1) if n % d == 0)
    assert total % n == 0
    return total // n


def factor_poly_fp(f: Sequence, p: int) -> list[list[int]]:
    """Розклад нормованого f над 𝔽ₚ на незвідні пробним діленням (для малих степенів)."""
    f = poly_ring(p).normalize(f)
    out: list[list[int]] = []
    k = 1
    while len(f) - 1 >= 2 * k:
        for g in irreducibles(k, p):
            while True:
                q, r = P.divmod_poly(f, g, p)
                if r:
                    break
                out.append(g)
                f = q
        k += 1
    if len(f) > 1:
        out.append(f)
    return out


# ── Контрприклади ──────────────────────────────────────────────────────────────


def monoid_divides(semigroup: set[int], d: int, a: int) -> bool:
    """Подільність мономів x^d | x^a у кільці K[x^s : s ∈ S]: a − d ∈ S."""
    return a - d in semigroup


def gcd_in_monoid(semigroup: set[int], a: int, b: int) -> int | None:
    """НСД мономів x^a, x^b у K[x^S] (None — не існує). Для S = {0, 2, 3, …}, a = 5, b = 6
    — None: контрприклад Вінберга до існування НСД."""
    common = [
        d
        for d in range(min(a, b) + 1)
        if monoid_divides(semigroup, d, a) and monoid_divides(semigroup, d, b)
    ]
    best = [d for d in common if all(monoid_divides(semigroup, c, d) for c in common)]
    return best[0] if best else None


def norm_sqrt_m5(a: int, b: int) -> int:
    """N(a + b√−5) = a² + 5b² у ℤ[√−5] — кільці без однозначного розкладу (6 = 2·3 = (1+√−5)(1−√−5))."""
    return a * a + 5 * b * b


def isqrt_exact(n: int) -> int | None:
    r = math.isqrt(n)
    return r if r * r == n else None


def squarefree_part(f: Sequence, p: int | None = None) -> list:
    """f / (f, f′): ті самі корені, але прості (у char 0). Кратність виділено точною арифметикою,
    без чисельних коренів (зауваження 1 §4)."""
    ring = poly_ring(p)
    g = gcd(ring, f, P.derivative(f, p))
    q, r = P.divmod_poly(f, g, p)
    assert not r
    return ring.normalize(q)
