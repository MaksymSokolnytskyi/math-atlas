"""Скінченні множини й відображення між ними — щоб перевіряти тотожності гл. I на прикладах.

Відображення — трійка (E, F, графік), як у Бурбакі: область визначення, область значень і множина
пар (x, f(x)). Область значень — частина даних: ту саму формулу x ↦ x² можна розглядати як
відображення ℤ → ℤ (не сюр'єктивне) і як ℤ → {квадрати} (сюр'єктивне). Шварц цього не підкреслює.
"""

from __future__ import annotations

import itertools
from collections.abc import Callable, Hashable, Iterable, Iterator
from dataclasses import dataclass
from functools import cached_property
from typing import Any

Elem = Hashable
Subset = frozenset


# ── §1: множини ────────────────────────────────────────────────────────────────


def powerset(e: Iterable[Elem]) -> list[frozenset]:
    """𝔓(E) — множина всіх частин E (у порядку зростання розміру)."""
    items = list(e)
    return [frozenset(c) for r in range(len(items) + 1) for c in itertools.combinations(items, r)]


def complement(a: Iterable[Elem], e: Iterable[Elem]) -> frozenset:
    """∁_E A. Доповнення завжди відносно об'ємлючої множини E."""
    return frozenset(e) - frozenset(a)


def union(family: Iterable[frozenset]) -> frozenset:
    """⋃ A_i. Об'єднання порожньої сім'ї — ∅."""
    return frozenset().union(*family)


def intersection(family: Iterable[frozenset], e: Iterable[Elem]) -> frozenset:
    """⋂ A_i як частина E. Перетин порожньої сім'ї — уся E (кожен x ∈ E «належить усім A_i»)."""
    return frozenset(e).intersection(*family)


def indicator(a: Iterable[Elem], e: Iterable[Elem]) -> dict[Elem, int]:
    """1_A: E → {0, 1}. Бієкція 𝔓(E) ≅ {0,1}^E — звідси |𝔓(E)| = 2^|E|."""
    sa = frozenset(a)
    return {x: int(x in sa) for x in e}


# ── §2: відображення ──────────────────────────────────────────────────────────


@dataclass(frozen=True)
class Map:
    domain: frozenset
    codomain: frozenset
    graph: tuple[tuple[Any, Any], ...]  # відсортовані пари (x, f(x)) — щоб Map був хешованим

    def __post_init__(self) -> None:
        xs = [x for x, _ in self.graph]
        if frozenset(xs) != self.domain or len(xs) != len(self.domain):
            raise ValueError(
                "графік має містити рівно одну пару для кожного x з області визначення"
            )
        if not {y for _, y in self.graph} <= self.codomain:
            raise ValueError("значення виходять за область значень")

    @classmethod
    def of(cls, rule: Callable[[Any], Any] | dict, domain: Iterable, codomain: Iterable) -> Map:
        d = frozenset(domain)
        f = rule.__getitem__ if isinstance(rule, dict) else rule
        return cls(d, frozenset(codomain), tuple(sorted(((x, f(x)) for x in d), key=repr)))

    @cached_property
    def _table(self) -> dict:
        return dict(self.graph)

    def __call__(self, x: Any) -> Any:
        return self._table[x]

    # образ і прообраз частин
    def image(self, a: Iterable) -> frozenset:
        a = frozenset(a)
        return frozenset(y for x, y in self.graph if x in a)

    def preimage(self, b: Iterable) -> frozenset:
        b = frozenset(b)
        return frozenset(x for x, y in self.graph if y in b)

    @property
    def range(self) -> frozenset:
        """f(E) — множина значень (не плутати з областю значень F)."""
        return self.image(self.domain)

    # ін'єкції, сюр'єкції, бієкції
    @property
    def injective(self) -> bool:
        return len(self.range) == len(self.domain)

    @property
    def surjective(self) -> bool:
        return self.range == self.codomain

    @property
    def bijective(self) -> bool:
        return self.injective and self.surjective

    def inverse(self) -> Map:
        if not self.bijective:
            raise ValueError("обернене відображення f⁻¹: F → E існує лише для бієкції")
        return Map.of({y: x for x, y in self.graph}, self.codomain, self.domain)

    def restrict(self, a: Iterable) -> Map:
        """f|A — звуження на частину A ⊂ E."""
        return Map.of(self, frozenset(a), self.codomain)


def identity(e: Iterable) -> Map:
    e = frozenset(e)
    return Map.of(lambda x: x, e, e)


def compose(g: Map, f: Map) -> Map:
    """g ∘ f: спершу f, потім g (читаємо справа наліво). Потрібно f: E → F, g: F → G."""
    if f.codomain != g.domain:
        raise ValueError("g ∘ f визначено, коли область значень f = область визначення g")
    return Map.of(lambda x: g(f(x)), f.domain, g.codomain)


def all_maps(e: Iterable, f: Iterable) -> Iterator[Map]:
    """F^E — усі відображення E → F. Їх |F|^|E| штук: звідси й позначення."""
    es, fs = sorted(frozenset(e), key=repr), sorted(frozenset(f), key=repr)
    for values in itertools.product(fs, repeat=len(es)):
        yield Map.of(dict(zip(es, values, strict=True)), es, fs)


def left_inverse(f: Map) -> Map:
    """g: F → E з g ∘ f = I_E. Існує ⇔ f ін'єктивне (і E ≠ ∅ або F = ∅)."""
    if not f.injective:
        raise ValueError("ліве обернене існує лише для ін'єкції")
    if not f.domain:
        if f.codomain:
            raise ValueError("відображення в ∅ з непорожньої F не існує")
        return Map.of({}, f.codomain, f.domain)
    back = {y: x for x, y in f.graph}
    anchor = next(iter(sorted(f.domain, key=repr)))  # куди відправити y ∉ f(E) — будь-куди
    return Map.of(lambda y: back.get(y, anchor), f.codomain, f.domain)


def right_inverse(f: Map) -> Map:
    """s: F → E з f ∘ s = I_F. Існує ⇔ f сюр'єктивне. Для кожного y обираємо ОДИН x із f⁻¹({y}):
    у скінченному випадку — найменший; у загальному це і є аксіома вибору."""
    if not f.surjective:
        raise ValueError("праве обернене існує лише для сюр'єкції")
    return Map.of(lambda y: min(f.preimage({y}), key=repr), f.codomain, f.domain)


def pullback(u: Map, f: Map) -> Map:
    """u*f = f ∘ u — «прообраз f при заміні змінних u: E₁ → E» (Шварц, (I, 2; 5))."""
    return compose(f, u)


def pushforward(v: Map, f: Map) -> Map:
    """v ∘ f — «образ f при заміні функції v: F → F₂»."""
    return compose(v, f)
