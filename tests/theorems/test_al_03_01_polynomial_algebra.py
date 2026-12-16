"""Вінберг, гл. 3 §1: K[x] — степінь (1)–(2), відсутність дільників нуля й оборотні, K[[x]],
значення як гомоморфізм, теорема 1 (нескінченне поле) і контрприклад над 𝔽ₚ, задача 1
(інтерполяція), теорема 2 (ділення з остачею), Безу, Горнер (приклад 1), задачі параграфа."""

from __future__ import annotations

import itertools
from fractions import Fraction

import pytest
from hypothesis import given, settings
from hypothesis import strategies as st

from mathkit.core import polynomials as P

coef = st.integers(-5, 5)
poly = st.lists(coef, max_size=6).map(P.norm)
nonzero = poly.filter(bool)
PRIMES = st.sampled_from([2, 3, 5, 7])
FIELDS = st.one_of(st.none(), PRIMES)


# ── Степінь, дільники нуля, оборотні ───────────────────────────────────────────


@settings(max_examples=200, deadline=None)
@given(poly, poly, FIELDS)
def test_degree_rules(f, g, p):
    f, g = P.norm(f, p), P.norm(g, p)
    assert P.deg(P.add(f, g, p)) <= max(P.deg(f), P.deg(g))
    assert P.deg(P.mul(f, g, p)) == P.deg(f) + P.deg(g)


def test_degree_sum_can_drop():
    assert P.deg(P.add([1, 2, 3], [0, 0, -3])) == 1


def test_remark3_zero_divisors_in_z4():
    # над ℤ₄ (не поле): (2x)(2x) = 4x² = 0 — формула (2) і відсутність дільників нуля ламаються
    f = [0, 2]
    prod = [sum(f[i] * f[k - i] for i in range(k + 1) if i < 2 and k - i < 2) % 4 for k in range(3)]
    assert prod == [0, 0, 0]
    # і 1 + 2x оборотний: (1 + 2x)² = 1 + 4x + 4x² = 1
    u = [1, 2]
    sq = [sum(u[i] * u[k - i] for i in range(k + 1) if i < 2 and k - i < 2) % 4 for k in range(3)]
    assert sq == [1, 0, 0]


@settings(max_examples=100, deadline=None)
@given(nonzero, nonzero)
def test_units_are_constants(f, g):
    if P.mul(f, g) == [1]:
        assert P.deg(f) == P.deg(g) == 0


def test_algebra_axioms_on_basis():
    # e_k e_l = e_{k+l}: комутативність і асоціативність
    for k, m, n in itertools.product(range(4), repeat=3):
        a, b, c = P.monomial(k), P.monomial(m), P.monomial(n)
        assert P.mul(a, b) == P.mul(b, a) == P.monomial(k + m)
        assert P.mul(P.mul(a, b), c) == P.mul(a, P.mul(b, c))


# ── K[[x]] (зауваження 4) ──────────────────────────────────────────────────────


@settings(max_examples=100, deadline=None)
@given(st.lists(coef, min_size=8, max_size=8), st.lists(coef, min_size=8, max_size=8))
def test_power_series_no_zero_divisors(a, b):
    # порядок добутку = сума порядків (дивимось на перший ненульовий коефіцієнт)
    if P.order(a) + P.order(b) < 8:
        assert P.order(P.series_mul(a, b, 8)) == P.order(a) + P.order(b)


@settings(max_examples=100, deadline=None)
@given(st.lists(coef, min_size=1, max_size=6).filter(lambda a: a[0] != 0), FIELDS)
def test_power_series_units(a, p):
    if p is not None and a[0] % p == 0:
        return
    inv = P.series_inverse(a, 10, p)
    one = P.series_mul(a, inv, 10, p)
    assert one == [1] + [0] * 9


def test_geometric_series():
    assert P.series_inverse([1, -1], 6) == [1] * 6


# ── Значення многочлена, теорема 1 ─────────────────────────────────────────────


@settings(max_examples=150, deadline=None)
@given(poly, poly, coef, FIELDS)
def test_evaluation_is_homomorphism(f, g, c, p):
    ev = lambda h: P.evaluate(h, c, p)  # noqa: E731
    from mathkit.core import gauss as G

    assert ev(P.add(f, g, p)) == G._norm(ev(f) + ev(g), p)
    assert ev(P.mul(f, g, p)) == G._norm(ev(f) * ev(g), p)


@pytest.mark.parametrize("p", [2, 3, 5])
def test_theorem1_fails_over_finite_field(p):
    # x і x^p задають одну функцію на 𝔽ₚ (мала теорема Ферма), хоча многочлени різні
    assert P.function_table(P.monomial(1), p) == P.function_table(P.monomial(p), p)
    assert P.monomial(1) != P.monomial(p)


@pytest.mark.parametrize("p", [2, 3])
def test_remark5_degree_below_field_size(p):
    # многочлени степеня < p ↔ усі функції 𝔽ₚ → 𝔽ₚ (біекція): p^p штук
    tables = {P.function_table(f, p) for f in P.polys_of_degree_below(p, p)}
    assert len(tables) == p**p


@settings(max_examples=60, deadline=None)
@given(nonzero)
def test_theorem1_infinite_field(f):
    # ненульовий многочлен степеня n не може мати n + 1 нулів у ℚ — значить, і не нуль як функція
    vals = [P.evaluate(f, c) for c in range(len(f) + 1)]
    assert any(v != 0 for v in vals)


# ── Задача 1: інтерполяція ────────────────────────────────────────────────────


@settings(max_examples=100, deadline=None)
@given(st.lists(st.integers(-8, 8), min_size=1, max_size=6, unique=True), st.data(), FIELDS)
def test_problem1_interpolation(xs, data, p):
    if p is not None:
        xs = list(dict.fromkeys(x % p for x in xs))
    ys = data.draw(st.lists(coef, min_size=len(xs), max_size=len(xs)))
    f = P.lagrange(xs, ys, p)
    from mathkit.core import gauss as G

    assert P.deg(f) < len(xs)
    assert all(P.evaluate(f, x, p) == G._norm(y, p) for x, y in zip(xs, ys, strict=True))


def test_problem1_uniqueness_over_f3():
    # над 𝔽₃ для 3 вузлів: 27 многочленів степеня < 3 ↔ 27 наборів значень
    tables = [P.function_table(f, 3) for f in P.polys_of_degree_below(3, 3)]
    assert len(set(tables)) == 27


# ── Теорема 2, Безу, Горнер ─────────────────────────────────────────────────────


@settings(max_examples=200, deadline=None)
@given(poly, nonzero, FIELDS)
def test_theorem2_division(f, g, p):
    g = P.norm(g, p)
    if not g:
        return
    q, r = P.divmod_poly(f, g, p)
    assert P.add(P.mul(q, g, p), r, p) == P.norm(f, p)
    assert P.deg(r) < P.deg(g)


def test_theorem2_needs_field():
    # над ℤ ділення з остачею на 2x неможливе: x = q·2x + r з цілими коефіцієнтами не буває
    for q0, r0 in itertools.product(range(-3, 4), repeat=2):
        assert [r0, 2 * q0] != [0, 1]


@settings(max_examples=150, deadline=None)
@given(poly, coef, FIELDS)
def test_bezout_and_horner(f, c, p):
    q, r = P.horner(f, c, p)
    assert r == P.evaluate(f, c, p)
    assert P.add(P.mul(q, [-c, 1], p), [r], p) == P.norm(f, p)
    assert P.divmod_poly(f, [-c, 1], p) == (q, P.norm([r], p))


def test_example1_horner():
    f_desc = [2, 0, -11, -19, -7, 8, 5]
    assert P.horner_table(f_desc, 3) == [2, 6, 7, 2, -1, 5, 20]
    assert P.evaluate(f_desc[::-1], 3) == 20


def test_horner_cost():
    assert P.naive_eval_mults(10) == 55  # проти 10 множень Горнера


# ── Задачі ──────────────────────────────────────────────────────────────────────


@pytest.mark.parametrize("n", range(2, 25))
def test_problem2_remainder_mod_square(n):
    _, r = P.divmod_poly(P.monomial(n), [1, -2, 1])
    assert r == [-(n - 1), n]


@pytest.mark.parametrize("p", [2, 3])
def test_problem3_zero_functions_over_fp(p):
    xp_x = P.norm([0, -1] + [0] * (p - 2) + [1], p)
    for coeffs in itertools.product(range(p), repeat=p + 2):
        f = P.norm(list(coeffs), p)
        zero_fn = all(v == 0 for v in P.function_table(f, p))
        divisible = not P.divmod_poly(f, xp_x, p)[1]
        assert zero_fn == divisible


def test_lagrange_basis_is_delta():
    xs = [Fraction(0), Fraction(1), Fraction(3)]
    for i in range(3):
        b = P.lagrange_basis(xs, i)
        assert [P.evaluate(b, x) for x in xs] == [int(i == j) for j in range(3)]
