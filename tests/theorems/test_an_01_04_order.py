"""Шварц, гл. I §4 — відношення порядку: висновки (hypothesis) і контрприклад на кожну умову."""

from __future__ import annotations

import itertools
import math

import numpy as np
from hypothesis import given, settings
from hypothesis import strategies as st

from mathkit.core import order
from mathkit.core.relations import Relation


@st.composite
def posets(draw, max_n: int = 7) -> Relation:
    """Випадковий порядок: транзитивне замикання випадкового DAG (ребра лише i → j, i < j)."""
    n = draw(st.integers(1, max_n))
    edges = draw(st.sets(st.tuples(st.integers(0, n - 1), st.integers(0, n - 1))))
    lt = {(i, j) for i, j in edges if i < j}
    for k, i, j in itertools.product(range(n), repeat=3):  # Флойд–Уоршелл: k — зовнішній
        if (i, k) in lt and (k, j) in lt:
            lt.add((i, j))
    return Relation(frozenset(range(n)), frozenset(lt | {(i, i) for i in range(n)}))


# ── аксіоми й приклади 1°–6° ────────────────────────────────────────────────


def test_examples_are_orders():
    assert order.is_order(Relation.of(lambda x, y: x <= y, range(-3, 4)))  # 1°
    assert order.is_order(Relation.of(lambda x, y: x >= y, range(-3, 4)))  # протилежний
    words = ["", "a", "ab", "abc", "b", "ba", "bb"]
    assert order.is_order(Relation.of(order.lex_le, words))  # 2°
    assert order.is_total(Relation.of(order.lex_le, words))
    assert order.is_order(order.inclusion("abc"))  # 3°
    assert order.is_order(order.product_order([(0, 0), (1, 0), (0, 1), (1, 1), (2, 1)]))  # 4°
    assert order.is_order(order.divisibility(30))  # 5°
    assert order.is_order(order.chaotic(range(5)))  # 6°


def test_examples_3_to_6_are_not_total():
    assert not order.is_total(order.inclusion("ab"))  # {a} і {b}
    assert not order.is_total(order.product_order([(0, 1), (1, 0)]))
    assert (2, 3) in order.incomparable(order.divisibility(6))
    assert not order.is_total(order.chaotic(range(2)))


def test_without_antisymmetry_divisibility_on_z():
    """Подільність на Z — лише передпорядок: 2 | −2 і −2 | 2, але 2 ≠ −2."""
    r = Relation.of(lambda a, b: a != 0 and b % a == 0, [x for x in range(-6, 7) if x])
    f = order.order_failures(r)
    assert f["reflexive"] is None and f["transitive"] is None
    assert f["antisymmetric"] is not None


def test_without_reflexivity_strict_inequality():
    r = Relation.of(lambda x, y: x < y, range(4))
    assert order.order_failures(r)["reflexive"] is not None
    assert r.transitive() and order.antisymmetric(r)


def test_without_transitivity():
    r = Relation.of(lambda x, y: x == y or y == x + 1, range(4))  # «на один крок вище»
    assert r.reflexive() and order.antisymmetric(r)
    assert order.order_failures(r)["transitive"] == (0, 1, 2)


def test_nan_breaks_reflexivity_of_float_le():
    """IEEE 754: nan ≤ nan хибне — ≤ на float з NaN не є порядком, sorted() плутається."""
    nan = float("nan")
    assert not (nan <= nan)
    xs = [3.0, nan, 1.0, 2.0]
    assert sorted(xs) != sorted(sorted(xs)[::-1])  # результат залежить від порядку на вході


# ── максимум і точна верхня грань ───────────────────────────────────────────


@given(posets(), st.data())
@settings(max_examples=150, deadline=None)
def test_maximum_and_sup_are_unique_and_sup_in_a_is_max(r, data):
    a = data.draw(st.sets(st.sampled_from(sorted(r.universe))))
    m = [x for x in a if x in order.upper_bounds(r, a)]
    assert len(m) <= 1  # максимум єдиний — антисиметричність
    s = order.sup(r, a)
    least = [u for u in order.upper_bounds(r, a) if all(r(u, v) for v in order.upper_bounds(r, a))]
    assert len(least) <= 1 and (s is None) == (not least)
    if s is not None and s in a:
        assert order.maximum(r, a) == s  # sup ∈ A ⟺ sup — максимум
    if order.maximum(r, a) is not None:
        assert order.sup(r, a) == order.maximum(r, a)


@given(posets(), st.data())
@settings(max_examples=100, deadline=None)
def test_maximum_implies_unique_maximal(r, data):
    a = data.draw(st.sets(st.sampled_from(sorted(r.universe)), min_size=1))
    mx = order.maximal(r, a)
    assert mx  # у скінченній непорожній частині максимальні є завжди
    if order.maximum(r, a) is not None:
        assert mx == {order.maximum(r, a)}


def test_maximal_without_maximum():
    """Два несумісні максимальні — максимуму немає (фронт Парето)."""
    r = order.product_order([(0, 0), (1, 0), (0, 1)])
    assert order.maximal(r, r.universe) == {(1, 0), (0, 1)}
    assert order.maximum(r, r.universe) is None


def test_bounded_but_no_sup():
    """Мажоранти є, найменшої немає: a, b < c, d, а c і d непорівнянні."""
    r = Relation.of(
        lambda x, y: x == y or (x in "ab" and y in "cd"),
        "abcd",
    )
    assert order.is_order(r)
    assert order.upper_bounds(r, "ab") == {"c", "d"}
    assert order.sup(r, "ab") is None


def test_sup_and_inf_in_power_set_are_union_and_intersection():
    r = order.inclusion("abc")
    fam = [frozenset("a"), frozenset("ab"), frozenset("c")]
    assert order.sup(r, fam) == frozenset("abc")
    assert order.inf(r, fam) == frozenset()
    assert order.sup(r, []) == frozenset()  # sup ∅ — найменший елемент
    assert order.inf(r, []) == frozenset("abc")  # inf ∅ — найбільший


@given(st.lists(st.integers(1, 12), min_size=1, max_size=4))
@settings(max_examples=60, deadline=None)
def test_sup_inf_in_divisibility_are_lcm_gcd(xs):
    n = math.lcm(*xs)
    r = order.divisibility(n)
    assert order.sup(r, xs) == n
    assert order.inf(r, xs) == math.gcd(*xs)


# ── теорема 2: характеризація sup у R ───────────────────────────────────────


@given(st.lists(st.floats(-100, 100), min_size=1, max_size=30), st.floats(0.001, 50))
def test_theorem_2_characterization(xs, eps):
    b = max(xs)  # для скінченної A sup = max
    assert all(x <= b for x in xs)  # a)
    b1 = b - eps
    assert any(b1 <= x <= b for x in xs)  # b)


def test_theorem_2_needs_nonempty_and_majorizable():
    assert order.sup_ext([]) == -math.inf and order.inf_ext([]) == math.inf
    assert order.sup_ext([]) < order.inf_ext([])  # sup A ≥ inf A хибне для ∅
    assert order.sup_ext(range(10**6)) == 10**6 - 1  # скінченне — гаразд


def test_theorem_2_fails_in_rationals():
    """У Q: A = {x : x² < 2} мажорована, але кожна раціональна мажоранта не найменша."""
    from fractions import Fraction

    def smaller_majorant(u: Fraction) -> Fraction:  # Ньютон: u ↦ (u + 2/u)/2 < u, і ще > √2
        return (u + 2 / u) / 2

    u = Fraction(2)
    for _ in range(5):
        v = smaller_majorant(u)
        assert v < u and v * v > 2  # нова мажоранта, менша за попередню
        u = v


# ── обвідна (I, 4; 2) ───────────────────────────────────────────────────────


@given(st.integers(1, 6), st.integers(1, 8), st.integers(0, 10**6))
def test_upper_envelope_is_least_upper_bound_in_rf(k, m, seed):
    rng = np.random.default_rng(seed)
    fs = rng.normal(size=(k, m))
    f0 = order.upper_envelope(fs)
    assert np.all(fs <= f0)  # мажоранта
    g = f0 + rng.uniform(0, 1, size=m)  # будь-яка інша мажоранта ≥ f0
    assert np.all(f0 <= g)
    assert np.all(fs.max(axis=0) == f0)


def test_envelope_vs_number_sup():
    """Два різні поняття: sup у R^F — функція, sup у R усіх значень — число."""
    x = np.linspace(0, 1, 101)
    fs = np.stack([x, 1 - x])
    f0 = order.upper_envelope(fs)
    assert f0.min() == 0.5 and f0.max() == 1.0
    assert order.sup_ext(fs.ravel()) == 1.0


# ── монотонні відображення ──────────────────────────────────────────────────


@given(st.lists(st.integers(0, 3), min_size=1, max_size=8))
def test_increasing_and_decreasing_on_a_chain_is_constant(vals):
    chain = Relation.of(lambda x, y: x <= y, range(len(vals)))
    target = Relation.of(lambda x, y: x <= y, range(4))

    def f(i: int) -> int:
        return vals[i]

    if order.is_increasing(f, chain, target) and order.is_decreasing(f, chain, target):
        assert len(set(vals)) == 1


def test_total_order_is_needed_for_constancy():
    """Виноска с. 26: на хаотичному порядку будь-яке f і зростає, і спадає."""
    e = order.chaotic(range(3))
    tgt = Relation.of(lambda x, y: x <= y, range(3))

    def f(i: int) -> int:
        return i

    assert order.is_increasing(f, e, tgt) and order.is_decreasing(f, e, tgt)
    assert len({f(i) for i in range(3)}) == 3


def test_strictly_increasing_need_not_be_injective_off_chains():
    """(I, 4; 4) на неповному порядку: непорівнянні точки можуть злитися."""
    src = order.product_order([(0, 0), (1, 0), (0, 1), (1, 1)])
    tgt = Relation.of(lambda x, y: x <= y, range(3))

    def f(p):
        return p[0] + p[1]

    assert order.is_strictly_increasing(f, src, tgt)
    assert f((1, 0)) == f((0, 1))


# ── передпорядок → порядок на фактормножині ─────────────────────────────────


@given(st.lists(st.integers(0, 4), min_size=1, max_size=9))
def test_preorder_by_score_gives_order_on_quotient(scores):
    r = Relation.of(lambda i, j: scores[i] <= scores[j], range(len(scores)))
    assert order.is_preorder(r)
    eq, q = order.antisymmetrization(r)
    assert eq.is_equivalence()
    assert order.is_order(q) and order.is_total(q)
    assert len(q.universe) == len(set(scores))  # класи — рівні рахунку


@given(posets())
@settings(max_examples=100, deadline=None)
def test_linear_extension_respects_order(r):
    ext = order.linear_extension(r)
    pos = {x: i for i, x in enumerate(ext)}
    assert sorted(pos) == sorted(r.universe)
    assert all(pos[x] <= pos[y] for x, y in r.pairs)


# ── R̄, квантиль, Парето ─────────────────────────────────────────────────────


@given(
    st.lists(st.floats(-10, 10), min_size=1, max_size=10, unique=True),
    st.floats(0.01, 1.0),
    st.floats(-12, 12),
)
def test_quantile_galois_connection(xs, p, x):
    """F⁻¹(p) ≤ x ⟺ p ≤ F(x) — узагальнене обернене до неспадної F."""
    xs = np.sort(np.asarray(xs))
    cdf = np.arange(1, len(xs) + 1) / len(xs)

    def big_f(t: float) -> float:
        return float(np.searchsorted(xs, t, side="right")) / len(xs)

    q = order.quantile(xs, cdf, p)
    assert (q <= x) == (p <= big_f(x))


def test_quantile_of_impossible_level_is_plus_infinity():
    assert order.quantile(np.array([0.0, 1.0]), np.array([0.5, 0.9]), 0.95) == math.inf


@given(st.integers(0, 10**6))
def test_pareto_front_is_the_set_of_maximal_elements(seed):
    pts = np.random.default_rng(seed).integers(0, 6, size=(12, 2))
    idx = set(order.pareto_front(pts).tolist())
    r = order.product_order(pts.tolist())
    front = order.maximal(r, r.universe)
    assert {tuple(pts[i]) for i in idx} == front
