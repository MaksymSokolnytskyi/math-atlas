"""Вінберг, гл. 3 §6: раціональні корені (теорема 1, наслідок, приклад 1), лема Гаусса (теорема 2,
наслідок), редукція за модулем p, незвідність многочлена ділення кола (приклад 2), метод Кронекера;
задачі: критерій Ейзенштейна, x⁴ + 1 (звідний за кожним модулем, незвідний над ℚ), x⁴ + 4."""

from __future__ import annotations

import math  # noqa: F401
from fractions import Fraction

import pytest
from hypothesis import assume, given, settings
from hypothesis import strategies as st

from mathkit.core import euclidean as E
from mathkit.core import polynomials as P

zpoly = (
    st.lists(st.integers(-6, 6), min_size=2, max_size=6).map(P.norm).filter(lambda f: len(f) >= 2)
)
fracs = st.builds(Fraction, st.integers(-6, 6), st.integers(1, 6))
PRIMES = [p for p in range(2, 40) if len(E.factor_int(p)) == 1]


@settings(max_examples=200, deadline=None)
@given(st.lists(fracs, min_size=1, max_size=4), st.lists(st.integers(-3, 3), max_size=3))
def test_theorem1_rational_roots(roots, extra):
    f = P.from_roots(roots)
    if extra:
        f = P.mul(f, P.norm([*extra, 1]))
    fi = P.primitive_part(f)
    found = set(P.rational_roots(fi))
    assert set(roots) <= found
    for r in found:
        assert P.evaluate(fi, r) == 0
        u, v = r.numerator, r.denominator
        if u:
            k = next(i for i, c in enumerate(fi) if c)
            assert fi[k] % u == 0  # u | вільний член (після винесення x^k)
        assert fi[-1] % v == 0  # v | старший


@settings(max_examples=150, deadline=None)
@given(zpoly)
def test_corollary_monic_integer_roots(f):
    f = [*f[:-1], 1]
    assert all(r.denominator == 1 for r in P.rational_roots(f))


def test_example1():
    f = [-3, -2, 4, -7, 2]  # 2x⁴ − 7x³ + 4x² − 2x − 3
    cands = P.rational_root_candidates(f)
    assert {abs(c) for c in cands} == {Fraction(1, 2), Fraction(1), Fraction(3, 2), Fraction(3)}
    assert P.rational_roots(f) == [Fraction(-1, 2), Fraction(3)]


@settings(max_examples=200, deadline=None)
@given(zpoly, zpoly, st.sampled_from(PRIMES))
def test_reduction_is_homomorphism(f, g, p):
    assert P.reduce_mod(P.mul(f, g), p) == P.mul(P.reduce_mod(f, p), P.reduce_mod(g, p), p)
    assert P.reduce_mod(P.add(f, g), p) == P.add(P.reduce_mod(f, p), P.reduce_mod(g, p), p)


@settings(max_examples=200, deadline=None)
@given(zpoly, zpoly)
def test_gauss_content_multiplicative(f, g):
    # еквівалент леми Гаусса: добуток примітивних — примітивний
    assert abs(P.content(P.mul(f, g))) == abs(P.content(f)) * abs(P.content(g))


@settings(max_examples=200, deadline=None)
@given(zpoly, zpoly, st.integers(1, 12), st.integers(1, 12))
def test_theorem2_gauss_lemma(g, h, a, b):
    # f = g·h ∈ ℤ[x], але подамо множники «незручно»: (a/b)·g і (b/a)·h
    f = P.mul(g, h)
    g2 = [Fraction(a, b) * c for c in g]
    h2 = [Fraction(b, a) * c for c in h]
    gi, hi = P.gauss_rescale(g2, h2)
    assert all(isinstance(c, int) for c in gi + hi)
    assert P.mul(gi, hi) == [int(c) for c in f]


@pytest.mark.parametrize("p", [2, 3, 5, 7, 11, 13])
def test_example2_cyclotomic_irreducible(p):
    f = P.cyclotomic_prime(p)
    assert P.reduce_mod(f, p) == P.power([-1, 1], p - 1, p)  # [f]ₚ = (x − 1)^{p−1}
    assert P.evaluate(f, 1) == p  # f(1) = p не ділиться на p²
    assert P.is_eisenstein(P.shift(f, 1), p)
    if p <= 7:
        assert P.kronecker_factor(f) is None


@pytest.mark.parametrize(
    ("f", "factor"),
    [([4, 0, 0, 0, 1], [2, -2, 1]), ([1, 0, 1, 0, 1], [1, -1, 1]), ([-6, 11, -6, 1], [-1, 1])],
)
def test_kronecker_finds_factors(f, factor):
    g = P.kronecker_factor(f)
    assert g is not None
    assert not P.divmod_poly(f, g)[1]
    assert P.divmod_poly(f, factor)[1] == []


@settings(max_examples=40, deadline=None)
@given(
    st.lists(st.integers(-3, 3), min_size=2, max_size=3).map(P.norm).filter(lambda f: len(f) >= 2),
    st.lists(st.integers(-3, 3), min_size=2, max_size=3).map(P.norm).filter(lambda f: len(f) >= 2),
)
def test_kronecker_on_products(g, h):
    f = P.mul(g, h)
    assume(len(f) <= 5 and f[0] != 0)
    assert P.kronecker_factor(f) is not None


# ── Задачі ──────────────────────────────────────────────────────────────────────


@pytest.mark.parametrize(
    ("f", "p"), [([2, 0, 0, 0, 0, 1], 2), ([3, 6, 0, 1], 3), ([10, 5, 0, 0, 1], 5), ([-2, 0, 1], 2)]
)
def test_problem1_eisenstein(f, p):
    assert P.is_eisenstein(f, p)
    if len(f) <= 6:
        assert P.kronecker_factor(f) is None


def test_problem1_eisenstein_conditions_needed():
    assert not P.is_eisenstein([4, 0, 1], 2)  # p² | вільного: x² + 4 — незвідний, але не Ейзенштейн
    assert not P.is_eisenstein([-4, 0, 1], 2) and P.kronecker_factor([-4, 0, 1]) == [-2, 1]


@pytest.mark.parametrize("p", PRIMES)
def test_problem2_x4_plus_1_reducible_mod_every_p(p):
    factors = E.factor_poly_fp([1, 0, 0, 0, 1], p)
    assert len(factors) >= 2


def test_problem2_x4_plus_1_irreducible_over_q():
    f = [1, 0, 0, 0, 1]
    assert P.kronecker_factor(f) is None
    assert P.is_eisenstein(P.shift(f, 1), 2)  # (x + 1)⁴ + 1 = x⁴ + 4x³ + 6x² + 4x + 2


def test_problem2_reduction_criterion():
    # [f]ₚ незвідний і deg збережено ⇒ f незвідний над ℚ: x³ + x + 1 над 𝔽₂
    f = [1, 1, 0, 1]
    assert E.factor_poly_fp(f, 2) == [[1, 1, 0, 1]]
    assert P.kronecker_factor(f) is None


def test_problem3_sophie_germain():
    # x⁴ + 4 = (x² + 2x + 2)(x² − 2x + 2), і загалом a⁴ + 4b⁴ — складене при a, b ≥ 1 (крім 1 + 4)
    assert P.mul([2, 2, 1], [2, -2, 1]) == [4, 0, 0, 0, 1]
    for a in range(1, 30):
        for b in range(1, 6):
            n = a**4 + 4 * b**4
            if n > 5:
                d = a * a + 2 * b * b - 2 * a * b
                assert 1 < d < n and n % d == 0
