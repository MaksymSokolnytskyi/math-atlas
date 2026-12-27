"""Гл. VII §3 Шварца (с. 343–372): похідні з контуру, оцінки Коші, ряд Тейлора, принцип максимуму,
теореми Ліувілля, Гельфанда, Вейєрштрасса; задачі нотатки."""

import math

import numpy as np
import pytest
from hypothesis import given, settings
from hypothesis import strategies as st

from mathkit.core import analytic as A

TAU = 2 * np.pi
part = st.floats(-1, 1, allow_nan=False)
coefficients = st.lists(st.tuples(part, part), min_size=2, max_size=7).map(
    lambda q: np.array([complex(*w) for w in q])
)


def test_thm10_derivatives_from_circle():
    c = A.taylor(np.exp, 0.3 - 0.2j, 1.0, 40)
    want = np.exp(0.3 - 0.2j) / np.array([math.factorial(n) for n in range(15)], float)
    assert np.allclose(c[:15], want, atol=1e-14)


@settings(max_examples=60, deadline=None)
@given(coefficients, st.floats(0.2, 2.0))
def test_cor5_cauchy_inequalities(c, rho):
    z = rho * np.exp(1j * np.linspace(0, TAU, 720, endpoint=False))
    top = abs(A.partial_sum(c, z)).max()
    assert (abs(c) * rho ** np.arange(len(c)) <= top * (1 + 1e-9) + 1e-12).all()


def test_cor5_not_pointwise():
    assert math.exp(-3.0) < 3.0**2 / 2  # у точці z = −3 член ряду більший за функцію


def test_thm11_radius_is_distance_to_pole():
    for a in (0, 1.0, -0.6 - 0.5j):
        c = np.array(
            [
                0.5j * (-1) ** n * ((a + 1j) ** -(n + 1.0) - (a - 1j) ** -(n + 1.0))
                for n in range(400)
            ]
        )
        r = min(abs(a - 1j), abs(a + 1j))
        inside = a + 0.9 * r * np.exp(1j * np.linspace(0, TAU, 50))
        assert np.allclose(A.partial_sum(c, inside - a), 1 / (1 + inside**2))
        assert (abs(c[300:400]) * (1.1 * r) ** np.arange(300, 400)).max() > 1e3


def test_cor6_identity_needs_interior_limit():
    # sin(π/z) має нулі 1/n → 0, але 0 — не точка області
    z = 1 / np.arange(1, 30)
    assert np.allclose(np.sin(np.pi / z), 0, atol=1e-12)
    assert abs(np.sin(np.pi / 0.4)) > 0.9


@settings(max_examples=40, deadline=None)
@given(coefficients, part, part)
def test_thm12_mean_value(c, x, y):
    a = complex(x, y)
    z = a + 0.7 * np.exp(1j * TAU * np.arange(64) / 64)
    assert A.partial_sum(c, z).mean() == pytest.approx(A.partial_sum(c, np.array(a)), abs=1e-9)
    # середнє за кругом: вузли r² рівномірно
    r = np.sqrt((np.arange(400) + 0.5) / 400)[:, None] * 0.7
    disk = A.partial_sum(c, a + r * np.exp(1j * TAU * np.arange(64) / 64)).mean()
    assert disk == pytest.approx(A.partial_sum(c, np.array(a)), abs=1e-9)


@settings(max_examples=40, deadline=None)
@given(coefficients)
def test_cor6_maximum_on_boundary(c):
    t = np.exp(1j * np.linspace(0, TAU, 721))
    r = np.linspace(0, 0.98, 40)[:, None]
    assert abs(A.partial_sum(c, r * t)).max() <= abs(A.partial_sum(c, t)).max() * (1 + 1e-3) + 1e-12


def test_cor6_counterexamples():
    # векторні значення: норма стала на крузі, функція — ні
    z = 0.8 * np.exp(1j * np.linspace(0, TAU, 20))
    assert np.allclose(np.maximum(abs(np.ones(20)), abs(z)), 1)
    # необмежена область: exp на Re z ≥ 0
    assert abs(np.exp(1j * 5.0)) == pytest.approx(1)
    assert np.exp(5.0) > 100


def test_cor8_no_uniform_bound():
    x = 1 - np.geomspace(1e-1, 1e-8, 8)
    derivative = -np.log(1 - x) / x
    assert derivative[-1] > 18  # f обмежена числом π²/6, а f′ — ні
    assert (derivative <= np.pi**2 / 6 / (1 - x)).all()


def test_thm14_spectrum():
    rng = np.random.default_rng(3)
    a = rng.normal(size=(5, 5)) + 1j * rng.normal(size=(5, 5))
    w = np.linalg.eigvals(a)
    assert abs(w).max() <= np.linalg.norm(a, 2)
    assert A.resolvent_norm(a, 1e6) == pytest.approx(1e-6, rel=1e-4)
    assert A.resolvent_norm(a, w[0] + 1e-7) > 1e5


def test_thm15_counterexample_unbounded():
    n = 40
    assert abs(np.exp(n * 1j * np.linspace(-9, 9, 50)) / n).max() == pytest.approx(1 / n)
    assert np.exp(n * 0.5) / n > 1e6


# ── Вправи ──────────────────────────────────────────────────────────────────────────────────


def test_exercise_radius_of_tanh():
    c = np.real(A.taylor(np.tanh, 0, 1.2, 256))
    odd = abs(c[1:60:2])
    assert (odd[-2] / odd[-1]) ** 0.5 == pytest.approx(np.pi / 2, rel=1e-3)


# ── Задачі ──────────────────────────────────────────────────────────────────────────────────


def test_task_kepler():
    r = A.laplace_limit()
    assert r == pytest.approx(0.6627434193, abs=1e-9)
    m = np.linspace(0, np.pi, 50)

    def error(e, n):
        return abs(A.kepler_series(m, e, n) - A.kepler(m, e)).max()

    assert error(0.6, 40) < 1e-4 < error(0.6, 10)
    assert error(0.8, 40) > 1 > error(0.8, 10)
    # межова формула |e|² = 2y / sh 2y в особливих точках
    for mean in (0.3, 1.0, 1.4, 2.5):
        e = A.kepler_singularities(mean)[0]
        y = np.linspace(0.01, 1.3, 40000)
        assert abs(e) > r
        k = abs(2 * y / np.sinh(2 * y) - abs(e) ** 2).argmin()
        x = np.arccos(np.clip(np.sinh(2 * y[k]) / y[k] - np.cosh(2 * y[k]), -1, 1)) / 2
        near = [
            abs(1 / np.cos(complex(s, y[k])) - w) for s in (x, np.pi - x) for w in (e, np.conj(e))
        ]
        assert min(near) < 1e-2
    # перші члени: E = M + e sin M + e²/2 sin 2M
    assert np.allclose(A.kepler_coefficient(1, m), np.sin(m))
    assert np.allclose(A.kepler_coefficient(2, m), np.sin(2 * m) / 2)


def test_task_derivatives():
    def f(z):
        return np.exp(z) / (1 + z * z)

    exact = sum((-1) ** k / math.factorial(10 - 2 * k) for k in range(6))
    best = min(
        abs(A.central_difference(f, 0, h, 10) / math.factorial(10) / exact - 1)
        for h in np.geomspace(1e-3, 0.5, 400)
    )
    assert 1e-4 < best < 3e-2
    radius = (1.1e-16) ** (1 / 74)
    assert radius == pytest.approx(0.609, abs=2e-3)
    assert abs(A.taylor(f, 0, radius, 64)[10] / exact - 1) < 1e-12
    assert abs(A.taylor(f, 0, 0.1, 64)[10] / exact - 1) > 1e-8


def test_task_stick():
    assert A.balance_bound(0.18, 0.2) == pytest.approx(4.38, abs=0.01)
    assert A.balance_bound(1.4, 0.2) == pytest.approx(1.70, abs=0.01)
    assert 9.81 * (0.2 / math.log(2)) ** 2 == pytest.approx(0.817, abs=1e-3)
    # оцінка для конкретного стійкого контуру: T(s) = k(s)·exp(−τs), T(p) = 1
    p, tau = math.sqrt(9.81), 0.2
    w = 1j * np.linspace(-200, 200, 20001)

    def shape(s):
        return np.exp(p * tau) * (p + 9) ** 2 / (s + 9) ** 2

    assert shape(p) * np.exp(-tau * p) == pytest.approx(1)
    assert abs(shape(w) * np.exp(-tau * w)).max() >= A.balance_bound(1.0, tau)


def test_task_powers():
    a = np.array([[0.9, 5.0], [0, 0.8]])
    norms = A.power_norms(a, 200)
    k = A.kreiss_constant(a)
    assert norms.max() == pytest.approx(13.48, abs=0.01)
    assert norms.argmax() == 6
    assert k == pytest.approx(8.61, abs=0.02)
    assert k <= norms.max()
    n = np.arange(200)
    assert (norms <= np.e * (n + 1) * k).all()
    for rho in (0.95, 1.05, 1.3):
        ring = rho * np.exp(1j * np.linspace(0, TAU, 400))
        assert (norms <= rho ** (n + 1.0) * A.resolvent_norm(a, ring).max() * (1 + 1e-9)).all()
