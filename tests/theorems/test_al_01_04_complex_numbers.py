"""Вінберг, гл. 1 §4: поле комплексних чисел — побудова, спряження, Муавр, корені, задачі."""

from __future__ import annotations

import cmath
import math
from fractions import Fraction

import numpy as np
import pytest
from hypothesis import given, settings
from hypothesis import strategies as st

from mathkit.core import complex_numbers as C

frac = st.fractions(min_value=-20, max_value=20, max_denominator=12)
pairs = st.builds(C.Pair, frac, frac)
angles = st.floats(-10, 10, allow_nan=False)


# ── Побудова як пар: ℂ — поле (с. 23) ──────────────────────────────────────────


@settings(max_examples=200, deadline=None)
@given(pairs, pairs, pairs)
def test_pairs_form_a_field(x, y, z):
    assert x + y == y + x and x * y == y * x
    assert (x * y) * z == x * (y * z)  # асоціативність — «безпосередня викладка»
    assert x * (y + z) == x * y + x * z
    assert x * C.ONE == x and x + C.ZERO == x
    if x != C.ZERO:
        assert x * x.inv() == C.ONE  # формула (4)


def test_i_squared_and_algebraic_form():
    assert C.I * C.I == C.Pair.of(-1, 0)
    a, b = Fraction(3, 2), Fraction(-5, 7)
    assert C.Pair.of(a) + C.Pair.of(b) * C.I == C.Pair(a, b)  # a + bi = (a, b)


@settings(max_examples=100, deadline=None)
@given(frac, frac)
def test_reals_embed_as_subfield(a, b):
    ra, rb = C.Pair.of(a), C.Pair.of(b)
    assert ra + rb == C.Pair.of(a + b) and ra * rb == C.Pair.of(a * b)


# ── Спряження — автоморфізм; формула (5) ───────────────────────────────────────


@settings(max_examples=200, deadline=None)
@given(pairs, pairs)
def test_conjugation_automorphism(x, y):
    assert (x + y).conj() == x.conj() + y.conj()
    assert (x * y).conj() == x.conj() * y.conj()
    assert x.conj().conj() == x
    s, p = x + x.conj(), x * x.conj()
    assert s == C.Pair.of(2 * x.a) and p == C.Pair.of(x.norm2())  # (5)


@settings(max_examples=200, deadline=None)
@given(pairs, pairs)
def test_modulus_multiplicative(x, y):
    assert (x * y).norm2() == x.norm2() * y.norm2()


# ── Тригонометрична форма й Муавр (с. 26) ──────────────────────────────────────


@settings(max_examples=200, deadline=None)
@given(st.floats(0.1, 3), angles, st.floats(0.1, 3), angles)
def test_multiplication_adds_arguments(r1, p1, r2, p2):
    z = C.from_polar(r1, p1) * C.from_polar(r2, p2)
    assert z == pytest.approx(C.from_polar(r1 * r2, p1 + p2))
    q = C.from_polar(r1, p1) / C.from_polar(r2, p2)
    assert q == pytest.approx(C.from_polar(r1 / r2, p1 - p2))


@settings(max_examples=100, deadline=None)
@given(st.floats(0.5, 1.5), angles, st.integers(0, 12))
def test_de_moivre(r, phi, n):
    assert C.from_polar(r, phi) ** n == pytest.approx(C.de_moivre(r, phi, n), rel=1e-9, abs=1e-9)


@pytest.mark.parametrize("n", [2, 3, 5, 8])
def test_nth_roots(n):
    c = complex(-3, 4)
    roots = C.nth_roots(c, n)
    assert np.allclose(roots**n, c)
    assert len(set(np.round(roots, 10))) == n  # рівно n різних
    # вершини правильного n-кутника: однаковий модуль, кути через 2π/n
    assert np.allclose(np.abs(roots), abs(c) ** (1 / n))
    assert np.allclose(np.abs(np.diff(roots)), abs(roots[1] - roots[0]))


def test_trig_form_uniqueness():
    z1 = C.from_polar(2.0, 0.7)
    assert z1 == pytest.approx(C.from_polar(2.0, 0.7 + 6 * math.pi))
    assert z1 != pytest.approx(C.from_polar(2.0, 0.7 + math.pi))


# ── Корені з одиниці й ДПФ ──────────────────────────────────────────────────────


@pytest.mark.parametrize("n", [3, 4, 7, 12])
def test_roots_of_unity_sums(n):
    for m in range(-2 * n, 2 * n + 1):
        expected = n if m % n == 0 else 0
        assert C.power_sum_of_roots(n, m) == pytest.approx(expected, abs=1e-9)
    f = C.dft_matrix(n)
    assert np.allclose(f @ f.conj().T, n * np.eye(n))
    assert len(C.primitive_roots(n)) == sum(math.gcd(k, n) == 1 for k in range(1, n + 1))


def test_product_of_roots_of_unity():
    for n in range(1, 10):
        assert np.prod(C.roots_of_unity(n)) == pytest.approx((-1) ** (n + 1))


# ── Застосування ────────────────────────────────────────────────────────────────


def test_rope_relative_position():
    rng = np.random.default_rng(0)
    q, k = rng.normal(size=8), rng.normal(size=8)
    scores = [C.rope(q, m) @ C.rope(k, m - 3) for m in (3, 10, 100)]
    assert np.allclose(scores, scores[0])  # залежить лише від різниці позицій
    assert np.linalg.norm(C.rope(q, 17)) == pytest.approx(np.linalg.norm(q))


def test_newton_basins_converge():
    grid = np.linspace(-1.5, 1.5, 61)
    b = C.newton_basins(grid, grid)
    assert (b >= 0).mean() > 0.95
    assert set(np.unique(b[b >= 0])) == {0, 1, 2}


# ── Задачі ──────────────────────────────────────────────────────────────────────


def test_problem_power():
    """(1 + i)^100 = (√2)^100 (cos 25π + i sin 25π) = −2^50."""
    exact = C.Pair.of(1, 1)
    p = C.ONE
    for _ in range(100):
        p = p * exact
    assert p == C.Pair.of(-(2**50), 0)
    assert C.de_moivre(math.sqrt(2), math.pi / 4, 100) == pytest.approx(-(2**50))


def test_problem_fourth_roots():
    c = complex(-8, 8 * math.sqrt(3))
    r, phi = C.polar(c)
    assert r == pytest.approx(16) and phi == pytest.approx(2 * math.pi / 3)
    roots = C.nth_roots(c, 4)
    expected = [complex(math.sqrt(3), 1), complex(-1, math.sqrt(3)), complex(-math.sqrt(3), -1),
                complex(1, -math.sqrt(3))]  # fmt: skip
    assert np.allclose(sorted(roots, key=cmath.phase), sorted(expected, key=cmath.phase))


def test_problem_two_squares():
    assert C.two_square_reps(5) == [(1, 2)] and C.two_square_reps(13) == [(2, 3)]
    assert C.two_square_reps(65) == [(1, 8), (4, 7)]
    p1, p2 = C.brahmagupta(1, 2, 2, 3), C.brahmagupta(1, 2, 3, 2)  # (1+2i)(2+3i), (1+2i)(3+2i)
    assert sorted(map(abs, p1)) == [4, 7] and sorted(map(abs, p2)) == [1, 8]
    assert C.two_square_reps(21) == []  # 3·7: прості вигляду 4k+3 в непарному степені


@settings(max_examples=100, deadline=None)
@given(*[st.integers(-50, 50)] * 4)
def test_brahmagupta_identity(a, b, c, d):
    x, y = C.brahmagupta(a, b, c, d)
    assert (a * a + b * b) * (c * c + d * d) == x * x + y * y


def test_problem_cos_multiple():
    t5 = C.cos_multiple_coeffs(5)
    assert np.allclose(t5, [16, 0, -20, 0, 5, 0])
    for phi in np.linspace(0, 3, 7):
        assert np.polyval(t5, math.cos(phi)) == pytest.approx(math.cos(5 * phi))
    # cos 36° — корінь 16x⁵ − 20x³ + 5x + 1 = 0 (cos 5φ = −1), тобто (1 + √5)/4
    assert np.polyval(t5, (1 + math.sqrt(5)) / 4) == pytest.approx(-1)
    assert math.cos(math.pi / 5) == pytest.approx((1 + math.sqrt(5)) / 4)


def test_problem_equilateral():
    rng = np.random.default_rng(3)
    for _ in range(20):
        a, b = complex(*rng.normal(size=2)), complex(*rng.normal(size=2))
        c = a + (b - a) * cmath.exp(1j * math.pi / 3)  # рівносторонній
        assert a * a + b * b + c * c == pytest.approx(a * b + b * c + c * a)
        d = c + 0.1
        assert abs(a * a + b * b + d * d - (a * b + b * d + d * a)) > 1e-3
