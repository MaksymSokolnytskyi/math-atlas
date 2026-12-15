"""Вінберг, гл. 1 §1 — операції та ізоморфізми як тести.

Висновки — на випадкових даних (hypothesis), умови — контрприкладами: прибираємо умову, і висновок
ламається на конкретному свідку.
"""

from __future__ import annotations

import itertools
import math
from fractions import Fraction

import numpy as np
import pytest
from hypothesis import given
from hypothesis import strategies as st

from mathkit.core import groups
from mathkit.core import structures as S

reals = st.floats(-30, 30, allow_nan=False)
vec = st.tuples(st.integers(-50, 50), st.integers(-50, 50)).map(np.array)


# ── Операція: замкненість (с. 9–10) ────────────────────────────────────────


def test_negatives_not_closed_under_multiplication():
    """«На від'ємних числах множення не визначене»: (−1)(−2) = 2 ∉ ℝ_{<0}."""
    w = S.not_closed([-1, -2, -3], lambda a, b: a * b, member=lambda x: x < 0)
    assert w is not None and w[2] > 0


class QSqrt2:
    """Число p + q√2 з раціональними p, q; ірраціональне ⟺ q ≠ 0."""

    def __init__(self, p, q):
        self.p, self.q = Fraction(p), Fraction(q)

    def __add__(self, o):
        return QSqrt2(self.p + o.p, self.q + o.q)

    def __mul__(self, o):
        return QSqrt2(self.p * o.p + 2 * self.q * o.q, self.p * o.q + self.q * o.p)

    def __neg__(self):
        return QSqrt2(-self.p, -self.q)

    def irrational(self):
        return self.q != 0


def test_irrationals_not_closed():
    """Сума й добуток ірраціональних можуть бути раціональними (с. 10)."""
    r2 = QSqrt2(0, 1)
    assert r2.irrational() and (-r2).irrational()
    assert not (r2 + (-r2)).irrational()  # √2 + (−√2) = 0
    assert not (r2 * r2).irrational()  # √2 · √2 = 2
    w = S.not_closed([r2, -r2, QSqrt2(1, 1)], QSqrt2.__mul__, member=QSqrt2.irrational)
    assert w is not None


def test_magma_of_rejects_non_operation():
    with pytest.raises(ValueError):
        S.Magma.of(range(5), lambda a, b: a + b)  # 4 + 4 = 8 ∉ {0,…,4}


# ── Приклад 1: композиція ──────────────────────────────────────────────────


def test_composition_on_maps_is_associative_with_identity_not_commutative():
    m = S.maps_monoid(3)  # усі 27 відображень {0,1,2} → себе
    assert m.associative()  # композиція завжди асоціативна (an.01.02)
    assert m.identity() == (0, 1, 2)
    a, b = m.commutativity_witness()
    assert m(a, b) != m(b, a)


def test_motions_of_plane_do_not_commute():
    """Поворот на 90° і симетрія відносно осі x: fg і gf — симетрії відносно y = x і y = −x."""
    f = np.array([[0, -1], [1, 0]])
    g = np.array([[1, 0], [0, -1]])
    assert not np.array_equal(f @ g, g @ f)
    assert np.array_equal(f @ g, [[0, 1], [1, 0]])  # (x, y) ↦ (y, x)
    assert np.array_equal(g @ f, [[0, -1], [-1, 0]])  # (x, y) ↦ (−y, −x)


# ── Приклад 2: векторний добуток ────────────────────────────────────────────


def test_cross_product_not_associative_not_commutative():
    i, j, _ = np.eye(3)
    assert np.allclose(np.cross(np.cross(i, i), j), 0)
    assert np.allclose(np.cross(i, np.cross(i, j)), -j)
    assert np.allclose(np.cross(i, j), -np.cross(j, i))  # антикомутативність


@given(st.lists(st.floats(-5, 5, allow_nan=False), min_size=9, max_size=9))
def test_cross_product_jacobi(xs):
    """Замість асоціативності — тотожність Якобі (так з'явиться алгебра Лі, гл. 12)."""
    a, b, c = np.array(xs).reshape(3, 3)
    jac = np.cross(a, np.cross(b, c)) + np.cross(b, np.cross(c, a)) + np.cross(c, np.cross(a, b))
    assert np.allclose(jac, 0, atol=1e-9)


# ── «Число однакових цифр» (с. 11) ─────────────────────────────────────────


def test_digits_operation_commutative_but_nothing_else():
    d = S.Magma.of(range(16), S.digits_match)
    assert d.commutative()
    a, b, c = d.associativity_witness()
    assert d(d(a, b), c) != d(a, d(b, c))
    assert d.identity() is None


# ── Означення 1 і приклад 3 ────────────────────────────────────────────────


@given(reals, reals, st.sampled_from([2.0, math.e, 10.0, 0.5, 1.7]))
def test_exp_is_homomorphism_any_base(a, b, c):
    assert math.isclose(c ** (a + b), c**a * c**b, rel_tol=1e-9)


@given(st.floats(1e-6, 1e6), st.sampled_from([2.0, math.e, 10.0, 0.5]))
def test_exp_is_bijective_onto_positive(y, c):
    """Обернене — log_c: кожне y > 0 має прообраз, тож a ↦ cᵃ — бієкція ℝ → ℝ_{>0}."""
    assert math.isclose(c ** math.log(y, c), y, rel_tol=1e-9)


def test_base_one_is_not_isomorphism():
    """Умова c ≠ 1 потрібна: 1ᵃ ≡ 1 — гомоморфізм, але не бієкція."""
    assert {1.0**a for a in (-2.0, 0.0, 3.5)} == {1.0}


def test_nonnegative_reals_with_zero_not_isomorphic():
    """Вінбергове ℝ₊ містить 0; (ℝ₊, ·) має поглинальний елемент, а (ℝ, +) — ні.

    Скінченна модель тієї самої перешкоди: (ℤ/4, ·) має поглинальний 0, (ℤ/4, +) — ні.
    """
    add, mul = S.zmod_add(4), S.zmod_mul(4)
    assert mul.absorbing() == 0 and add.absorbing() is None
    assert not S.isomorphic(add, mul)


def test_many_isomorphisms_like_many_bases():
    """(ℤ/10, +) ≅ ((ℤ/11)ˣ, ·) рівно φ(10) = 4 способами: k ↦ gᵏ для первісних коренів g."""
    isos = S.isomorphisms(S.zmod_add(10), S.zmod_mul(11, units_only=True))
    assert sorted(f[1] for f in isos) == [2, 6, 7, 8]
    for f in isos:
        assert all(f[k] == pow(f[1], k, 11) for k in range(10))


def test_non_generator_is_not_isomorphism():
    """g = 4 має порядок 5 у (ℤ/11)ˣ: k ↦ 4ᵏ — гомоморфізм, але не ін'єкція."""
    f = {k: pow(4, k, 11) for k in range(10)}
    m, n = S.zmod_add(10), S.zmod_mul(11, units_only=True)
    assert S.is_homomorphism(f, m, n) and not S.is_bijection(f, m, n)


# ── Приклад 4: перенесення ─────────────────────────────────────────────────


@given(vec, vec, vec)
def test_translations_compose_to_sum(a, b, x):
    ta, tb = S.translation(a), S.translation(b)
    assert np.array_equal(ta(tb(x)), S.translation(a + b)(x))


@given(vec, vec)
def test_translation_map_injective(a, b):
    """t_a = t_b ⇒ a = t_a(0) = t_b(0) = b."""
    zero = np.zeros(2, dtype=int)
    if np.array_equal(S.translation(a)(zero), S.translation(b)(zero)):
        assert np.array_equal(a, b)


# ── Принцип перенесення (с. 12) ────────────────────────────────────────────


@st.composite
def magma_and_relabel(draw):
    n = draw(st.integers(1, 4))
    table = {(a, b): draw(st.integers(0, n - 1)) for a in range(n) for b in range(n)}
    perm = draw(st.permutations(range(n)))
    return S.Magma(tuple(range(n)), table), {k: f"x{perm[k]}" for k in range(n)}


@given(magma_and_relabel())
def test_transfer_principle(data):
    """Властивості, сформульовані лише через операцію, переносяться ізоморфізмом."""
    m, f = data
    n = m.transport(f)
    assert S.is_isomorphism(f, m, n)
    assert m.associative() == n.associative()
    assert m.commutative() == n.commutative()
    e = m.identity()
    assert (e is None) == (n.identity() is None)
    if e is not None:
        assert n.identity() == f[e]
    assert (m.inverses() is None) == (n.inverses() is None)


@given(magma_and_relabel())
def test_isomorphism_is_equivalence(data):
    """Тотожне — ізоморфізм; обернене до ізоморфізму — ізоморфізм; композиція — теж."""
    m, f = data
    n = m.transport(f)
    assert S.is_isomorphism({x: x for x in m.elements}, m, m)
    assert S.is_isomorphism(S.inverse(f), n, m)
    g = {y: ("y", y) for y in n.elements}
    k = n.transport(g)
    assert S.is_isomorphism(S.compose(g, f), m, k)


def test_isomorphism_search_matches_definition():
    z4 = S.zmod_add(4)
    for f in itertools.permutations(range(4)):
        fmap = dict(enumerate(f))
        assert S.is_isomorphism(fmap, z4, z4) == (fmap in S.automorphisms(z4))
    assert len(S.automorphisms(z4)) == 2  # k ↦ k, k ↦ −k


# ── Контрприклади на умови означення ізоморфізму ───────────────────────────


def test_hom_without_injectivity_loses_noncommutativity():
    """sgn: S₃ → {±1} зберігає операцію й сюр'єктивне, але не ін'єктивне.
    S₃ некомутативна, {±1} комутативна: «∃a,b: ab ≠ ba» не перенеслось."""
    s3 = S.Magma.of(groups.symmetric_group(3), groups.mul)
    pm = S.Magma.of([1, -1], lambda x, y: x * y)
    sgn = {p: groups.sign(p) for p in s3.elements}
    assert S.is_homomorphism(sgn, s3, pm)
    assert not s3.commutative() and pm.commutative()


def test_hom_without_surjectivity_loses_commutativity_of_target():
    """Вкладення A₃ ⊂ S₃ — ін'єктивний гомоморфізм: A₃ комутативна, S₃ — ні."""
    s3 = S.Magma.of(groups.symmetric_group(3), groups.mul)
    a3 = S.Magma.of([p for p in s3.elements if groups.sign(p) == 1], groups.mul)
    inc = {p: p for p in a3.elements}
    assert S.is_homomorphism(inc, a3, s3)
    assert a3.commutative() and not s3.commutative()


def test_bijection_without_hom_property_transfers_nothing():
    """ℤ/4 і група Клейна: є бієкції, але жодного ізоморфізму. «x∘x = e для всіх x»."""
    z4 = S.zmod_add(4)
    klein = S.Magma.of(
        [(0, 0), (0, 1), (1, 0), (1, 1)], lambda x, y: ((x[0] + y[0]) % 2, (x[1] + y[1]) % 2)
    )
    assert not S.isomorphic(z4, klein)
    assert all(klein(x, x) == klein.identity() for x in klein.elements)
    assert not all(z4(x, x) == z4.identity() for x in z4.elements)


def test_only_operation_statements_transfer():
    """(ℤ, +) ≅ (2ℤ, +) через x ↦ 2x, але «1 є елементом» — не твердження про операцію."""
    f = lambda x: 2 * x  # noqa: E731
    xs = range(-20, 21)
    assert all(f(a + b) == f(a) + f(b) for a in xs for b in xs)
    assert 1 in set(xs) and 1 not in {f(x) for x in xs}


# ── Застосування ───────────────────────────────────────────────────────────


def test_float_addition_not_associative():
    assert (0.1 + 0.2) + 0.3 != 0.1 + (0.2 + 0.3)


def test_log_domain_avoids_underflow():
    """log — ізоморфізм (ℝ_{>0}, ·) → (ℝ, +): добуток 400 ймовірностей 0.1 у float64 стає 0,
    а сума логарифмів — ні."""
    p = np.full(400, 0.1)
    assert np.prod(p) == 0.0
    assert math.isclose(np.sum(np.log(p)), 400 * math.log(0.1))


def test_average_is_not_an_operation_but_pairs_are():
    """AVG не асоціативна на числах; на парах (сума, кількість) додавання — асоціативне."""

    def avg(a, b):
        return (a + b) / 2

    assert avg(avg(0, 0), 3) != avg(0, avg(0, 3))
    pairs = [(1, 1), (5, 2), (7, 3)]

    def add(x, y):
        return (x[0] + y[0], x[1] + y[1])

    a, b, c = pairs
    assert add(add(a, b), c) == add(a, add(b, c))
