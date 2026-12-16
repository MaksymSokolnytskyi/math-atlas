"""Вінберг, гл. 3 §2: корені й подільність на x − c (теорема 1), кількість коренів (теореми 2–3),
формули Вієта (приклади 1–2), формальна похідна (пропозиція 1), Тейлор (пропозиція 2), кратність
через похідні (теорема 4, наслідок, зауваження 3), приклад 3, задачі (Вільсон, кратність, стійкість)."""

from __future__ import annotations

import math
from fractions import Fraction

import numpy as np
import pytest
from hypothesis import given, settings
from hypothesis import strategies as st

from mathkit.core import polynomials as P

coef = st.integers(-5, 5)
poly = st.lists(coef, max_size=6).map(P.norm)
nonzero = poly.filter(bool)
PRIMES = st.sampled_from([2, 3, 5, 7, 11])
small_roots = st.lists(st.integers(-4, 4), min_size=1, max_size=6)


@settings(max_examples=200, deadline=None)
@given(poly, coef)
def test_theorem1_root_iff_divisible(f, c):
    _, r = P.divmod_poly(f, [-c, 1])
    assert (P.evaluate(f, c) == 0) == (not r)


@settings(max_examples=150, deadline=None)
@given(nonzero, PRIMES)
def test_theorem2_roots_at_most_degree(f, p):
    f = P.norm(f, p)
    if f:
        assert len(P.roots_fp(f, p)) <= P.deg(f)


def test_theorem2_needs_field():
    # над ℤ₈ многочлен x² − 1 степеня 2 має 4 корені: 1, 3, 5, 7
    assert [c for c in range(8) if (c * c - 1) % 8 == 0] == [1, 3, 5, 7]


@settings(max_examples=150, deadline=None)
@given(nonzero, PRIMES)
def test_theorem3_with_multiplicity(f, p):
    f = P.norm(f, p)
    if not f:
        return
    total = sum(P.multiplicity(f, c, p) for c in P.roots_fp(f, p))
    assert total <= P.deg(f)
    # рівність ⇔ f — добуток лінійних множників (перевіряємо діленням)
    g = f
    for c in P.roots_fp(f, p):
        for _ in range(P.multiplicity(f, c, p)):
            g, r = P.divmod_poly(g, [-c, 1], p)
            assert not r
    assert (total == P.deg(f)) == (P.deg(g) == 0)


@settings(max_examples=150, deadline=None)
@given(small_roots)
def test_vieta(roots):
    f = P.from_roots(roots)
    n = len(roots)
    desc = f[::-1]  # 1, a1, …, an
    assert desc[1:] == P.vieta_coefficients(roots)
    assert desc[n] == (-1) ** n * math.prod(roots)


def test_example1_fifth_roots_of_unity():
    eps = np.exp(2j * np.pi * np.arange(5) / 5)
    assert abs(eps.sum()) < 1e-12
    assert np.cos(2 * np.pi / 5) == pytest.approx((np.sqrt(5) - 1) / 4)
    assert np.cos(4 * np.pi / 5) == pytest.approx(-(np.sqrt(5) + 1) / 4)
    x = np.cos(2 * np.pi / 5)
    assert 4 * x**2 + 2 * x - 1 == pytest.approx(0, abs=1e-12)


def test_example2():
    assert P.from_roots([1, 1, 2, 3])[::-1] == [1, -7, 17, -17, 6]


@settings(max_examples=150, deadline=None)
@given(poly, poly, st.one_of(st.none(), PRIMES))
def test_prop1_derivation_rules(f, g, p):
    d = lambda h: P.derivative(h, p)  # noqa: E731
    assert d(P.add(f, g, p)) == P.add(d(f), d(g), p)
    assert d(P.mul(f, g, p)) == P.add(P.mul(d(f), g, p), P.mul(f, d(g), p), p)
    assert d([0, 1]) == [1]


@settings(max_examples=150, deadline=None)
@given(poly, coef)
def test_prop2_taylor(f, c):
    b = P.taylor_shift(f, c)
    dk = P.norm(f)
    for k, bk in enumerate(b):
        assert bk == Fraction(P.evaluate(dk, c)) / math.factorial(k)
        dk = P.derivative(dk)
    # зворотне: Σ b_k (x − c)^k = f
    back: list = []
    for k, bk in enumerate(b):
        back = P.add(back, P.scale(bk, P.power([-c, 1], k)))
    assert back == P.norm(f)


def test_example3():
    f = [-8, 4, -2, 7, -5, 1]  # x⁵ − 5x⁴ + 7x³ − 2x² + 4x − 8
    assert P.taylor_shift(f, 2) == [0, 0, 0, 7, 5, 1]
    assert P.multiplicity(f, 2) == 3
    d = f
    vals = []
    for _ in range(6):
        vals.append(P.evaluate(d, 2))
        d = P.derivative(d)
    assert vals == [0, 0, 0, 42, 120, 120]


@settings(max_examples=150, deadline=None)
@given(small_roots.filter(lambda r: len(r) >= 1), st.lists(coef, min_size=1, max_size=3))
def test_theorem4_multiplicity_via_derivatives(roots, extra):
    f = P.mul(P.from_roots(roots), P.norm(extra) or [1])
    c = roots[0]
    k = P.multiplicity(f, c)
    d = f
    for _ in range(k):
        assert P.evaluate(d, c) == 0
        d = P.derivative(d)
    assert P.evaluate(d, c) != 0
    if k >= 1:
        assert P.multiplicity(P.derivative(f), c) == k - 1  # наслідок


@pytest.mark.parametrize("p", [2, 3, 5, 7])
def test_remark3_char_p(p):
    f = P.monomial(p)
    assert P.multiplicity(f, 0, p) == p
    assert P.derivative(f, p) == []  # усі похідні нульові


# ── Задачі ──────────────────────────────────────────────────────────────────────


@pytest.mark.parametrize("p", [2, 3, 5, 7, 11, 13, 17])
def test_problem1_wilson(p):
    # x^{p−1} − 1 = Π_{c≠0} (x − c) над 𝔽ₚ; вільний член: −1 = (−1)^{p−1}(p−1)!
    f = P.norm([-1] + [0] * (p - 2) + [1], p)
    assert P.from_roots(range(1, p), p) == f
    assert math.factorial(p - 1) % p == p - 1


@pytest.mark.parametrize("n", [4, 6, 8, 9])
def test_wilson_fails_for_composite(n):
    # для складених n > 4 (n − 1)! ≡ 0, для n = 4 — 2; у жодному разі не −1
    assert math.factorial(n - 1) % n != n - 1


@pytest.mark.parametrize("n", range(2, 12))
def test_problem2_multiplicity_three(n):
    f = [0] * (2 * n + 1)
    f[2 * n] += 1
    f[n + 1] -= n
    f[n - 1] += n
    f[0] -= 1
    assert P.multiplicity(f, 1) == 3


@pytest.mark.parametrize("k", [1, 2, 3, 4, 6])
def test_problem3_multiple_roots_ill_conditioned(k):
    eps = 1e-12
    coeffs = np.poly(np.ones(k))  # (x − 1)^k, спадні степені
    coeffs[-1] -= eps * (-1) ** 0  # (x − 1)^k − ε
    roots = np.roots(coeffs)
    shift = np.abs(roots - 1).max()
    assert shift == pytest.approx(eps ** (1 / k), rel=0.5)
