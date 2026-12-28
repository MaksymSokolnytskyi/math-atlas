"""Арнольд, §25: жорданові клітки, рекурентні послідовності, малі коливання, Чебишов; задачі."""

import math

import numpy as np
import pytest
from hypothesis import given, settings
from hypothesis import strategies as st
from scipy.linalg import expm

from mathkit.core import multiple_roots as M


@given(st.integers(1, 5), st.floats(-1.5, 1.0), st.floats(0, 2))
def test_exponential_of_a_jordan_block(n, lam, t):
    # формула (1)
    a = lam * np.eye(n) + np.diag(np.ones(n - 1), 1)
    want = np.zeros((n, n))
    for i in range(n):
        for j in range(i, n):
            want[i, j] = t ** (j - i) / math.factorial(j - i) * math.exp(lam * t)
    assert np.allclose(expm(a * t), want)


def test_noncommuting_exponentials():
    a, b = np.array([[0.0, 1], [0, 0]]), np.array([[0.0, 0], [1, 0]])
    assert not np.allclose(expm(a + b), expm(a) @ expm(b))


@settings(max_examples=40)
@given(st.lists(st.sampled_from([-2, -1, 1, 2, 3]), min_size=1, max_size=5))
def test_one_equation_has_one_block_per_root(roots):
    # наслідок 5
    a = M.companion(M.from_roots(roots))
    for r in set(roots):
        assert M.block_sizes(a, r) == [roots.count(r)]


def test_multiplicity_does_not_fix_the_blocks():
    lam = 2.0
    a = lam * np.eye(3)
    b = a + np.diag([1.0, 0], 1)
    assert M.block_sizes(a, lam) == [1, 1, 1]
    assert M.block_sizes(b, lam) == [2, 1]


def test_examples_of_the_author():
    # приклад 1: x⁗ = x; приклад 3: x⁗ − 2ẍ + x = 0
    assert np.allclose(
        np.sort_complex(np.linalg.eigvals(M.companion([0, 0, 0, 1.0]))), [-1, -1j, 1j, 1]
    )
    a = M.companion([0, 2.0, 0, -1.0])
    assert M.block_sizes(a, 1) == [2]
    assert M.block_sizes(a, -1) == [2]
    t = 0.7
    x = expm(a * t) @ np.array([0, 1, 2, 3.0])  # x = t·eᵗ
    assert x[0] == pytest.approx(t * math.exp(t))


@given(st.lists(st.floats(-2, 2), min_size=5, max_size=5))
def test_recurrent_sequences_are_quasi_polynomials(c):
    # наслідок 6: корені 1, 1, 1, −½, −½
    n = np.arange(14)
    x = M.quasi_sequence([1, -0.5], [3, 2], c, n).real
    assert np.allclose(M.recurrent(M.from_roots([1, 1, 1, -0.5, -0.5]), x[:5], 14), x, atol=1e-6)


def test_convergents_of_sqrt2():
    pairs = M.sqrt2_convergents(8)
    assert pairs[:4] == [(1, 1), (3, 2), (7, 5), (17, 12)]
    for p, q in pairs:
        assert abs(p * p - 2 * q * q) == 1
        best = min(abs(round(math.sqrt(2) * d) / d - math.sqrt(2)) for d in range(1, q + 1))
        assert abs(p / q - math.sqrt(2)) <= best + 1e-15


@settings(max_examples=40)
@given(st.integers(0, 10_000), st.integers(1, 5))
def test_small_oscillations_never_need_secular_terms(seed, n):
    rng = np.random.default_rng(seed)
    q = np.linalg.qr(rng.normal(size=(n, n)))[0]
    w2 = rng.choice([1.0, 4.0, 9.0], n)  # кратності неминучі
    k = q @ np.diag(w2) @ q.T
    first = np.block([[np.zeros((n, n)), np.eye(n)], [-k, np.zeros((n, n))]])
    for w in set(np.sqrt(w2)):
        assert set(M.block_sizes(first, 1j * w)) == {1}
    x = expm(first * 500) @ rng.normal(size=2 * n)
    assert np.abs(x).max() < 200


def test_degenerate_form_has_a_block():
    first = np.array([[0.0, 1], [0, 0]])  # U = 0: рівномірний рух
    assert M.block_sizes(first, 0) == [2]


@given(st.integers(0, 12), st.floats(0, math.pi))
def test_chebyshev(n, a):
    assert float(M.chebyshev(n, math.cos(a))) == pytest.approx(math.cos(n * a), abs=1e-9)


def test_lissajous_contains_the_graph():
    t = np.linspace(0, 2 * math.pi, 400)
    x, y = M.lissajous(1, 3, 0, t)
    assert np.allclose(y, M.chebyshev(3, x))


def test_task_carbon_dioxide():
    w, v = M.co2()
    assert np.allclose(w[:5], 0, atol=1e-10)  # три зсуви й два повороти
    assert w[5] == pytest.approx(w[6])  # згин — двократний
    assert math.sqrt(w[8] / w[7]) == pytest.approx(math.sqrt(11 / 3))
    line = v[:3, 7]
    assert line[1] == pytest.approx(0, abs=1e-9)
    assert line[0] == pytest.approx(-line[2])
    anti = v[:3, 8]
    assert anti[0] == pytest.approx(anti[2])
    assert M.isotope_shift() == pytest.approx(2283, abs=1.5)
    heavy = M.co2(carbon=13.0)[0]
    assert heavy[7] == pytest.approx(w[7])


def test_task_flutter():
    q = M.flutter_speed()
    assert q == pytest.approx(1.32, abs=0.005)
    assert np.abs(M.wing_squares(q - 0.01).imag).max() < 1e-9
    assert np.abs(M.wing_squares(q + 0.01).imag).max() > 1e-3
    m, k = M.wing(q)
    a = np.linalg.solve(m, k)
    mu = M.wing_squares(q).real.mean()
    # у точці злиття одне коливання на двох, тобто клітка
    assert np.linalg.svd(a - mu * np.eye(2))[1][0] > 0.5
    assert M.flutter_speed(offset=0.1) > q
    assert math.isinf(M.flutter_speed(offset=0.0))
    assert math.isinf(M.flutter_speed(offset=-0.1))


@given(st.integers(-50, 50), st.integers(-50, 50), st.integers(-9, 9))
def test_task_differences_kill_polynomials(a, b, c):
    n = np.arange(12)
    x = a + b * n + c * n**2
    assert not np.any(M.residual(x, 3))
    assert np.all(M.residual(x, 2) == 2 * c)


def test_task_differences_choice():
    rng = np.random.default_rng(0)
    n = 20_000
    k = np.arange(n)
    streams = {
        "timer": k * 60 + (rng.random(n) < 0.05) * rng.integers(-1, 2, n),
        "counter": np.cumsum(rng.poisson(400, n)),
        "temperature": (200 + 20 * np.sin(k / 500) + rng.normal(0, 0.3, n)).round().astype(int),
    }
    cost = {name: [M.code_bits(M.residual(x, d)) for d in range(4)] for name, x in streams.items()}
    assert int(np.argmin(cost["timer"])) == 2
    assert cost["timer"][2] < 1.5
    assert int(np.argmin(cost["counter"])) == 2
    assert int(np.argmin(cost["temperature"])) == 1
    noise = rng.normal(size=200_000)
    for d in (1, 2, 3):
        assert np.var(M.residual(noise, d)) == pytest.approx(math.comb(2 * d, d), rel=0.03)


def test_task_descent():
    lam = np.geomspace(1, 100, 60)
    e = np.ones(60) / math.sqrt(60)
    slow, fast = (M.descent(lam, e, 40, how) for how in ("gradient", "chebyshev"))
    assert slow[20] == pytest.approx(0.276, abs=0.002)
    assert fast[20] == pytest.approx(0.026, abs=0.001)
    assert fast[40] < 6e-4
    bound = 1 / M.chebyshev(20, 101 / 99)
    assert fast[20] <= bound
    # будь-який інший многочлен з p(0) = 1 на відрізку десь більший
    rng = np.random.default_rng(1)
    x = np.linspace(1, 100, 4001)
    for _ in range(50):
        steps = rng.uniform(1, 100, 5)
        p = np.prod(1 - x[:, None] / steps, axis=1)
        assert np.abs(p).max() >= 1 / M.chebyshev(5, 101 / 99) - 1e-9
