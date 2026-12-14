"""Шварц, т. 1, гл. I §3 — відношення еквівалентності, фактормножина (с. 17–21).

Висновки теорем — на випадкових відношеннях (hypothesis); кожна умова — контрприкладом, де без неї
висновок ламається.
"""

import itertools
import math
from fractions import Fraction

import numpy as np
import pytest
from hypothesis import given
from hypothesis import strategies as st

from mathkit.core import groups
from mathkit.core.finite_maps import Map, compose
from mathkit.core.relations import (
    Relation,
    UnionFind,
    bell,
    compatible,
    descend,
    equivalence_closure,
    factor,
    from_partition,
    is_partition,
    kernel,
    partitions,
    respects,
)
from tests.theorems.strategies import maps

E = frozenset(range(7))


@st.composite
def relations(draw, universe=E):
    u = sorted(universe)
    pairs = draw(st.frozensets(st.tuples(st.sampled_from(u), st.sampled_from(u)), max_size=12))
    return Relation(frozenset(u), pairs)


@st.composite
def equivalences(draw, universe=E):
    """Випадкова еквівалентність = замикання випадкового відношення."""
    return equivalence_closure(draw(relations(universe)))


# ── Теорема с. 18: два класи або збігаються, або не перетинаються ─────────────


@given(equivalences())
def test_classes_equal_or_disjoint(r):
    for x, y in itertools.product(r.universe, repeat=2):
        a, b = r.cls(x), r.cls(y)
        assert a == b or not (a & b)


@given(equivalences())
def test_classes_form_a_partition_and_give_back_the_relation(r):
    blocks = r.quotient()
    assert is_partition(blocks, r.universe)
    assert from_partition(blocks, r.universe) == r


def test_without_transitivity_classes_overlap():
    """|x − y| ≤ 1 на {0,1,2}: рефлексивне й симетричне, але «класи» {0,1} і {0,1,2} перетинаються."""
    r = Relation.of(lambda x, y: abs(x - y) <= 1, range(3))
    assert r.reflexive() and r.symmetric() and not r.transitive()
    a, b = r.cls(0), r.cls(1)
    assert a != b and a & b


def test_without_symmetry_classes_overlap():
    """x ≤ y: «клас» 0 — уся множина, «клас» 1 — {1, 2}: перетинаються, але різні."""
    r = Relation.of(lambda x, y: x <= y, range(3))
    assert r.reflexive() and r.transitive() and not r.symmetric()
    assert r.cls(0) & r.cls(1) and r.cls(0) != r.cls(1)


def test_without_reflexivity_classes_do_not_cover():
    """Симетричне й транзитивне, але не рефлексивне: точка 2 без пари — жодному «класу» не належить."""
    r = Relation(frozenset(range(3)), frozenset({(0, 0), (0, 1), (1, 0), (1, 1)}))
    assert r.symmetric() and r.transitive() and not r.reflexive()
    assert 2 not in r.cls(2)
    assert r.failures()["reflexive"] == 2


# ── Еквівалентності ↔ розбиття: їх рівно B_n (числа Белла) ────────────────────


@pytest.mark.parametrize("n", range(5))
def test_number_of_equivalences_is_bell(n):
    u = range(n)
    all_pairs = list(itertools.product(u, repeat=2))
    count = sum(
        Relation(frozenset(u), frozenset(itertools.compress(all_pairs, mask))).is_equivalence()
        for mask in itertools.product((0, 1), repeat=len(all_pairs))
    )
    assert count == bell(n) == sum(1 for _ in partitions(u))


def test_bell_numbers():
    assert [bell(n) for n in range(8)] == [1, 1, 2, 5, 15, 52, 203, 877]


# ── Сюр'єкція задає еквівалентність, класи — шари f⁻¹({z}) (с. 19) ───────────


@given(maps())
def test_kernel_is_equivalence_with_fibres_as_classes(f):
    r = kernel(f)
    assert r.is_equivalence()
    assert r.quotient() == frozenset(f.preimage({z}) for z in f.range)


@given(maps())
def test_canonical_factorization(f):
    """f = i ∘ b ∘ π: π сюр'єктивне, b бієктивне, i ін'єктивне (не в Шварца, але це його «модель»)."""
    pi, b, i = factor(f)
    assert pi.surjective and b.bijective and i.injective
    assert compose(i, compose(b, pi)) == f


@given(equivalences(), st.data())
def test_universal_property_of_quotient(r, data):
    """g спускається на E/R ⟺ g стала на класах; тоді ḡ ∘ π = g."""
    blocks = sorted(r.quotient(), key=sorted)
    values = {b: data.draw(st.integers(0, 3)) for b in blocks}
    g = Map.of(lambda x: values[r.cls(x)], r.universe, range(4))
    assert respects(g, r)
    assert compose(descend(g, r), r.projection()) == g


def test_descend_fails_when_not_constant_on_classes():
    r = from_partition([{0, 1}, {2}], range(3))
    g = Map.of(lambda x: x, range(3), range(3))
    with pytest.raises(ValueError):
        descend(g, r)


# ── Приклади Шварца ───────────────────────────────────────────────────────────


def test_example_1_rationals():
    """(p, q) ≡ (p', q') ⟺ pq' − p'q = 0, q ≠ 0: класи — раціональні числа."""
    pairs = [(p, q) for p in range(-3, 4) for q in range(-3, 4) if q != 0]
    r = Relation.of(lambda a, b: a[0] * b[1] - b[0] * a[1] == 0, pairs)
    assert r.is_equivalence()
    assert all(len({Fraction(p, q) for p, q in c}) == 1 for c in r.quotient())


def test_example_1_needs_q_nonzero():
    """З q = 0 пара (0, 0) «еквівалентна» всьому — транзитивність ламається."""
    pairs = [(p, q) for p in range(-2, 3) for q in range(-2, 3)]
    r = Relation.of(lambda a, b: a[0] * b[1] - b[0] * a[1] == 0, pairs)
    assert r.reflexive() and r.symmetric() and not r.transitive()
    assert r((1, 0), (0, 0)) and r((0, 0), (0, 1)) and not r((1, 0), (0, 1))


def test_example_2_asymptotic_equivalence():
    """f ≡ g, якщо (1−ε)f ≤ g ≤ (1+ε)f з деякого x₀. Симетрія потребує перерахувати ε:
    (1−ε)f ≤ g ⟹ f ≤ g/(1−ε) ≤ (1+2ε)g при ε ≤ 1/2. Приклад: x² + x ≡ x², але x² ≢ 2x²."""
    x = np.linspace(1e3, 1e6, 1000)
    f, g, h = x**2 + x, x**2, 2 * x**2
    for eps in (0.5, 0.1, 1e-2):
        assert 1 / (1 - eps) <= 1 + 2 * eps
        tail = x >= 2 / eps  # x₀ = 2/ε: тоді x/x² ≤ ε
        assert np.all(((1 - eps) * f <= g) & (g <= (1 + eps) * f) | ~tail)
        assert not np.all(((1 - eps) * g <= h) & (h <= (1 + eps) * g))


@given(st.integers(2, 12))
def test_example_3_mod_m_operations_are_well_defined(m):
    u = range(-2 * m, 2 * m)
    r = Relation.of(lambda p, q: (p - q) % m == 0, u)
    assert r.is_equivalence() and len(r.quotient()) == m
    # + і × узгоджені з ≡ (mod m) — тому ℤ/mℤ успадковує арифметику; на скінченному шматку ℤ
    # перевіряємо узгодженість, звівши результат назад у той самий шматок
    lo = -2 * m

    def wrap(v):
        return (v - lo) % (4 * m) + lo

    assert compatible(lambda a, b: wrap(a + b), r)
    assert compatible(lambda a, b: wrap(a * b), r)


def test_example_3_division_is_not_well_defined_mod_4():
    """Цілочисельне ділення навпіл не узгоджене з ≡ (mod 4): 0 ≡ 4, але 0 // 2 = 0 ≢ 2 = 4 // 2."""
    r = Relation.of(lambda p, q: (p - q) % 4 == 0, range(8))
    g = Map.of(lambda x: (x // 2) % 4, range(8), range(4))
    assert not respects(g, r)


# ── Фактогрупа: потрібна інваріантна підгрупа (с. 20) ─────────────────────────


S3 = groups.symmetric_group(3)
A3 = [p for p in S3 if groups.sign(p) == 1]
H = [groups.identity(3), (1, 0, 2)]  # {e, (0 1)} — не інваріантна


def _coset_relation(h):
    return Relation.of(lambda x, y: groups.mul(y, groups.inv(x)) in set(h), S3)


def test_normal_subgroup_gives_well_defined_product():
    assert groups.is_subgroup(A3) and groups.is_normal(A3, S3)
    r = _coset_relation(A3)
    assert r.is_equivalence() and len(r.quotient()) == 2
    assert compatible(groups.mul, r)
    assert {groups.right_coset(A3, x) for x in S3} == {groups.left_coset(A3, x) for x in S3}


def test_non_normal_subgroup_product_is_not_well_defined():
    assert groups.is_subgroup(H) and not groups.is_normal(H, S3)
    r = _coset_relation(H)
    assert r.is_equivalence()  # класи є (праві суміжні класи), але множення класів некоректне
    assert not compatible(groups.mul, r)
    assert {groups.right_coset(H, x) for x in S3} != {groups.left_coset(H, x) for x in S3}


# ── Фактопростір E/F і доповнення G (с. 20–21) ────────────────────────────────


@given(st.floats(-3, 3), st.floats(-3, 3), st.floats(0.1, 3), st.floats(-np.pi, np.pi))
def test_complement_is_a_model_of_quotient_space(x1, x2, t, alpha):
    """ℝ²/F, F = ℝv. Клас x визначає число ⟨x, n⟩ (n ⊥ v). Для G = ℝw, w ∉ F, відображення
    G → E/F, g ↦ ġ — лінійна бієкція: ⟨tw, n⟩ = t⟨w, n⟩ і ⟨w, n⟩ ≠ 0."""
    v = np.array([1.0, 0.4])
    n = np.array([-v[1], v[0]])
    w = np.array([np.cos(alpha), np.sin(alpha)])
    if abs(w @ n) < 1e-3:  # w ∈ F — не доповнення
        return
    x = np.array([x1, x2])
    # сюр'єктивність: представник класу x у G
    g = (x @ n) / (w @ n) * w
    assert math.isclose(g @ n, x @ n, abs_tol=1e-9)  # ġ = ẋ
    d = x - g
    assert math.isclose(d[0] * v[1] - d[1] * v[0], 0.0, abs_tol=1e-9)  # x − g ∈ F
    # ін'єктивність: різні точки G — різні класи
    assert not math.isclose((t * w) @ n, 0.0, abs_tol=1e-12)


# ── Union-find будує найменшу еквівалентність ────────────────────────────────


@given(relations())
def test_closure_is_smallest_equivalence_containing_r(r):
    c = equivalence_closure(r)
    assert c.is_equivalence() and r.pairs <= c.pairs
    # мінімальність: будь-яка еквівалентність ⊇ R містить замикання — досить перевірити, що кожна
    # пара замикання з'єднана ланцюжком пар R (у будь-який бік)
    uf = UnionFind(r.universe)
    for x, y in r.pairs:
        uf.union(x, y)
    assert all(uf.find(x) == uf.find(y) for x, y in c.pairs)


def test_float_equality_is_not_reflexive_on_nan():
    """IEEE 754: NaN ≠ NaN. `==` на float — не відношення еквівалентності."""
    nan = float("nan")
    assert nan != nan
    assert not np.isclose(0.0, 2e-8, atol=1e-8) and np.isclose(0.0, 1e-8, atol=1e-8)
    assert np.isclose(1e-8, 2e-8, atol=1e-8)  # 0 ≈ 1e-8 ≈ 2e-8, але 0 ≉ 2e-8 — не транзитивне
