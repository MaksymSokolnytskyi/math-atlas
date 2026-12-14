"""Бінарні відношення на скінченній множині: еквівалентність, класи, розбиття, фактормножина.

Відношення на E — це частина R ⊂ E × E (Шварц, гл. I §3). Тут воно зберігається саме так:
множиною пар. Усе інше — властивості, класи, канонічна сюр'єкція E → E/R — виводиться з цієї
множини, як у книзі.
"""

from __future__ import annotations

import itertools
from collections.abc import Callable, Hashable, Iterable, Iterator
from dataclasses import dataclass
from functools import cache

from mathkit.core.finite_maps import Map

Elem = Hashable
Pair = tuple[Elem, Elem]


@dataclass(frozen=True)
class Relation:
    universe: frozenset
    pairs: frozenset  # частина universe × universe

    def __post_init__(self) -> None:
        if not all(x in self.universe and y in self.universe for x, y in self.pairs):
            raise ValueError("пари мають лежати в E × E")

    @classmethod
    def of(cls, rule: Callable[[Elem, Elem], bool], universe: Iterable[Elem]) -> Relation:
        e = frozenset(universe)
        return cls(e, frozenset((x, y) for x in e for y in e if rule(x, y)))

    def __call__(self, x: Elem, y: Elem) -> bool:
        return (x, y) in self.pairs

    # ── три аксіоми еквівалентності, (I, 3; 1) ──
    def reflexive(self) -> bool:
        return all((x, x) in self.pairs for x in self.universe)

    def symmetric(self) -> bool:
        return all((y, x) in self.pairs for x, y in self.pairs)

    def transitive(self) -> bool:
        succ = self._succ()
        return all(z in succ[x] for x, y in self.pairs for z in succ[y])

    def is_equivalence(self) -> bool:
        return self.reflexive() and self.symmetric() and self.transitive()

    def failures(self) -> dict[str, Pair | tuple[Elem, Elem, Elem] | Elem | None]:
        """Свідки порушень: x без (x,x); (x,y) без (y,x); (x,y),(y,z) без (x,z)."""
        succ = self._succ()
        refl = next((x for x in sorted(self.universe, key=repr) if (x, x) not in self.pairs), None)
        sym = next((p for p in sorted(self.pairs, key=repr) if p[::-1] not in self.pairs), None)
        trans = next(
            (
                (x, y, z)
                for x, y in sorted(self.pairs, key=repr)
                for z in sorted(succ[y], key=repr)
                if z not in succ[x]
            ),
            None,
        )
        return {"reflexive": refl, "symmetric": sym, "transitive": trans}

    def _succ(self) -> dict[Elem, set[Elem]]:
        succ: dict[Elem, set[Elem]] = {x: set() for x in self.universe}
        for x, y in self.pairs:
            succ[x].add(y)
        return succ

    # ── класи й фактормножина ──
    def cls(self, x: Elem) -> frozenset:
        """Клас еквівалентності ẋ = {y; x ≡ y}."""
        return frozenset(y for y in self.universe if (x, y) in self.pairs)

    def quotient(self) -> frozenset:
        """E/R — множина класів. Має сенс лише для еквівалентності."""
        if not self.is_equivalence():
            raise ValueError("фактормножина визначена лише для відношення еквівалентності")
        return frozenset(self.cls(x) for x in self.universe)

    def projection(self) -> Map:
        """Канонічна сюр'єкція π: E → E/R, x ↦ ẋ."""
        return Map.of(self.cls, self.universe, self.quotient())


# ── розбиття ↔ еквівалентності ────────────────────────────────────────────────


def is_partition(blocks: Iterable[frozenset], universe: Iterable[Elem]) -> bool:
    """Непорожні, попарно неперетинні частини, що в об'єднанні дають E."""
    bs = list(blocks)
    e = frozenset(universe)
    return (
        all(bs)
        and all(not (a & b) for a, b in itertools.combinations(bs, 2))
        and frozenset().union(*bs) == e
    )


def from_partition(blocks: Iterable[frozenset], universe: Iterable[Elem]) -> Relation:
    """x ≡ y ⟺ x і y в одному блоці (Шварц, с. 18–19)."""
    bs = [frozenset(b) for b in blocks]
    return Relation(frozenset(universe), frozenset((x, y) for b in bs for x in b for y in b))


def kernel(f: Map) -> Relation:
    """Відношення f(x) = f(y) — «ядро» відображення; класи — шари f⁻¹({z})."""
    return Relation.of(lambda x, y: f(x) == f(y), f.domain)


def partitions(universe: Iterable[Elem]) -> Iterator[list[frozenset]]:
    """Усі розбиття скінченної множини (їх B_n — числа Белла)."""
    items = sorted(universe, key=repr)
    if not items:
        yield []
        return
    first, rest = items[0], items[1:]
    for p in partitions(rest):
        for i in range(len(p)):
            yield [*p[:i], p[i] | {first}, *p[i + 1 :]]
        yield [frozenset({first}), *p]


@cache
def bell(n: int) -> int:
    """B_n через трикутник Белла: B_{n+1} = Σ C(n,k) B_k."""
    if n == 0:
        return 1
    from math import comb

    return sum(comb(n - 1, k) * bell(k) for k in range(n))


# ── замикання: найменша еквівалентність, що містить R ──────────────────────────


class UnionFind:
    """Система неперетинних множин (*disjoint-set union*): класи найменшої еквівалентності,
    породженої доданими парами. find — представник класу, union — злиття двох класів."""

    def __init__(self, items: Iterable[Elem]) -> None:
        self.parent: dict[Elem, Elem] = {x: x for x in items}
        self.size: dict[Elem, int] = dict.fromkeys(self.parent, 1)

    def find(self, x: Elem) -> Elem:
        root = x
        while self.parent[root] != root:
            root = self.parent[root]
        while self.parent[x] != root:  # стискання шляху
            self.parent[x], x = root, self.parent[x]
        return root

    def union(self, x: Elem, y: Elem) -> bool:
        rx, ry = self.find(x), self.find(y)
        if rx == ry:
            return False
        if self.size[rx] < self.size[ry]:
            rx, ry = ry, rx
        self.parent[ry] = rx
        self.size[rx] += self.size[ry]
        return True

    def blocks(self) -> list[frozenset]:
        out: dict[Elem, set[Elem]] = {}
        for x in self.parent:
            out.setdefault(self.find(x), set()).add(x)
        return [frozenset(b) for b in out.values()]


def equivalence_closure(r: Relation) -> Relation:
    """Найменша еквівалентність, що містить R (рефлексивно-симетрично-транзитивне замикання)."""
    uf = UnionFind(r.universe)
    for x, y in r.pairs:
        uf.union(x, y)
    return from_partition(uf.blocks(), r.universe)


# ── перехід до фактормножини ──────────────────────────────────────────────────


def respects(g: Map, r: Relation) -> bool:
    """g стала на класах: x ≡ y ⟹ g(x) = g(y). Рівно тоді g «спускається» на E/R."""
    return all(g(x) == g(y) for x, y in r.pairs)


def descend(g: Map, r: Relation) -> Map:
    """Єдине ḡ: E/R → F з ḡ ∘ π = g. Помилка, якщо g не стала на класах (*not well-defined*)."""
    if not respects(g, r):
        raise ValueError("g не стала на класах — ḡ(ẋ) = g(x) визначено некоректно")
    return Map.of(lambda c: g(next(iter(c))), r.quotient(), g.codomain)


def factor(f: Map) -> tuple[Map, Map, Map]:
    """Канонічний розклад f = i ∘ b ∘ π: сюр'єкція E → E/R_f, бієкція E/R_f → f(E), ін'єкція f(E) → F."""
    r = kernel(f)
    pi = r.projection()
    b = descend(Map.of(f, f.domain, f.range), r)
    i = Map.of(lambda y: y, f.range, f.codomain)
    return pi, b, i


def compatible(op: Callable[[Elem, Elem], Elem], r: Relation) -> bool:
    """Чи узгоджена бінарна операція з R: x ≡ x', y ≡ y' ⟹ op(x,y) ≡ op(x',y').
    Саме це перевіряє Шварц для добутку класів αβ у фактогрупі (с. 20)."""
    return all(r(op(x, y), op(x2, y2)) for x, x2 in r.pairs for y, y2 in r.pairs)
