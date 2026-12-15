"""Вінберг, гл. 1 §3 — кільця і поля: наслідки аксіом, одиниці, дільники нуля, підкільця, підполя."""

from __future__ import annotations

import itertools
import math
from fractions import Fraction

import numpy as np
import pytest
from hypothesis import given, settings
from hypothesis import strategies as st

from mathkit.core import rings as R
from mathkit.core.structures import Magma

RINGS = {
    "Z/6": R.zmod(6),
    "Z/7": R.zmod(7),
    "2Z/8": R.multiples_mod(2, 8),
    "2^{a,b,c}": R.boolean_ring("abc"),
    "GF4": R.gf4(),
    "Mat2(Z/2)": R.mat2(2),
    "Z/3[eps]": R.dual_mod(3),
    "F(2 pts, Z/3)": R.functions_ring(2, 3),
}


@pytest.mark.parametrize("name", RINGS)
def test_consequences_of_ring_axioms(name):
    """Наслідки 1)–3) с. 18: a0 = 0a = 0, a(−b) = (−a)b = −ab, a(b − c) = ab − ac."""
    k = RINGS[name]
    assert k.is_ring()
    z, A, M, neg = k.zero, k.add, k.mul, k.neg
    for a, b, c in itertools.product(k.elements, repeat=3):
        assert M(a, z) == z == M(z, a)
        assert M(a, neg(b)) == neg(M(a, b)) == M(neg(a), b)
        assert M(a, A(b, neg(c))) == A(M(a, b), neg(M(a, c)))


def test_classification_of_examples():
    assert RINGS["Z/7"].is_field() and not RINGS["Z/6"].is_field()
    assert RINGS["2Z/8"].one is None  # приклад 2: кільце без одиниці (аналог 2ℤ)
    assert not RINGS["Mat2(Z/2)"].commutative()
    assert RINGS["GF4"].is_field()
    assert RINGS["Z/3[eps]"].zero_divisors()  # ε · ε = 0


def test_zero_ring():
    """Зауваження 1 і 3: якщо 1 = 0, кільце складається з нуля; полем його не вважаємо."""
    zero = R.zmod(1)
    assert zero.one == zero.zero and len(zero) == 1 and not zero.is_field()


def test_unit_is_unique():
    for k in RINGS.values():
        ones = [e for e in k.elements if all(k.mul(e, a) == a == k.mul(a, e) for a in k.elements)]
        assert len(ones) <= 1


@settings(deadline=None, max_examples=40)
@given(st.integers(2, 30))
def test_field_has_no_zero_divisors_and_cancels(n):
    k = R.zmod(n)
    assert k.is_field() == (not k.zero_divisors()) == all(n % p for p in range(2, n))
    if k.is_field():
        for a, b, c in itertools.product(range(n), range(n), range(1, n)):
            if a * c % n == b * c % n:
                assert a == b


def test_cross_product_ring():
    """Приклад 4: антикомутативність і тотожність Якобі; не асоціативне."""
    rng = np.random.default_rng(0)
    a, b, c = rng.standard_normal((3, 3))
    assert np.allclose(np.cross(a, b), -np.cross(b, a))
    assert np.allclose(R.jacobi_sum(a, b, c), 0)
    e1, e2 = np.eye(3)[:2]
    assert not np.allclose(np.cross(np.cross(e1, e1), e2), np.cross(e1, np.cross(e1, e2)))


def test_vinberg_problem_1_boolean_ring():
    """2^X — комутативне асоціативне кільце з одиницею X."""
    k = R.boolean_ring("abc")
    assert k.is_ring() and k.commutative() and k.associative()
    assert k.one == frozenset("abc") and k.zero == frozenset()


def test_vinberg_problem_3_finite_subsets():
    """Скінченні частини — підкільце; на скінченній моделі — частини, що не містять 'c'."""
    k = R.boolean_ring("abc")
    sub = [s for s in k.elements if "c" not in s]
    assert k.is_subring(sub) and not k.is_subfield(sub)


def test_vinberg_problem_2_two_element_field():
    assert R.zmod(2).is_field()


def test_vinberg_problem_4_subfield_criterion():
    """L — підполе ⇔ замкнене щодо віднімання й ділення і містить 0, 1 (на GF4 перебором)."""
    k = R.gf4()
    for r in range(1, 5):
        for s in itertools.combinations(k.elements, r):
            s = set(s)
            crit = (
                k.zero in s and k.one in s
                and all(k.add(a, k.neg(b)) in s for a in s for b in s)
                and all(k.mul(a, k.inverse(b)) in s for a in s for b in s if b != k.zero)
            )  # fmt: skip
            assert crit == k.is_subfield(s)


def test_vinberg_problem_5_q_has_no_subfields():
    """Підполе ℚ містить 1, тож ℤ, тож p/q: на «вікні» перевіряємо, що p/q виводиться з 1."""
    one = Fraction(1)
    for p in range(-6, 7):
        for q in range(1, 7):
            n = sum([one] * abs(p)) * (1 if p >= 0 else -1)
            d = sum([one] * q)
            assert n / d == Fraction(p, q)


# ── задача 1: ℤ/n — оборотні й дільники нуля ─────────────────────────────────


@given(st.integers(2, 80))
def test_problem_units_or_zero_divisors(n):
    """Скінченне комутативне кільце з одиницею: ненульовий елемент — оборотний або дільник нуля."""
    units, zd = R.zmod_units(n), R.zmod_zero_divisors(n)
    assert len(units) == sum(math.gcd(a, n) == 1 for a in range(1, n))
    assert sorted(units + zd) == list(range(1, n))
    assert not set(units) & set(zd)


def test_problem_z12():
    k = R.zmod(12)
    assert sorted(k.units()) == [1, 5, 7, 11]
    assert sorted(k.zero_divisors()) == [2, 3, 4, 6, 8, 9, 10]


def test_finite_domain_is_field():
    for name, k in RINGS.items():
        if k.is_domain():
            assert k.is_field(), name


# ── задача 2: булеві кільця ──────────────────────────────────────────────────


def test_problem_boolean():
    k = R.boolean_ring("abc")
    z = k.zero
    assert all(k.add(a, a) == z for a in k.elements)  # 2a = 0
    assert k.idempotents() == list(k.elements)
    assert k.units() == [frozenset("abc")]
    assert len(k.zero_divisors()) == 6


# ── задача 3: кільця з 4 елементів ───────────────────────────────────────────


def test_problem_four_elements():
    z2z2 = R.FiniteRing.of(
        list(itertools.product(range(2), repeat=2)),
        lambda p, q: ((p[0] + q[0]) % 2, (p[1] + q[1]) % 2),
        lambda p, q: (p[0] * q[0], p[1] * q[1]),
    )
    assert R.gf4().is_field()
    assert not R.zmod(4).is_field() and R.zmod(4).zero_divisors() == [2]
    assert not z2z2.is_field() and not R.dual_mod(2).is_field()
    # GF4: 1 + 1 = 0, а в ℤ/4 — ні; мультиплікативна група циклічна порядку 3
    g = R.gf4()
    assert g.add((1, 0), (1, 0)) == (0, 0)
    t = (0, 1)
    assert g.mul(t, t) == (1, 1) and g.mul(g.mul(t, t), t) == (1, 0)


# ── задача 4: ℤ/360 ──────────────────────────────────────────────────────────


def test_problem_z360():
    n = 360
    idem = R.zmod_idempotents(n)
    assert len(idem) == 8 == 2 ** len(R.prime_factors(n))
    assert sorted(R.crt_idempotents(n).values()) == idem
    assert idem == [0, 1, 81, 136, 145, 216, 225, 280]
    assert R.zmod_nilpotents(n) == [a for a in range(n) if pow(a, 3, n) == 0]
    assert len(R.zmod_nilpotents(n)) == 12
    assert len(R.zmod_units(n)) == 96 and len(R.zmod_zero_divisors(n)) == 263


# ── задача 5: ℤ[√2] і ℚ(√2) ──────────────────────────────────────────────────


def test_problem_zsqrt2():
    assert R.zsqrt2_mul((3, 2), (3, -2)) == (1, 0)
    assert R.zsqrt2_mul((1, 1), (-1, 1)) == (1, 0)
    us = R.zsqrt2_units(6)
    assert len(set(us)) == 13 and all(abs(R.zsqrt2_norm(u)) == 1 for u in us)
    assert R.qsqrt2_inverse(Fraction(1), Fraction(3)) == (Fraction(-1, 17), Fraction(3, 17))


def test_zsqrt2_unit_iff_norm_pm1():
    for a in range(-30, 31):
        for b in range(-30, 31):
            n = R.zsqrt2_norm((a, b))
            if abs(n) == 1:
                inv = (a * n, -b * n)
                assert R.zsqrt2_mul((a, b), inv) == (1, 0)


# ── задача 6: матриці 2×2 над 𝔽₂ ──────────────────────────────────────────────


def test_problem_mat2():
    k = R.mat2(2)
    assert len(k) == 16 and not k.commutative() and k.associative()
    assert len(k.units()) == 6
    assert len(k.nilpotents()) == 4
    assert len(k.idempotents()) == 8
    assert len(k.zero_divisors()) == 9


# ── застосування ─────────────────────────────────────────────────────────────


def test_dual_numbers_derivative():
    """f(a + ε) = f(a) + f'(a)ε: forward-mode AD для многочлена x³ + 2x − 5."""
    coeffs = [-5, 2, 0, 1]
    for a in range(-10, 11):
        val, der = R.dual_poly(coeffs, (a, 1))
        assert val == a**3 + 2 * a - 5 and der == 3 * a * a + 2


def test_float_is_not_a_ring():
    rates = R.float_failure_rates(20000, np.random.default_rng(1))
    assert all(v > 0.01 for v in rates.values())


def test_distributivity_saves_work():
    f, g = np.arange(1.0, 11), np.arange(1.0, 21)
    (s1, c1), (s2, c2) = R.sum_of_products_naive(f, g), R.sum_of_products_factored(f, g)
    assert s1 == s2 and c1 == 399 and c2 == 29


def test_magma_reuse():
    assert isinstance(R.zmod(5).mul, Magma)
