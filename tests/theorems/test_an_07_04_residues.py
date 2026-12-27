"""Гл. VII §4 Шварца (с. 372–426): ряд Лорана, лишки, логарифмічний лишок, розклади; задачі."""

import math

import numpy as np
import pytest
from hypothesis import given, settings
from hypothesis import strategies as st

from mathkit.core import residues as R

TAU = 2 * np.pi
SOUND = {"delay": 0.01, "centre": 1000 * np.pi, "width": 1000 * np.pi}


def two_poles(z):
    return 1 / ((z - 1) * (z - 2))


def test_thm16_three_rings():
    orders = np.arange(-4, 5)
    inner, ring, outer = (R.laurent(two_poles, 0, r, orders, 512) for r in (0.5, 1.5, 4.0))
    n = orders.astype(float)
    assert np.allclose(inner, np.where(n >= 0, 1 - 2.0 ** (-n - 1), 0), atol=1e-9)
    assert np.allclose(ring, np.where(n >= 0, -(2.0 ** (-n - 1)), -1), atol=1e-9)
    assert np.allclose(outer, np.where(n < 0, 2.0 ** (-n - 1) - 1, 0), atol=1e-9)
    # однозначність: інше коло в тому самому кільці дає ті самі коефіцієнти
    assert np.allclose(ring, R.laurent(two_poles, 0, 1.2, orders, 1024), atol=1e-9)


@settings(max_examples=25, deadline=None)
@given(st.integers(1, 4), st.integers(0, 10**6))
def test_cor4_order_of_a_pole(order, seed):
    c = np.random.default_rng(seed).normal(size=order + 3) + 0.3

    def f(z):
        return sum(v * z ** (k - order) for k, v in enumerate(c))

    got = R.laurent(f, 0, 0.7, range(-order - 2, 3), 64)
    assert np.allclose(got[:2], 0, atol=1e-9)
    assert np.allclose(got[2:], c, atol=1e-9)


def test_thm17_essential_singularity():
    # у довільно малому колі exp(1/z) набуває кожного ненульового значення
    for target in (3 + 4j, -0.001, 1e6j):
        k = np.arange(1000, 1005)
        z = 1 / (np.log(abs(target)) + 1j * (np.angle(target) + TAU * k))
        assert np.abs(z).max() < 1e-3
        assert np.allclose(np.exp(1 / z), target, rtol=1e-9)
    # а норма (1/z, exp(1/z)) прямує до нескінченності: зауваження 2 про векторні функції
    assert abs(1 / z).min() > 1000


def test_thm19_and_infinity():
    poles = [0.3, -0.4 + 0.2j, 2.5]

    def f(z):
        return (z**2 + 1) / ((z - poles[0]) * (z - poles[1]) * (z - poles[2]))

    r = [R.residue(f, p, 0.1) for p in poles]
    assert R.residue(f, 0, 1.0, 512) == pytest.approx(r[0] + r[1])
    at_infinity = -R.residue(f, 0, 10.0, 512)
    assert sum(r) + at_infinity == pytest.approx(0, abs=1e-12)
    # регулярна в нескінченності функція 1/z має там лишок −1
    assert -R.residue(lambda z: 1 / z, 0, 5.0) == pytest.approx(-1)


def test_thm20_only_the_form_is_invariant():
    # z = w + w²: лишок форми dz/z² ... у координаті w збігається, лишок функції — ні
    def f(z):
        return 1 / z**2 + 3 / z

    def h(w):
        return w + w * w

    assert R.residue(lambda w: f(h(w)) * (1 + 2 * w), 0, 0.3) == pytest.approx(3)
    assert abs(R.residue(lambda w: f(h(w)), 0, 0.3) - 3) > 0.5


def test_thm25_and_26_zeros_minus_poles():
    zeros, poles = np.array([0.2, 0.2, -0.5j]), np.array([0.6 + 0.1j])

    def f(z):
        return np.prod([z - a for a in zeros], 0) / np.prod([z - b for b in poles], 0)

    def df(z):
        return f(z) * (sum(1 / (z - a) for a in zeros) - sum(1 / (z - b) for b in poles))

    m = R.moments(f, df, 0, 1.0, 3)
    assert np.allclose(m, [(zeros**k).sum() - (poles**k).sum() for k in range(4)])


def test_cor2_hurwitz_and_cor4_local_degree():
    # усі корені z³ = u поблизу нуля: три різні, що зливаються як |u|^(1/3)
    for u in (1e-3, 1e-3j):
        r = R.roots_inside(lambda z, u=u: z**3 + z**4 - u, lambda z: 3 * z**2 + 4 * z**3, 0, 0.3)
        assert len(r) == 3
        assert np.allclose(np.abs(r), 0.1, atol=0.01)
        assert np.ptp(np.angle(r)) > 2


def test_thm29_cotangent_and_signs():
    z = np.array([0.3, -0.2 + 0.4j, 1.7 + 0.1j])
    assert np.allclose(R.cot_sum(z, 40000), np.pi / np.tan(np.pi * z), atol=1e-3)
    n = np.arange(0, 40000)
    tangent = 2 * z[:, None] / (z[:, None] ** 2 - (n + 0.5) ** 2)
    assert np.allclose(-tangent.sum(1), np.pi * np.tan(np.pi * z), atol=1e-3)  # знак «−»
    x = 1.3
    assert 1 / (math.exp(x) - 1) == pytest.approx(-0.5 + 0.5 / math.tanh(x / 2))


def test_zeta_and_bernoulli():
    values = {2: np.pi**2 / 6, 4: np.pi**4 / 90, 6: np.pi**6 / 945, 8: np.pi**8 / 9450}
    n = np.arange(1, 200001, dtype=float)
    for s, v in values.items():
        assert (n**-s).sum() == pytest.approx(v, abs=1e-5)
    for p, b in enumerate((1 / 6, 1 / 30, 1 / 42, 1 / 30), start=1):
        assert 2 * math.factorial(2 * p) / TAU ** (2 * p) * values[2 * p] == pytest.approx(b)


def test_thm30_sine_product():
    z = np.array([0.5, 1.3 + 0.2j, -2.2])
    assert np.allclose(R.sin_product(z, 40000), np.sin(np.pi * z), atol=1e-3)


def test_interpolation_needs_the_sign():
    c = np.array([1.0, -2.0, 0.5, 3.0])
    n = np.arange(4)

    def f(z, signs):
        return np.sin(np.pi * z) / np.pi * (signs * c / (z - n)).sum()

    near = 1 + 1e-7
    assert f(near, (-1.0) ** n) == pytest.approx(-2, abs=1e-4)
    assert f(near, 1.0) == pytest.approx(2, abs=1e-4)


# ── Вправи ──────────────────────────────────────────────────────────────────────────────────


def test_exercises():
    assert R.residue(lambda z: np.exp(z) / z**3, 0, 1) == pytest.approx(0.5)
    assert R.residue(lambda z: 1 / (z**2 + 1), 1j, 0.5) == pytest.approx(-0.5j)
    assert R.residue(lambda z: z**2 * np.exp(1 / z), 0, 1) == pytest.approx(1 / 6)
    a = np.array([0.0, 1.0, 2.5, -1.7])
    w = np.array([1 / np.prod(np.delete(x - a, i)) for i, x in enumerate(a)])
    assert np.allclose([(w * a**k).sum() for k in range(4)], [0, 0, 0, 1])
    n = np.arange(1, 200001)
    assert np.prod(1 / (1 - 1 / (4.0 * n**2))) == pytest.approx(np.pi / 2, abs=1e-5)
    assert (1 / (n**2 + 1.0)).sum() == pytest.approx((np.pi / math.tanh(np.pi) - 1) / 2, abs=1e-5)


# ── Задачі ──────────────────────────────────────────────────────────────────────────────────


def test_task_beads():
    theta = 6.62607015e-34 * 2.99792458e10 * 3400 / (1.380649e-23 * 300)
    assert theta == pytest.approx(16.3, abs=0.01)
    exact = R.quantum_energy(theta)
    assert exact == pytest.approx(theta / 2 + theta / (math.exp(theta) - 1))
    assert R.ring_energy(theta, 1) == pytest.approx(1)
    assert R.ring_energy(theta, 20000) == pytest.approx(exact, rel=1e-6)
    share = [R.ring_energy(theta, p) / exact for p in (1, 8, 32, 64)]
    assert share == pytest.approx([0.123, 0.701, 0.969, 0.992], abs=1e-3)
    x = R.ring_sample(theta, 32, 20000, np.random.default_rng(0))
    assert (x**2).mean() == pytest.approx(R.ring_energy(theta, 32), rel=0.01)


def test_task_howling():
    counts = [R.howling(g, **SOUND) for g in (0.99, 1.02, 1.07, 1.1, 1.2)]
    assert counts == [0, 2, 4, 6, 8]

    def f(s):
        return 1 - R.loop_gain(s, 1.2, **SOUND)

    def df(s):
        return -R.loop_slope(s, 1.2, **SOUND)

    r = R.roots_inside(f, df, 1000j * np.pi, 1500)
    assert np.abs(f(r)).max() < 1e-10
    tones = np.sort(r[r.real > 0].imag) / TAU
    assert tones == pytest.approx([406.3, 500.0, 594.7, 690.7], abs=0.1)
    assert r.real.max() == pytest.approx(17.15, abs=0.01)


def test_task_vortices():
    # сума за рядом — котангенс; далеко від ряду швидкість стала
    z = 0.37 + 0.21j
    n = np.arange(-200000, 200001)
    assert R.vortex_velocity(z, np.array([0j]), np.ones(1), 1) == pytest.approx(
        (1 / (z - n)).sum() / (TAU * 1j), abs=1e-5
    )
    assert R.vortex_velocity(0.3 + 5j, np.array([0j]), np.ones(1), 1).real == pytest.approx(-0.5)
    assert R.vortex_velocity(0.3 - 5j, np.array([0j]), np.ones(1), 1).real == pytest.approx(0.5)
    assert R.growth_rate(np.arange(8) + 0j, np.ones(8), 8) == pytest.approx(np.pi / 4)
    for b in (0.1, 0.2, 0.4, 0.8):
        assert R.growth_rate(*R.street(8, b), 8) == pytest.approx(R.street_rate(b))
    best = math.acosh(math.sqrt(2)) / np.pi
    assert best == pytest.approx(0.2805, abs=1e-4)
    c, s = R.street(8, best)
    assert R.growth_rate(c, s, 8) < 1e-6
    assert np.allclose(R.vortex_velocity(c, c, s, 8), -1 / (2 * math.sqrt(2)))


def test_task_merging_point():
    kappa, delta = 1e6, 100.0
    split = 2 * kappa * np.sqrt(R.pair_modes(delta / kappa, 1.0))
    assert abs(split) == pytest.approx(2e4, rel=1e-6)
    assert abs(split.real) == pytest.approx(1.414e4, rel=1e-3)
    for d, g in ((0.3, 0.4), (1.0, 1.7)):
        m = np.array([[d / 2 - 1j * g, 1], [1, -d / 2 + 1j * g]])
        assert np.allclose(np.linalg.eigvals(m) ** 2, R.pair_modes(d, g))
    t = np.linspace(0, TAU, 400)
    once = R.follow(R.pair_modes(np.cos(t), 1 + 0.5 * np.sin(t)))
    assert once[-1] == pytest.approx(-once[0])
    aside = R.follow(R.pair_modes(np.cos(t), 2 + 0.5 * np.sin(t)))
    assert aside[-1] == pytest.approx(aside[0])
