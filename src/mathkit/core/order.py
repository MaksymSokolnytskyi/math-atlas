"""Відношення порядку на скінченній множині: межі, максимум, sup, монотонність, грані в R̄.

Порядок на E — це відношення R ⊂ E × E (див. `relations.Relation`), рефлексивне, транзитивне й
антисиметричне (Шварц, гл. I §4, (I, 4; 1)). Тут скінченний частково впорядкований набір
(*poset*) — це `Relation`, а все решта (мажоранти, максимум, точна верхня грань, діаграма Гассе,
лінійне продовження) обчислюється з множини пар, як у книзі.
"""

from __future__ import annotations

import itertools
import math
from collections.abc import Callable, Hashable, Iterable, Sequence

import numpy as np

from mathkit.core.relations import Relation

Elem = Hashable


# ── аксіоми (I, 4; 1) ───────────────────────────────────────────────────────


def antisymmetric(r: Relation) -> bool:
    """c) x ≤ y і y ≤ x ⇒ x = y."""
    return all(x == y for x, y in r.pairs if (y, x) in r.pairs)


def is_preorder(r: Relation) -> bool:
    return r.reflexive() and r.transitive()


def is_order(r: Relation) -> bool:
    return is_preorder(r) and antisymmetric(r)


def order_failures(r: Relation) -> dict[str, tuple | None]:
    """Свідок порушення кожної аксіоми порядку (None — аксіома виконується)."""
    refl = next(((x, x) for x in r.universe if (x, x) not in r.pairs), None)
    trans = next(
        ((x, y, z) for (x, y) in r.pairs for (y2, z) in r.pairs
         if y == y2 and (x, z) not in r.pairs),
        None,
    )  # fmt: skip
    anti = next(((x, y) for x, y in r.pairs if x != y and (y, x) in r.pairs), None)
    return {"reflexive": refl, "transitive": trans, "antisymmetric": anti}


def is_total(r: Relation) -> bool:
    """Повний (лінійний) порядок: будь-які два елементи порівнянні."""
    return all(r(x, y) or r(y, x) for x, y in itertools.combinations(r.universe, 2))


def incomparable(r: Relation) -> list[tuple[Elem, Elem]]:
    return [(x, y) for x, y in itertools.combinations(r.universe, 2) if not (r(x, y) or r(y, x))]


# ── стандартні приклади з с. 22–23 ──────────────────────────────────────────


def divisibility(n: int) -> Relation:
    """Приклад 5°: {1, …, n} з відношенням «a ділить b»."""
    return Relation.of(lambda a, b: b % a == 0, range(1, n + 1))


def inclusion(base: Iterable[Elem]) -> Relation:
    """Приклад 3°: усі частини множини, X ≤ Y ⟺ X ⊂ Y."""
    b = list(base)
    subsets = [frozenset(c) for k in range(len(b) + 1) for c in itertools.combinations(b, k)]
    return Relation.of(lambda x, y: x <= y, subsets)


def chaotic(universe: Iterable[Elem]) -> Relation:
    """Приклад 6°: x ≤ y ⟺ x = y («хаотичний», дискретний порядок)."""
    return Relation.of(lambda x, y: x == y, universe)


def product_order(points: Sequence[Sequence[float]]) -> Relation:
    """Приклад 4° на скінченній F: f ≤ g ⟺ f(x) ≤ g(x) для всіх x (поточковий порядок)."""
    pts = [tuple(p) for p in points]
    return Relation.of(lambda a, b: all(u <= v for u, v in zip(a, b, strict=True)), pts)


def lex_le(a: Sequence, b: Sequence) -> bool:
    """Приклад 2°: алфавітний (лексикографічний) порядок слів; префікс іде раніше."""
    for u, v in zip(a, b, strict=False):
        if u != v:
            return u < v
    return len(a) <= len(b)


# ── межі, максимум, точна верхня грань (с. 23–24) ──────────────────────────


def upper_bounds(r: Relation, part: Iterable[Elem]) -> set[Elem]:
    """Мажоранти частини A: елементи E, що йдуть за всіма елементами A."""
    a = list(part)
    return {m for m in r.universe if all(r(x, m) for x in a)}


def lower_bounds(r: Relation, part: Iterable[Elem]) -> set[Elem]:
    a = list(part)
    return {m for m in r.universe if all(r(m, x) for x in a)}


def maximum(r: Relation, part: Iterable[Elem]) -> Elem | None:
    """Максимум A — мажоранта A, що належить A (якщо є; вона єдина)."""
    a = set(part)
    found = [m for m in upper_bounds(r, a) if m in a]
    return found[0] if found else None


def minimum(r: Relation, part: Iterable[Elem]) -> Elem | None:
    a = set(part)
    found = [m for m in lower_bounds(r, a) if m in a]
    return found[0] if found else None


def sup(r: Relation, part: Iterable[Elem]) -> Elem | None:
    """Точна верхня грань — мінімум множини мажорант."""
    return minimum(r, upper_bounds(r, part))


def inf(r: Relation, part: Iterable[Elem]) -> Elem | None:
    return maximum(r, lower_bounds(r, part))


def maximal(r: Relation, part: Iterable[Elem]) -> set[Elem]:
    """Максимальні елементи (не в Шварца): ніхто в A не стоїть строго вище."""
    a = set(part)
    return {m for m in a if not any(x != m and r(m, x) for x in a)}


# ── діаграма Гассе й лінійне продовження ─────────────────────────────────────


def covers(r: Relation) -> set[tuple[Elem, Elem]]:
    """Ребра діаграми Гассе: x < y і між ними нічого немає."""
    lt = {(x, y) for x, y in r.pairs if x != y}
    return {(x, y) for x, y in lt if not any((x, z) in lt and (z, y) in lt for z in r.universe)}


def linear_extension(r: Relation, key: Callable[[Elem], object] = repr) -> list[Elem]:
    """Топологічне сортування: повний порядок, що продовжує r (алгоритм Кана)."""
    lt = {(x, y) for x, y in r.pairs if x != y}
    indeg = {x: sum(1 for a, b in lt if b == x) for x in r.universe}
    ready = sorted((x for x in r.universe if indeg[x] == 0), key=key)
    out: list[Elem] = []
    while ready:
        x = ready.pop(0)
        out.append(x)
        for a, b in lt:
            if a == x:
                indeg[b] -= 1
                if indeg[b] == 0:
                    ready.append(b)
        ready.sort(key=key)
    if len(out) != len(r.universe):
        raise ValueError("відношення має цикл — це не порядок")
    return out


def antisymmetrization(r: Relation) -> tuple[Relation, Relation]:
    """Передпорядок ≼ → (еквівалентність x ≼ y ≼ x, порядок на класах)."""
    if not is_preorder(r):
        raise ValueError("потрібен передпорядок (рефлексивний і транзитивний)")
    eq = Relation.of(lambda x, y: r(x, y) and r(y, x), r.universe)
    cls = {x: frozenset(eq.cls(x)) for x in r.universe}
    classes = set(cls.values())
    rep = {c: next(iter(c)) for c in classes}
    return eq, Relation.of(lambda a, b: r(rep[a], rep[b]), classes)


# ── монотонні відображення (с. 25–26) ───────────────────────────────────────


def is_increasing(f: Callable[[Elem], Elem], src: Relation, dst: Relation) -> bool:
    """(I, 4; 3): x ≤ y ⇒ f(x) ≤ f(y)."""
    return all(dst(f(x), f(y)) for x, y in src.pairs)


def is_strictly_increasing(f: Callable[[Elem], Elem], src: Relation, dst: Relation) -> bool:
    """(I, 4; 4): x < y ⇒ f(x) < f(y)."""
    return all(dst(f(x), f(y)) and f(x) != f(y) for x, y in src.pairs if x != y)


def is_decreasing(f: Callable[[Elem], Elem], src: Relation, dst: Relation) -> bool:
    return all(dst(f(y), f(x)) for x, y in src.pairs)


# ── дійсні числа: R̄, обвідна, квантиль, Парето ──────────────────────────────


def sup_ext(values: Iterable[float]) -> float:
    """sup у пополненій прямій R̄: sup ∅ = −∞ (виноска с. 26)."""
    return max(values, default=-math.inf)


def inf_ext(values: Iterable[float]) -> float:
    """inf у R̄: inf ∅ = +∞."""
    return min(values, default=math.inf)


def upper_envelope(fs: np.ndarray) -> np.ndarray:
    """(I, 4; 2): f₀(x) = sup_{f∈A} f(x) — sup частини A у (R^F, поточковий порядок).

    fs: масив форми (|A|, |F|), рядок — функція на скінченній F.
    """
    return np.max(fs, axis=0)


def quantile(cdf_x: np.ndarray, cdf_p: np.ndarray, p: float) -> float:
    """Узагальнене обернене F⁻¹(p) = inf{x : F(x) ≥ p} для ступінчастої CDF.

    cdf_x — точки стрибків за зростанням, cdf_p — значення F у них (неспадні).
    Порожня множина дає +∞ — саме домовленість inf ∅ = +∞ із R̄.
    """
    return inf_ext(float(x) for x, q in zip(cdf_x, cdf_p, strict=True) if q >= p)


def pareto_front(points: np.ndarray) -> np.ndarray:
    """Індекси максимальних точок у R^n з поточковим порядком (ніхто не домінує)."""
    pts = np.asarray(points, dtype=float)
    ge = np.all(pts[None, :, :] >= pts[:, None, :], axis=-1)  # ge[i, j]: точка j ≥ точки i
    dominated = (ge & ~np.all(pts[None, :, :] == pts[:, None, :], axis=-1)).any(axis=1)
    return np.flatnonzero(~dominated)
