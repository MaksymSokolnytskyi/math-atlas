"""Алгебраїчні структури зі скінченною таблицею: операція, її властивості, гомо- та ізоморфізми.

Вінберг, гл. 1 §1: операція на M — це відображення M × M → M. Для скінченної M воно цілком задається
**таблицею Келі** (*Cayley table*): рядок a, стовпчик b, у клітинці — a ∘ b. Усе, що алгебраїст хоче
знати про структуру, читається з таблиці; ізоморфізм — це перейменування елементів, яке переводить
одну таблицю в іншу.

Свідки (*witnesses*) замість bool: перевірка повертає None, якщо властивість виконується, і конкретний
контрприклад, якщо ні, — щоб тести й рисунки могли його показати.
"""

from __future__ import annotations

import itertools
import math
from collections.abc import Callable, Hashable, Iterable, Mapping, Sequence
from dataclasses import dataclass
from typing import Any

Op = Callable[[Any, Any], Any]


@dataclass(frozen=True)
class Magma:
    """Множина з однією операцією (*magma*): скінченна, операція збережена таблицею."""

    elements: tuple[Hashable, ...]
    table: Mapping[tuple[Hashable, Hashable], Hashable]

    @classmethod
    def of(cls, elements: Iterable[Hashable], op: Op) -> Magma:
        """Будує таблицю; падає, якщо операція виводить за межі множини (не є операцією на M)."""
        els = tuple(elements)
        table = {(a, b): op(a, b) for a in els for b in els}
        inside = set(els)
        for (a, b), c in table.items():
            if c not in inside:
                raise ValueError(
                    f"{a!r} ∘ {b!r} = {c!r} не лежить у множині: це не операція на ній"
                )
        return cls(els, table)

    def __call__(self, a: Hashable, b: Hashable) -> Hashable:
        return self.table[(a, b)]

    def __len__(self) -> int:
        return len(self.elements)

    # ── властивості операції (None = виконується; інакше — свідок порушення) ──

    def associativity_witness(self) -> tuple[Hashable, Hashable, Hashable] | None:
        for a, b, c in itertools.product(self.elements, repeat=3):
            if self(self(a, b), c) != self(a, self(b, c)):
                return a, b, c
        return None

    def commutativity_witness(self) -> tuple[Hashable, Hashable] | None:
        for a, b in itertools.combinations(self.elements, 2):
            if self(a, b) != self(b, a):
                return a, b
        return None

    def associative(self) -> bool:
        return self.associativity_witness() is None

    def commutative(self) -> bool:
        return self.commutativity_witness() is None

    def identity(self) -> Hashable | None:
        """Нейтральний елемент e: e∘a = a∘e = a для всіх a (якщо є, він єдиний)."""
        for e in self.elements:
            if all(self(e, a) == a == self(a, e) for a in self.elements):
                return e
        return None

    def absorbing(self) -> Hashable | None:
        """Поглинальний елемент z: z∘a = a∘z = z (як 0 для множення)."""
        for z in self.elements:
            if all(self(z, a) == z == self(a, z) for a in self.elements):
                return z
        return None

    def inverses(self) -> dict[Hashable, Hashable] | None:
        """a ↦ a⁻¹ (a∘a⁻¹ = a⁻¹∘a = e), якщо є нейтральний і кожен елемент оборотний."""
        e = self.identity()
        if e is None:
            return None
        out = {}
        for a in self.elements:
            inv = next((b for b in self.elements if self(a, b) == e == self(b, a)), None)
            if inv is None:
                return None
            out[a] = inv
        return out

    def is_group(self) -> bool:
        return self.associative() and self.inverses() is not None

    def latin(self) -> bool:
        """Кожен рядок і стовпчик — перестановка елементів (рівняння a∘x = b, x∘a = b мають
        єдиний розв'язок). Для асоціативної операції це рівносильно групі."""
        s = set(self.elements)
        rows = all({self(a, b) for b in self.elements} == s for a in self.elements)
        cols = all({self(a, b) for a in self.elements} == s for b in self.elements)
        return rows and cols

    def matrix(self, order: Sequence[Hashable] | None = None) -> list[list[int]]:
        """Таблиця Келі як матриця індексів (для рисунків)."""
        order = list(order or self.elements)
        idx = {x: i for i, x in enumerate(order)}
        return [[idx[self(a, b)] for b in order] for a in order]

    def transport(self, f: Mapping[Hashable, Hashable]) -> Magma:
        """Перенести операцію вздовж бієкції f: M → N: a' ∗ b' = f(f⁻¹a' ∘ f⁻¹b').

        Тоді f — ізоморфізм за побудовою: це рівно «перейменування» елементів таблиці.
        """
        back = {v: k for k, v in f.items()}
        if len(back) != len(self.elements) or set(f) != set(self.elements):
            raise ValueError("f має бути бієкцією з M")
        els = tuple(f[a] for a in self.elements)
        return Magma(
            els, {(f[a], f[b]): f[self(a, b)] for a in self.elements for b in self.elements}
        )


# ── замкненість ──────────────────────────────────────────────────────────────


def not_closed(subset: Iterable[Any], op: Op, member: Callable[[Any], bool] | None = None):
    """Свідок незамкненості: (a, b, a∘b) з a∘b ∉ підмножини; None — якщо замкнена.

    Для нескінченних множин передаємо скінченну вибірку `subset` і предикат належності `member`
    (тоді None означає лише «на вибірці контрприкладу не знайдено»).
    """
    els = list(subset)
    inside = member or set(els).__contains__
    for a, b in itertools.product(els, repeat=2):
        c = op(a, b)
        if not inside(c):
            return a, b, c
    return None


# ── гомоморфізми й ізоморфізми ────────────────────────────────────────────────


def homomorphism_witness(f: Mapping, m: Magma, n: Magma) -> tuple[Hashable, Hashable] | None:
    """Пара (a, b) з f(a∘b) ≠ f(a)∗f(b); None — якщо f зберігає операцію."""
    for a, b in itertools.product(m.elements, repeat=2):
        if f[m(a, b)] != n(f[a], f[b]):
            return a, b
    return None


def is_homomorphism(f: Mapping, m: Magma, n: Magma) -> bool:
    return homomorphism_witness(f, m, n) is None


def is_bijection(f: Mapping, m: Magma, n: Magma) -> bool:
    values = list(f.values())
    return (
        set(f) == set(m.elements)
        and len(set(values)) == len(values) == len(n)
        and set(values) == set(n.elements)
    )


def is_isomorphism(f: Mapping, m: Magma, n: Magma) -> bool:
    """Означення 1 Вінберга: f бієктивне і f(a∘b) = f(a)∗f(b)."""
    return is_bijection(f, m, n) and is_homomorphism(f, m, n)


def isomorphisms(m: Magma, n: Magma) -> list[dict]:
    """Усі ізоморфізми M → N (перебір з відсіканням: будуємо f елемент за елементом і
    перевіряємо f(a∘b) = f(a)∗f(b) щойно всі три значення визначено)."""
    if len(m) != len(n):
        return []
    els = list(m.elements)
    out: list[dict] = []

    def extend(f: dict, used: set) -> None:
        for a, b in itertools.product(f, repeat=2):
            c = m(a, b)
            if c in f and f[c] != n(f[a], f[b]):
                return
        if len(f) == len(els):
            out.append(dict(f))
            return
        a = els[len(f)]
        for y in n.elements:
            if y not in used:
                f[a] = y
                extend(f, used | {y})
                del f[a]

    extend({}, set())
    return out


def isomorphic(m: Magma, n: Magma) -> bool:
    return bool(isomorphisms(m, n))


def automorphisms(m: Magma) -> list[dict]:
    return isomorphisms(m, m)


def compose(g: Mapping, f: Mapping) -> dict:
    """(g∘f)(a) = g(f(a)) для відображень, заданих словниками."""
    return {a: g[f[a]] for a in f}


def inverse(f: Mapping) -> dict:
    return {v: k for k, v in f.items()}


# ── стандартні приклади з §1 ─────────────────────────────────────────────────


def zmod_add(m: int) -> Magma:
    """(ℤ/m, +) — додавання за модулем m (кільця лишків — al.01.05)."""
    return Magma.of(range(m), lambda a, b: (a + b) % m)


def zmod_mul(m: int, units_only: bool = False) -> Magma:
    """(ℤ/m, ·); з units_only — лише оборотні лишки (взаємно прості з m)."""
    from math import gcd

    els = [a for a in range(m) if not units_only or gcd(a, m) == 1]
    return Magma.of(els, lambda a, b: (a * b) % m)


def maps_monoid(n: int) -> Magma:
    """Усі відображення {0,…,n−1} → себе з композицією (приклад 1 Вінберга).

    Відображення — кортеж образів; (f∘g)(i) = f(g(i)): спершу g, потім f.
    """
    els = list(itertools.product(range(n), repeat=n))
    return Magma.of(els, lambda f, g: tuple(f[g[i]] for i in range(n)))


def digits_match(a: int, b: int) -> int:
    """«Число однакових цифр» (Вінберг, с. 11) у нашому прочитанні: кількість позицій (рахуючи
    справа), на яких десяткові цифри a і b однакові; коротше число доповнюємо нулями зліва."""
    if a < 0 or b < 0:
        raise ValueError("операція визначена на ℤ₊")
    da, db = str(a)[::-1], str(b)[::-1]
    width = max(len(da), len(db))
    da, db = da.ljust(width, "0"), db.ljust(width, "0")
    return sum(x == y for x, y in zip(da, db, strict=True))


def translation(a):
    """Паралельне перенесення t_a: x ↦ x + a (приклад 4)."""
    return lambda x: x + a


# ── §2: аксіоми абелевої групи, підгрупи, узагальнена асоціативність ─────────


def vinberg_axioms(m: Magma) -> dict[str, Any]:
    """Аксіоми абелевої групи **у формі Вінберга** (означення 1, с. 14): нуль і протилежний лише
    з одного боку (a + 0 = a, a + (−a) = 0). Значення — None, якщо аксіома виконується, і свідок
    порушення, якщо ні. Нуль шукаємо серед правих нейтральних; протилежні — для першого такого.
    """
    out: dict[str, Any] = {
        "comm": m.commutativity_witness(),
        "assoc": m.associativity_witness(),
    }
    zeros = right_identities(m)
    if not zeros:
        # свідок: для кожного кандидата e — свій елемент a з a∘e ≠ a
        out["zero"] = {e: next(a for a in m.elements if m(a, e) != a) for e in m.elements}
        out["neg"] = "немає нуля"
        return out
    out["zero"] = None
    z = zeros[0]
    bad = next((a for a in m.elements if all(m(a, b) != z for b in m.elements)), None)
    out["neg"] = bad
    return out


def is_abelian_group(m: Magma) -> bool:
    return all(w is None for w in vinberg_axioms(m).values())


def right_identities(m: Magma) -> list[Hashable]:
    """Усі e з a∘e = a для всіх a (у неабелевому світі їх може бути багато — див. left_zero)."""
    return [e for e in m.elements if all(m(a, e) == a for a in m.elements)]


def solutions(m: Magma, a: Hashable, b: Hashable) -> list[Hashable]:
    """Усі x з x∘a = b. У групі — рівно один (b∘a⁻¹), у довільній магмі — скільки завгодно."""
    return [x for x in m.elements if m(x, a) == b]


def left_zero(elements: Iterable[Hashable]) -> Magma:
    """a∘b = a: асоціативна, кожен елемент — правий нейтральний, кожен має лівий «обернений»,
    але це не група при |M| ≥ 2 (рівняння x∘a = b має |M| або 0 розв'язків)."""
    return Magma.of(elements, lambda a, b: a)


def is_subgroup_of(m: Magma, subset: Iterable[Hashable]) -> bool:
    """Означення 2 Вінберга: замкнена, з кожним елементом — протилежний, містить нуль."""
    b = set(subset)
    inv = m.inverses()
    e = m.identity()
    if inv is None or e is None:
        raise ValueError("m — не група")
    closed = all(m(x, y) in b for x in b for y in b)
    return closed and all(inv[x] in b for x in b) and e in b


def closed_subsets(m: Magma, nonempty: bool = True) -> list[frozenset]:
    """Усі підмножини, замкнені щодо операції (перебір 2^n — лише для малих n)."""
    els = m.elements
    out = []
    for r in range(1 if nonempty else 0, len(els) + 1):
        for c in itertools.combinations(els, r):
            s = set(c)
            if all(m(x, y) in s for x in c for y in c):
                out.append(frozenset(c))
    return out


def subgroups(m: Magma) -> list[frozenset]:
    """Усі підгрупи скінченної групи — як замкнені непорожні підмножини (перебір 2^n, лише n ≲ 14;
    для скінченної групи
    цього досить: задача 1 нотатки al.01.02); результат звіряємо з is_subgroup_of у тестах."""
    return closed_subsets(m)


def generated(m: Magma, gens: Iterable[Hashable]) -> frozenset:
    """Найменша підгрупа, що містить gens: замикаємо щодо операції й обернених."""
    inv = m.inverses()
    e = m.identity()
    if inv is None:
        raise ValueError("m — не група")
    s = {e, *gens}
    frontier = list(s)
    while frontier:
        new = set()
        for x in frontier:
            for y in list(s):
                for z in (m(x, y), m(y, x), inv[x]):
                    if z not in s:
                        new.add(z)
        s |= new
        frontier = list(new)
    return frozenset(s)


# Узагальнена асоціативність: розстановка дужок = бінарне дерево з n листками.
# Листок — ціле число (індекс доданка), внутрішній вузол — пара (ліве, праве).
Tree = Any


def bracketings(n: int, start: int = 0) -> list[Tree]:
    """Усі способи розставити дужки в a_start ∘ … ∘ a_{start+n−1}; їх Catalan(n−1)."""
    if n == 1:
        return [start]
    out = []
    for k in range(1, n):
        for left in bracketings(k, start):
            for right in bracketings(n - k, start + k):
                out.append((left, right))
    return out


def catalan(n: int) -> int:
    return math.comb(2 * n, n) // (n + 1)


def evaluate(tree: Tree, op: Op, values: Sequence[Any]) -> Any:
    if isinstance(tree, int):
        return values[tree]
    return op(evaluate(tree[0], op, values), evaluate(tree[1], op, values))


def show(tree: Tree, names: str = "abcdefghij", outer: bool = False) -> str:
    """((a b) c) у рядок без знаків операції: '(ab)c'."""
    if isinstance(tree, int):
        return names[tree]
    s = show(tree[0], names, True) + show(tree[1], names, True)
    return f"({s})" if outer else s


def rotations(tree: Tree) -> list[Tree]:
    """Сусіди за одним застосуванням асоціативності (x∘y)∘z ↔ x∘(y∘z) у будь-якому вузлі."""
    if isinstance(tree, int):
        return []
    left, right = tree
    out = []
    if not isinstance(left, int):  # (x y) z → x (y z)
        out.append((left[0], (left[1], right)))
    if not isinstance(right, int):  # x (y z) → (x y) z
        out.append(((left, right[0]), right[1]))
    out += [(t, right) for t in rotations(left)]
    out += [(left, t) for t in rotations(right)]
    return out


def rotation_distances(n: int, source: Tree | None = None) -> dict[Tree, int]:
    """BFS у графі розстановок дужок: скільки кроків асоціативності від source до кожної."""
    trees = bracketings(n)
    src = trees[-1] if source is None else source
    dist = {src: 0}
    queue = [src]
    for t in queue:
        for u in rotations(t):
            if u not in dist:
                dist[u] = dist[t] + 1
                queue.append(u)
    return dist


def rotation_diameter(n: int) -> int:
    return max(max(rotation_distances(n, t).values()) for t in bracketings(n))


def left_comb(n: int) -> Tree:
    """((…(a₀a₁)a₂)…)a_{n−1} — нормальна форма «дужки зліва»."""
    t: Tree = 0
    for k in range(1, n):
        t = (t, k)
    return t
