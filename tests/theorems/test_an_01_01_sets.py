"""Шварц, т. 1, гл. I §1 — множини, елементарні операції (с. 9–11)."""

from math import comb

from hypothesis import given
from hypothesis import strategies as st

from mathkit.core.finite_maps import complement, indicator, intersection, powerset, union
from tests.theorems.strategies import finite_sets, subsets_of


@given(finite_sets)
def test_powerset_has_2_to_the_n_elements(e):
    """|𝔓(E)| = 2ⁿ (с. 10)."""
    assert len(set(powerset(e))) == 2 ** len(e)


@given(st.integers(0, 12))
def test_binomial_sum(n):
    """Виноска с. 10: Σ_p C(n, p) = 2ⁿ — те саме, рахуючи частини за розміром."""
    assert sum(comb(n, p) for p in range(n + 1)) == 2**n


@given(finite_sets)
def test_powerset_recursion(e):
    """Виноска с. 10: частини E = ті, що не містять a, плюс ті, що містять — A_n = 2·A_{n−1}."""
    if not e:
        return
    a = min(e)
    without = powerset(e - {a})
    with_a = [s | {a} for s in without]
    assert sorted(map(sorted, without + with_a)) == sorted(map(sorted, powerset(e)))


@given(finite_sets.flatmap(lambda e: st.tuples(st.just(e), subsets_of(e))))
def test_subsets_are_indicator_functions(case):
    """𝔓(E) ≅ {0,1}^E: частина ↔ її індикатор. Звідси 2ⁿ без жодної рекурсії."""
    e, a = case
    one = indicator(a, e)
    assert frozenset(x for x, v in one.items() if v) == a


@given(finite_sets.flatmap(lambda e: st.tuples(st.just(e), subsets_of(e), subsets_of(e))))
def test_complement_basics(case):
    """∁∁A = A; A ⊂ B ⇒ ∁A ⊃ ∁B (с. 10)."""
    e, a, b = case
    assert complement(complement(a, e), e) == a
    if a <= b:
        assert complement(a, e) >= complement(b, e)


@given(finite_sets.flatmap(lambda e: st.tuples(st.just(e), st.lists(subsets_of(e), max_size=5))))
def test_de_morgan_for_families(case):
    """(I, 1; 1) для довільної сім'ї: ∁(⋂ Aᵢ) = ⋃ ∁Aᵢ, ∁(⋃ Aᵢ) = ⋂ ∁Aᵢ — і для порожньої сім'ї."""
    e, family = case
    comps = [complement(a, e) for a in family]
    assert complement(intersection(family, e), e) == union(comps)
    assert complement(union(family), e) == intersection(comps, e)


def test_empty_family_conventions():
    """⋃ порожньої сім'ї = ∅, ⋂ порожньої сім'ї = E — інакше де Морган ламається на I = ∅."""
    e = frozenset({1, 2, 3})
    assert union([]) == frozenset()
    assert intersection([], e) == e
    assert complement(union([]), e) == intersection([], e)


def test_product_is_not_commutative():
    """(x, y) ≠ (y, x) при x ≠ y (с. 11): E × F і F × E — різні множини пар."""
    e, f = {0, 1}, {"a"}
    assert {(x, y) for x in e for y in f} != {(y, x) for x in e for y in f}


@given(finite_sets, finite_sets, finite_sets)
def test_product_associativity_is_a_bijection_not_equality(e, f, g):
    """(E×F)×G і E×(F×G) — різні множини, але ((x,y),z) ↦ (x,(y,z)) — бієкція.
    Шварц їх «ототожнює» (с. 11) — тобто домовляється не розрізняти через цю бієкцію."""
    left = {((x, y), z) for x in e for y in f for z in g}
    right = {(x, (y, z)) for x in e for y in f for z in g}
    phi = {((x, y), z): (x, (y, z)) for (x, y), z in left}
    assert set(phi.values()) == right and len(phi) == len(right)
    if left:
        assert left != right
