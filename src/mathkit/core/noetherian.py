"""Нетерові кільця (Вінберг, гл. 9 §4): ідеали в K[x₁, …, x_n] обчислювально — ділення, базис Ґребнера,
лема Діксона; радикал і прості ідеали скінченних кілець ℤ_n.

Многочлен від n змінних — словник {показник: коефіцієнт}; порядок мономів — функція-ключ."""

from __future__ import annotations

import itertools
import math
from collections.abc import Callable, Iterable, Sequence
from fractions import Fraction

from mathkit.core.mvpoly import Mono, MvPoly, leading_term, mv_scale, mv_sub


def lex(m: Mono) -> Mono:
    return m


def exact(terms: dict) -> MvPoly:
    """Многочлен з раціональними коефіцієнтами."""
    return {tuple(m): Fraction(c) for m, c in terms.items() if c}


def lead(f: MvPoly, order: Callable = lex) -> Mono:
    return leading_term(f, order)[0]


def shift(f: MvPoly, m: Mono, c=1) -> MvPoly:
    """c·x^m·f."""
    return {tuple(a + b for a, b in zip(k, m, strict=True)): c * v for k, v in f.items()}


def divides(a: Mono, b: Mono) -> bool:
    return all(x <= y for x, y in zip(a, b, strict=True))


def reduce(f: MvPoly, gs: Sequence[MvPoly], order: Callable = lex) -> MvPoly:
    """Остача від ділення f на набір gs: жоден її моном не ділиться на старші мономи gs."""
    f, rest = dict(f), {}
    leads = [(lead(g, order), g) for g in gs]
    while f:
        m = lead(f, order)
        for lm, g in leads:
            if divides(lm, m):
                f = mv_sub(
                    f, shift(g, tuple(a - b for a, b in zip(m, lm, strict=True)), f[m] / g[lm])
                )
                break
        else:
            rest[m] = f.pop(m)
    return rest


def s_polynomial(f: MvPoly, g: MvPoly, order: Callable = lex) -> MvPoly:
    a, b = lead(f, order), lead(g, order)
    m = tuple(map(max, a, b))
    left = shift(f, tuple(x - y for x, y in zip(m, a, strict=True)), 1 / f[a])
    return mv_sub(left, shift(g, tuple(x - y for x, y in zip(m, b, strict=True)), 1 / g[b]))


def groebner(
    gs: Iterable[MvPoly], order: Callable = lex, chain: list | None = None
) -> list[MvPoly]:
    """Зведений базис Ґребнера (Бухбергер). chain збирає старші мономи після кожного поповнення —
    зростаючий ланцюг мономіальних ідеалів, обрив якого й гарантує зупинку."""
    basis = [dict(g) for g in gs if g]
    if chain is not None:
        chain.append([lead(g, order) for g in basis])
    pairs = list(itertools.combinations(range(len(basis)), 2))
    while pairs:
        pairs.sort(
            key=lambda p: order(tuple(map(max, lead(basis[p[0]], order), lead(basis[p[1]], order))))
        )
        i, j = pairs.pop(0)
        a, b = lead(basis[i], order), lead(basis[j], order)
        if not any(x and y for x, y in zip(a, b, strict=True)):
            continue  # взаємно прості старші мономи — перевіряти не треба
        r = reduce(s_polynomial(basis[i], basis[j], order), basis, order)
        if r:
            pairs += [(k, len(basis)) for k in range(len(basis))]
            basis.append(r)
            if chain is not None:
                chain.append([lead(g, order) for g in basis])
    leads = [lead(g, order) for g in basis]
    keep = [
        g
        for k, g in enumerate(basis)
        if not any(
            divides(q, leads[k]) and (q != leads[k] or i < k) for i, q in enumerate(leads) if i != k
        )
    ]
    out = []
    for k, g in enumerate(keep):
        r = reduce(g, keep[:k] + keep[k + 1 :], order)
        out.append(mv_scale(r, 1 / r[lead(r, order)]))
    return sorted(out, key=lambda g: order(lead(g, order)))


def ideal_member_steps(gens: Sequence[MvPoly], order: Callable = lex) -> list[list[Mono]]:
    """Зростаючий ланцюг ідеалів старших мономів під час алгоритму (мінімальні твірні)."""
    chain: list = []
    groebner(gens, order, chain)
    return [minimal_generators(c) for c in chain]


def in_ideal(f: MvPoly, gs: Iterable[MvPoly], order: Callable = lex) -> bool:
    return not reduce(f, groebner(gs, order), order)


def in_radical(f: MvPoly, gs: Iterable[MvPoly]) -> bool:
    """f^m ∈ (gs) для деякого m ⇔ 1 ∈ (gs, 1 − y f): кільце A[f^{−1}] з доведення теореми 3 нульове."""
    ext = [{(0, *m): c for m, c in g.items()} for g in gs]
    n = len(next(iter(f)))
    ext.append(mv_sub({(0,) * (n + 1): Fraction(1)}, {(1, *m): c for m, c in f.items()}))
    return groebner(ext) == [{(0,) * (n + 1): Fraction(1)}]


def minimal_generators(ms: Iterable[Mono]) -> list[Mono]:
    """Лема Діксона: мінімальні мономи скінченного набору відносно подільності."""
    s = set(ms)
    return sorted(m for m in s if not any(q != m and divides(q, m) for q in s))


def standard_monomials(leads: Sequence[Mono], bound: int) -> list[Mono]:
    """Мономи під «сходами» в кубі [0, bound)ⁿ — базис фактора K[x]/I."""
    n = len(leads[0])
    return [
        m
        for m in itertools.product(range(bound), repeat=n)
        if not any(divides(q, m) for q in leads)
    ]


def nilradical(n: int) -> list[int]:
    """rad ℤ_n перебором."""
    return [a for a in range(n) if any(pow(a, k, n) == 0 for k in range(1, n.bit_length() + 1))]


def prime_ideals(n: int) -> list[int]:
    """Прості ідеали ℤ_n — (p) для простих p | n; перевірка означенням."""
    out = []
    for d in range(2, n + 1):
        if n % d == 0 and all(
            a % d == 0 or b % d == 0 or a * b % d for a in range(d) for b in range(d)
        ):
            out.append(d)
    return out


def arm(theta: Sequence[float], lengths: Sequence[float] = (1, 1)) -> tuple[float, float]:
    """Кінець плоскої дволанкової руки; другий кут — відносно першої ланки."""
    a, b = theta[0], theta[0] + theta[1]
    return (
        lengths[0] * math.cos(a) + lengths[1] * math.cos(b),
        lengths[0] * math.sin(a) + lengths[1] * math.sin(b),
    )
