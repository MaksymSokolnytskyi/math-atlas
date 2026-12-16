"""Вінберг, гл. 3 §4: спряжені корені (теорема 1), розклад над ℝ (наслідок, приклади 1–2), корінь
многочлена непарного степеня, приклади 3–7, правило Декарта (теорема 2, леми 1–4), задачі
(задача 1 Вінберга, теорема Штурма, інерція симетричної матриці)."""

from __future__ import annotations

import itertools
from fractions import Fraction

import numpy as np
import pytest
from hypothesis import assume, given, settings
from hypothesis import strategies as st

from mathkit.core import polynomials as P

coef = st.integers(-6, 6)
rpoly = st.lists(coef, min_size=2, max_size=8).map(P.norm).filter(lambda f: len(f) >= 2)
int_roots = st.lists(st.integers(-5, 5), min_size=1, max_size=5)
quads = st.lists(st.tuples(st.integers(-3, 3), st.integers(1, 6)), max_size=2).map(
    lambda qs: [(p, q) for p, q in qs if p * p - 4 * q < 0]
)


def build(roots, qs):
    f = P.from_roots(roots)
    for p, q in qs:
        f = P.mul(f, [q, p, 1])
    return f


@settings(max_examples=150, deadline=None)
@given(rpoly)
def test_theorem1_conjugate_roots(f):
    roots = np.roots(np.asarray(f, float)[::-1])
    for r in roots:
        assert np.min(np.abs(roots - np.conj(r))) < 1e-5 * (1 + abs(r))


@settings(max_examples=150, deadline=None)
@given(int_roots, quads)
def test_corollary_real_factorization(roots, qs):
    f = build(roots, qs)
    # точне ділення на квадратні множники з від'ємним дискримінантом
    g = f
    for p, q in qs:
        g, r = P.divmod_poly(g, [q, p, 1])
        assert not r
    assert g == P.from_roots(roots)


def test_example1_x5_minus_1():
    _, real, qs = P.real_factorization([-1, 0, 0, 0, 0, 1])
    assert real == pytest.approx([1])
    s5 = np.sqrt(5)
    assert sorted(p for p, _ in qs) == pytest.approx(sorted([-(s5 - 1) / 2, (s5 + 1) / 2]))
    assert all(q == pytest.approx(1) for _, q in qs)


def test_example2_exact():
    f = [-8, 4, -2, 7, -5, 1]
    q, r = P.divmod_poly(f, P.from_roots([2, 2, 2]))
    assert not r and q == [1, 1, 1]


def test_remark1_numerics_split_multiple_root():
    # чисельно (x − 2)³ «розсипається»: np.roots повертає три різні корені біля 2
    _, real, qs = P.real_factorization([-8, 4, -2, 7, -5, 1])
    assert len(real) + 2 * len(qs) == 5
    assert len(set(np.round(np.roots([1, -6, 12, -8]), 12))) == 3


@settings(max_examples=100, deadline=None)
@given(rpoly.filter(lambda f: len(f) % 2 == 0))
def test_odd_degree_has_real_root(f):
    assert P.sturm_count(f) >= 1


def test_example3():
    f = [1, -4, 1, 0, 1]
    assert [P.evaluate(f, x) for x in (0, 1, 2)] == [1, -1, 13]
    assert P.sturm_count(f, 0, 1) == 1 and P.sturm_count(f, 1, 2) == 1  # приклад 4
    assert P.sturm_count(f) == 2


def test_example4_and_5():
    assert P.descartes_bound([1, -4, 1, 0, 1]) == 2
    f = [1, -1, 1]  # x² − x + 1
    assert P.descartes_bound(f) == 2 and P.sturm_count(f) == 0


def test_example6_bounds():
    f = [2, 0, -10, -5, 0, 1]  # x⁵ − 5x³ − 10x² + 2
    assert P.horner(f, 3) == ([6, 2, 4, 3, 1], 20)
    assert P.positive_upper_bound(f) == 3
    fb = P.reflect(f)
    assert fb == [-2, 0, 10, -5, 0, 1]
    assert P.taylor_shift(fb, 1) == [4, 10, 5, 5, 5, 1]
    assert P.positive_upper_bound(fb) == 1
    roots = [r.real for r in np.roots(f[::-1]) if abs(r.imag) < 1e-9]
    assert all(-1 < r < 3 for r in roots)


def test_example7_decimal_search():
    assert P.decimal_search([1, -4, 1, 0, 1], 1, 2, 2) == (Fraction(124, 100), Fraction(125, 100))


@settings(max_examples=200, deadline=None)
@given(int_roots, quads)
def test_theorem2_descartes(roots, qs):
    f = build(roots, qs)
    n_pos = sum(r > 0 for r in roots)
    big_l = P.descartes_bound(f)
    assert n_pos <= big_l
    assert (big_l - n_pos) % 2 == 0  # лема 1
    if not qs:  # усі корені дійсні — рівність
        assert n_pos == big_l


@settings(max_examples=200, deadline=None)
@given(rpoly)
def test_lemma3_derivative_fewer_changes(f):
    assert P.descartes_bound(P.derivative(f)) <= P.descartes_bound(f)


@settings(max_examples=200, deadline=None)
@given(rpoly)
def test_lemma4(f):
    assume(f[0] != 0)
    assert P.descartes_bound(f) + P.descartes_bound(P.reflect(f)) <= len(f) - 1


@settings(max_examples=100, deadline=None)
@given(int_roots)
def test_lemma2_rolle(roots):
    f = P.from_roots(roots)
    df = P.derivative(f)
    pos = sorted({r for r in roots if r > 0})
    n_f = sum(r > 0 for r in roots)
    # кратні корені f — корені f′ кратності на 1 меншої (теорема 4 §2) …
    n_df = sum(P.multiplicity(df, r) for r in pos)
    # … і між сусідніми різними коренями f є корінь f′ (Ролль)
    crit = [z.real for z in np.roots(df[::-1]) if abs(z.imag) < 1e-6] if len(df) > 1 else []
    for a, b in itertools.pairwise(pos):
        assert any(a + 1e-9 < c < b - 1e-9 for c in crit)
        n_df += 1
    if pos:
        assert n_f <= n_df + 1


# ── Задачі ──────────────────────────────────────────────────────────────────────


def test_problem1_one_negative_root():
    f = [2, 0, -10, -5, 0, 1]
    fb = P.reflect(f)
    dfb = P.derivative(fb)  # 5x⁴ − 15x² + 20x = 5x(x³ − 3x + 4)
    assert dfb == [0, 20, -15, 0, 5]
    assert P.sturm_count([4, -3, 0, 1], 0) == 0  # x³ − 3x + 4 > 0 при x > 0
    assert P.sturm_count(fb, 0) == 1
    assert sum(1 for r in np.roots(f[::-1]) if abs(r.imag) < 1e-9 and r.real < 0) == 1


@settings(max_examples=150, deadline=None)
@given(rpoly, st.integers(-4, 3), st.integers(1, 4))
def test_problem2_sturm(f, a, w):
    b = a + w
    assume(P.evaluate(f, a) != 0 and P.evaluate(f, b) != 0)
    roots = np.roots(np.asarray(f, float)[::-1])
    real = {round(r.real, 6) for r in roots if abs(r.imag) < 1e-7}
    assume(all(abs(r - a) > 1e-4 and abs(r - b) > 1e-4 for r in real))
    assume(len(real) == P.sturm_count(f))  # чисельно розрізнили всі різні корені
    assert P.sturm_count(f, a, b) == sum(a < r < b for r in real)


@pytest.mark.parametrize("seed", range(20))
def test_problem3_inertia(seed):
    rng = np.random.default_rng(seed)
    n = int(rng.integers(2, 7))
    m = rng.integers(-4, 5, size=(n, n))
    s = m + m.T
    char = np.round(np.poly(s)).astype(int)[::-1]  # det(xE − S), за зростанням
    eig = np.linalg.eigvalsh(s)
    assume_ok = np.min(np.abs(eig)) > 1e-6
    if not assume_ok:
        return
    assert P.descartes_bound(list(char)) == int((eig > 0).sum())
