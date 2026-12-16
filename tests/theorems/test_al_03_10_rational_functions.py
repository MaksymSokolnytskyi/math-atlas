"""Вінберг, гл. 3 §10: поле відношень (еквівалентність, операції, поле), нескоротний вигляд
(пропозиція 1, наслідок), значення дробу, пропозиції 2–3, теорема 1 (простіші дроби), приклад 1
(формула (36) і Лагранж), приклад 2; задачі 1–4 Вінберга, інтеграл через розклад."""

from __future__ import annotations

import cmath
import math
from fractions import Fraction

import pytest
from hypothesis import assume, given, settings
from hypothesis import strategies as st
from scipy.integrate import quad

from mathkit.core import euclidean as E
from mathkit.core import polynomials as P
from mathkit.core import ratfunc as R

small = st.integers(-4, 4)
poly = st.lists(small, min_size=1, max_size=4).map(P.norm)
nzpoly = poly.filter(bool)
frac = st.tuples(poly, nzpoly)


@settings(max_examples=150, deadline=None)
@given(frac, frac, frac)
def test_equivalence_transitive_and_quot_field(a, b, c):
    # транзитивність через скорочення (цілісність); (a, b) ∼ (ac, bc)
    assert R.equivalent(a, (P.mul(a[0], c[1]), P.mul(a[1], c[1])))
    # поле: комутативність, асоціативність, дистрибутивність, обернений
    assert R.add(a, b) == R.add(b, a) and R.mul(a, b) == R.mul(b, a)
    assert R.add(R.add(a, b), c) == R.add(a, R.add(b, c))
    assert R.mul(R.mul(a, b), c) == R.mul(a, R.mul(b, c))
    assert R.mul(a, R.add(b, c)) == R.add(R.mul(a, b), R.mul(a, c))
    if a[0]:
        assert R.mul(a, R.inv(a)) == ([1], [1])
    assert R.add(a, R.neg(a)) == ([], [1])


@settings(max_examples=150, deadline=None)
@given(frac, nzpoly)
def test_proposition1_reduced_form(a, c):
    num, den = R.reduce(*a)
    if num:
        assert len(E.gcd(E.poly_ring(None), num, den)) == 1
    # будь-який вигляд = нескоротний × спільний множник
    big = (P.mul(a[0], c), P.mul(a[1], c))
    assert R.reduce(*big) == (num, den)
    if num:
        k, r = P.divmod_poly(P.norm([Fraction(x) for x in big[1]]), den)
        assert not r and P.mul(num, k) == P.norm([Fraction(x) for x in big[0]])


def test_quot_z_is_q():
    for a, b in ((6, 4), (-10, 15), (0, 7)):
        f = Fraction(a, b)
        assert math.gcd(f.numerator, f.denominator) == 1 and f.denominator > 0


@settings(max_examples=100, deadline=None)
@given(frac, frac, st.integers(-6, 6))
def test_values_respect_operations(a, b, c):
    a, b = R.reduce(*a), R.reduce(*b)
    assume(P.evaluate(a[1], c) != 0 and P.evaluate(b[1], c) != 0)
    s, m = R.add(a, b), R.mul(a, b)
    assert R.evaluate(s, c) == R.evaluate(a, c) + R.evaluate(b, c)
    assert R.evaluate(m, c) == R.evaluate(a, c) * R.evaluate(b, c)


@settings(max_examples=100, deadline=None)
@given(frac, frac)
def test_problem1_vinberg_functions_determine_fraction(a, b):
    a, b = R.reduce(*a), R.reduce(*b)
    pts = [c for c in range(-12, 13) if P.evaluate(a[1], c) != 0 and P.evaluate(b[1], c) != 0]
    agree = all(R.evaluate(a, c) == R.evaluate(b, c) for c in pts)
    # відрізняються ⇒ відрізняються вже на ≤ deg(a₀b₁ − a₁b₀) + 1 точках
    assert agree == R.equivalent(a, b)


@settings(max_examples=150, deadline=None)
@given(poly, nzpoly)
def test_proposition2_integer_part(f, g):
    q, (r, den) = R.integer_part(f, g)
    assert len(r) < len(den)
    assert R.add((q, [1]), (r, den)) == R.reduce(f, g)


def test_proposition2_uniqueness_polynomial_not_proper():
    # ненульовий многочлен не дорівнює правильному дробу
    assert not R.equivalent(([1, 1], [1]), ([1], [0, 0, 1]))


coprime_pair = st.tuples(nzpoly, nzpoly).filter(
    lambda t: len(t[0]) > 1 and len(t[1]) > 1 and len(E.gcd(E.poly_ring(None), t[0], t[1])) == 1
)


@settings(max_examples=100, deadline=None)
@given(coprime_pair, poly)
def test_proposition3_and_problem2_uniqueness(gs, f):
    g1, g2 = gs
    g = P.mul(g1, g2)
    f = P.divmod_poly(P.norm([Fraction(c) for c in f]), g)[1]  # правильний
    r1, r2 = R.split_coprime(f, g1, g2)
    assert len(r1) < len(g1) and len(r2) < len(g2)
    assert R.add((r1, g1), (r2, g2)) == R.reduce(f, g) if f else not r1 and not r2


@pytest.mark.parametrize(
    ("f", "factors"),
    [
        ([0, 1], [([1, 1], 1), ([1, 0, 1], 2)]),
        ([1, 2, 3], [([-1, 1], 3)]),
        ([5, 0, 1, 1], [([0, 1], 2), ([2, 0, 1], 1)]),
        ([1], [([-1, 1], 1), ([1, 1], 1), ([1, 0, 1], 1)]),
    ],
)
def test_theorem1_partial_fractions(f, factors):
    terms = R.partial_fractions(f, factors)
    g = [1]
    for q, k in factors:
        g = P.mul(g, P.power(q, k))
    assert R.sum_terms(terms) == R.reduce(f, g)
    for q, _j, r in terms:
        assert len(r) < len(P.norm([Fraction(c) for c in q]))  # простіший дріб: deg r < deg q


def test_example2():
    terms = R.partial_fractions([0, 1], [([1, 1], 1), ([1, 0, 1], 2)])
    got = {(tuple(q), j): tuple(r) for q, j, r in terms}
    F = Fraction
    assert got == {
        ((1, 1), 1): (F(-1, 4),),
        ((1, 0, 1), 1): (F(-1, 4), F(1, 4)),
        ((1, 0, 1), 2): (F(1, 2), F(1, 2)),
    }


@settings(max_examples=100, deadline=None)
@given(st.lists(st.integers(-6, 6), min_size=1, max_size=5, unique=True), st.data())
def test_example1_eq36_and_lagrange(roots, data):
    n = len(roots)
    f = data.draw(st.lists(small, min_size=1, max_size=n).map(P.norm))
    a = R.residues_simple(f, roots)
    acc = ([], [1])
    for ai, c in zip(a, roots, strict=True):
        acc = R.add(acc, ([ai], [-c, 1]))
    assert acc == R.reduce(f, P.from_roots(roots)) if f else all(x == 0 for x in a)
    # × g: формула Лагранжа
    vals = [P.evaluate(f, c) for c in roots]
    assert P.lagrange(roots, vals) == P.norm([Fraction(c) for c in f])


# ── Задачі ──────────────────────────────────────────────────────────────────────


@pytest.mark.parametrize("n", [2, 3, 4, 5, 6])
def test_problem3_one_over_xn_minus_1(n):
    eps = [cmath.exp(2j * math.pi * k / n) for k in range(n)]
    for x in (0.3 + 0.7j, 2.0, -1.5 + 0.2j):
        lhs = 1 / (x**n - 1)
        rhs = sum(e / (x - e) for e in eps) / n
        assert abs(lhs - rhs) < 1e-12
    # це (36): f = 1, g′(ε) = nε^{n−1} = n/ε
    res = R.residues_simple([1], eps)
    assert all(abs(r - e / n) < 1e-12 for r, e in zip(res, eps, strict=True))


@pytest.mark.parametrize("p", [2, 3, 5, 7, 11])
def test_problem4_over_fp(p):
    factors = [([(-a) % p, 1], 1) for a in range(p)]
    terms = R.partial_fractions([1], factors, p)
    assert all(r == [p - 1] for _, _, r in terms)  # коефіцієнт −1 при кожному 1/(x − a)
    g = P.norm([0, p - 1] + [0] * (p - 2) + [1], p)  # x^p − x
    assert R.sum_terms(terms, p) == R.reduce([1], g, p)


def test_problem_integral_example2():
    # ∫₀^∞ x/((x+1)(x²+1)²) dx = 1/4 через первісну з розкладу (arctg скорочуються)
    def F(x):
        return -0.25 * math.log(x + 1) + 0.125 * math.log(x * x + 1) + (x - 1) / (4 * (x * x + 1))

    val, _ = quad(lambda x: x / ((x + 1) * (x * x + 1) ** 2), 0, math.inf)
    assert val == pytest.approx(0.25, abs=1e-10)
    assert F(1e8) - F(0) == pytest.approx(0.25, abs=1e-7)
    h = 1e-6
    for x in (0.0, 0.5, 2.0, 10.0):
        assert (F(x + h) - F(x - h)) / (2 * h) == pytest.approx(
            x / ((x + 1) * (x * x + 1) ** 2), abs=1e-7
        )
