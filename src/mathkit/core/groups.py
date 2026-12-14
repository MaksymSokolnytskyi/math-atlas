"""Скінченні групи перестановок — рівно стільки, скільки треба для фактогруп (гл. I §3).

Перестановка {0,…,n−1} — кортеж p, де p[i] — образ i. Добуток — композиція: (p·q)(i) = p(q(i)),
тобто спершу q, потім p, як і g∘f у §2.
"""

from __future__ import annotations

import itertools
from collections.abc import Iterable

Perm = tuple[int, ...]


def mul(p: Perm, q: Perm) -> Perm:
    return tuple(p[q[i]] for i in range(len(p)))


def inv(p: Perm) -> Perm:
    out = [0] * len(p)
    for i, pi in enumerate(p):
        out[pi] = i
    return tuple(out)


def identity(n: int) -> Perm:
    return tuple(range(n))


def symmetric_group(n: int) -> list[Perm]:
    return list(itertools.permutations(range(n)))


def sign(p: Perm) -> int:
    return (-1) ** sum(p[i] > p[j] for i, j in itertools.combinations(range(len(p)), 2))


def is_subgroup(h: Iterable[Perm]) -> bool:
    hs = set(h)
    return bool(hs) and all(mul(a, inv(b)) in hs for a in hs for b in hs)


def is_normal(h: Iterable[Perm], g: Iterable[Perm]) -> bool:
    """Інваріантна (нормальна) підгрупа: a x a⁻¹ ∈ H для всіх a ∈ G, x ∈ H (виноска Шварца, с. 20)."""
    hs = set(h)
    return all(mul(mul(a, x), inv(a)) in hs for a in g for x in hs)


def right_coset(h: Iterable[Perm], x: Perm) -> frozenset:
    """Hx = {a x; a ∈ H} — клас x щодо «y ≡ x ⟺ y x⁻¹ ∈ H»."""
    return frozenset(mul(a, x) for a in h)


def left_coset(h: Iterable[Perm], x: Perm) -> frozenset:
    """xH = {x a; a ∈ H} — клас x щодо «y ≡ x ⟺ x⁻¹ y ∈ H»."""
    return frozenset(mul(x, a) for a in h)
