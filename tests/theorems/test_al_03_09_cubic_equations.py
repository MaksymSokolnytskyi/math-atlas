"""Вінберг, гл. 3 §9: дискримінант (24)–(25), випадки знаків для степенів 2 і 3, неповний многочлен,
(28), зауваження 3, приклад 1, h₁, h₂ і (30)–(32), формула Кардано, зауваження 4, приклад 2;
задачі: sgn D = (−1)^t, тригонометрична формула, D(квартики) = D(резольвенти)."""

from __future__ import annotations

import cmath
import itertools
from fractions import Fraction

import numpy as np
import pytest
from hypothesis import assume, given, settings
from hypothesis import strategies as st

from mathkit.core import euclidean as E
from mathkit.core import mvpoly as M
from mathkit.core import polynomials as P

ints = st.integers(-6, 6)
roots_st = st.lists(ints, min_size=2, max_size=5)


@settings(max_examples=150, deadline=None)
@given(roots_st, st.integers(1, 3))
def test_eq24_eq25_definition_vs_resultant(roots, a0):
    f = P.scale(a0, P.from_roots(roots))
    assert P.discriminant(f) == P.discriminant_from_roots(roots, a0)


@settings(max_examples=150, deadline=None)
@given(st.lists(ints, min_size=3, max_size=6).filter(lambda f: f[-1] != 0))
def test_remark1_integer_and_multiple_roots(f):
    D = P.discriminant(f)
    assert Fraction(D).denominator == 1  # зауваження 1: Δ з цілими коефіцієнтами
    # кратний корінь ⇔ (f, f′) ≠ const ⇔ D = 0
    has_multiple = len(E.gcd(E.poly_ring(None), f, P.derivative(f))) > 1
    assert (D == 0) == has_multiple


def test_quadratic_cases():
    assert P.discriminant([-2, -1, 1]) > 0  # 2, −1
    assert P.discriminant([1, -2, 1]) == 0
    assert P.discriminant([1, 0, 1]) < 0
    a0, c1, c2 = 3, Fraction(1, 2), Fraction(-2)
    f = P.scale(a0, P.from_roots([c1, c2]))
    assert f[1] ** 2 - 4 * f[2] * f[0] == a0**2 * (c1 - c2) ** 2


@pytest.mark.parametrize(
    ("roots", "sign"),
    [([1, 2, 3], 1), ([1, 2, 2], 0), ([1, 1j, -1j], -1), ([0, 1 + 2j, 1 - 2j], -1)],
)
def test_cubic_cases(roots, sign):
    D = P.discriminant_from_roots(roots)
    assert np.sign(complex(D).real) == sign and abs(complex(D).imag) < 1e-9


@settings(max_examples=100, deadline=None)
@given(st.lists(ints, min_size=3, max_size=3), st.integers(1, 3))
def test_eq28_and_remark3(roots, a0):
    f = P.scale(a0, P.from_roots(roots))
    a3, a2, a1, a0_ = f
    assert P.cubic_discriminant(a0_, a1, a2, a3) == P.discriminant(f)
    psi = P.depress(f)
    assert psi[2] == 0 and psi[3] == 1
    p, q = psi[1], psi[0]
    assert -4 * p**3 - 27 * q**2 == P.discriminant(psi) == Fraction(P.discriminant(f), a0**4)


def test_example1():
    phi = [Fraction("3.9"), Fraction("-4.3"), Fraction("-0.3"), 1]
    psi = P.depress(phi)
    assert psi == [Fraction("3.468"), Fraction("-4.33"), 0, 1]
    D = -4 * psi[1] ** 3 - 27 * psi[0] ** 2
    assert D == Fraction("0.0013") and P.discriminant(phi) == D
    assert P.sturm_count(phi) == 3


@settings(max_examples=100, deadline=None)
@given(st.lists(ints, min_size=3, max_size=3))
def test_h1_h2_symmetric_functions(xs):
    w = cmath.exp(2j * cmath.pi / 3)
    x1, x2, x3 = xs
    h1 = x1 + w * x2 + w**2 * x3
    h2 = x1 + w**2 * x2 + w * x3
    s1, s2, s3 = sum(xs), x1 * x2 + x1 * x3 + x2 * x3, x1 * x2 * x3
    assert abs(h1 * h2 - (s1**2 - 3 * s2)) < 1e-9
    assert abs(h1**3 + h2**3 - (2 * s1**3 - 9 * s1 * s2 + 27 * s3)) < 1e-7
    # перестановка x₁ ↔ x₂: h₁ ↦ ωh₂, h₂ ↦ ω⁻¹h₁
    h1s = x2 + w * x1 + w**2 * x3
    assert abs(h1s - w * h2) < 1e-9


@settings(max_examples=200, deadline=None)
@given(st.floats(-10, 10), st.floats(-10, 10))
def test_cardano(p, q):
    rs = P.cardano(p, q)
    scale = 1 + abs(p) + abs(q)
    for c in rs:
        assert abs(c**3 + p * c + q) < 1e-7 * scale**2
    ref = list(np.roots([1, 0, p, q]))
    for c in rs:
        j = min(range(len(ref)), key=lambda i: abs(ref[i] - c))
        assert abs(ref.pop(j) - c) < 1e-4 * scale


@settings(max_examples=100, deadline=None)
@given(st.lists(st.integers(-5, 5), min_size=3, max_size=3, unique=True))
def test_remark4_casus_irreducibilis(r):
    shift = Fraction(sum(r), 3)
    roots = [x - shift for x in r]  # σ₁ = 0, три різні дійсні корені
    f = P.from_roots(roots)
    p, q = f[1], f[0]
    assert -4 * p**3 - 27 * q**2 > 0
    assert p**3 / 27 + q**2 / 4 < 0  # під квадратним коренем — від'ємне число


def test_example2():
    rs = sorted(c.real for c in P.cardano(-4.33, 3.468))
    assert rs == pytest.approx([-2.40278, 1.2, 1.20278], abs=1e-5)
    assert sorted(P.viete_trig(-4.33, 3.468)) == pytest.approx(rs, abs=1e-9)


# ── Задачі ──────────────────────────────────────────────────────────────────────


@settings(max_examples=150, deadline=None)
@given(st.lists(st.integers(-5, 5), min_size=2, max_size=7).filter(lambda f: f[-1] != 0))
def test_problem1_sign_of_discriminant(f):
    D = P.discriminant(f)
    assume(D != 0)
    t = P.real_root_pairs(f)
    assert np.sign(float(D)) == (-1) ** t


@settings(max_examples=150, deadline=None)
@given(st.floats(-10, -0.1), st.floats(-1, 1))
def test_problem2_viete_trig(p, frac):
    qmax = 2 * (-p / 3) ** 1.5
    q = frac * qmax * 0.999
    rs = P.viete_trig(p, q)
    for c in rs:
        assert abs(c**3 + p * c + q) < 1e-8 * (1 + abs(p)) ** 2
    assert len({round(c, 6) for c in rs}) == 3 or abs(frac) > 0.99


@settings(max_examples=100, deadline=None)
@given(st.lists(st.integers(-4, 4), min_size=3, max_size=3))
def test_problem3_quartic_disc_equals_resolvent_disc(c3):
    c = [Fraction(v) for v in c3]
    c.append(-sum(c))
    f = P.from_roots(c)
    p, q, r = f[2], f[1], f[0]
    assert P.discriminant(f) == P.discriminant(M.cubic_resolvent(p, q, r))
    d = [c[0] * c[1] + c[2] * c[3], c[0] * c[2] + c[1] * c[3], c[0] * c[3] + c[1] * c[2]]
    assert d[0] - d[1] == (c[0] - c[3]) * (c[1] - c[2])
    assert d[0] - d[2] == (c[0] - c[2]) * (c[1] - c[3])
    assert d[1] - d[2] == (c[0] - c[1]) * (c[2] - c[3])


def test_problem3_known_quartic_formula():
    for p, q, r in itertools.product(range(-3, 4), repeat=3):
        D = (
            16 * p**4 * r
            - 4 * p**3 * q**2
            - 128 * p**2 * r**2
            + 144 * p * q**2 * r
            - 27 * q**4
            + 256 * r**3
        )
        assert P.discriminant([r, q, p, 0, 1]) == D
