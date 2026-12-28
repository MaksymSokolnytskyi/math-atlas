"""Арнольд, §15: групова властивість, розв'язок ẋ = Ax, однопараметричні групи, друге означення, формула Ейлера; задачі."""

import cmath
import math

import numpy as np
import pytest
from hypothesis import given
from hypothesis import strategies as st
from hypothesis.extra.numpy import arrays
from scipy.linalg import expm

from mathkit.core import exponential_group as G
from mathkit.core.trajectories import trajectory

matrices = arrays(float, (3, 3), elements=st.floats(-1.5, 1.5))
times = st.floats(-1.5, 1.5)


@given(matrices, times, times)
def test_group_property(a, t, s):
    size = math.exp(4.5 * (abs(t) + abs(s)))
    assert np.allclose(expm((t + s) * a), expm(t * a) @ expm(s * a), atol=1e-11 * size + 1e-9)
    d = (expm((t + 1e-5) * a) - expm((t - 1e-5) * a)) / 2e-5
    assert np.allclose(d, a @ expm(t * a), atol=1e-4 * size)


def test_polynomial_majorant():
    rng = np.random.default_rng(3)
    a, b = rng.normal(size=(2, 4, 4))
    na, nb = (np.linalg.norm(m, 2) for m in (a, b))
    p = 2 * a @ a @ b + 3 * b @ a + 0.5 * np.eye(4)
    assert np.linalg.norm(p, 2) <= 2 * na**2 * nb + 3 * nb * na + 0.5


def test_exponential_solves_the_equation():
    a = np.array([[-0.2, -2, 0], [2, -0.2, 0.3], [0, 0.1, 0.4]])
    x0 = np.array([1.0, -0.5, 0.7])
    assert np.allclose(
        trajectory(lambda x: a @ x, x0, [0, 1, 2, 3], 400)[:, -1], expm(3 * a) @ x0, atol=1e-8
    )


def test_exponential_of_sum():
    a, b = np.array([[0.0, 1], [0, 0]]), np.array([[0.0, 0], [1, 0]])
    assert not np.allclose(expm(a + b), expm(a) @ expm(b))
    assert not np.allclose(expm(a) @ expm(b), expm(b) @ expm(a))
    c = a @ b + 2 * np.eye(2)
    d = 3 * c + np.eye(2)
    assert np.allclose(expm(c + d), expm(c) @ expm(d))


def test_skew_gives_orthogonal():
    m = np.random.default_rng(0).normal(size=(5, 5))
    q = expm(m - m.T)
    assert np.allclose(q @ q.T, np.eye(5))


def test_generator_determines_group():
    a = np.array([[0.3, -1.0], [0.4, -0.2]])
    found = G.generator_of(lambda t: expm(t * a))
    assert np.allclose(found, a, atol=1e-8)


@given(matrices, st.integers(1, 60))
def test_second_definition(a, m):
    gap = np.linalg.norm(expm(a) - G.compound(G.explicit(a), 1.0, m), 2)
    assert gap <= G.second_definition_bound(np.linalg.norm(a, 2), m) + 1e-9 * math.exp(4.5)


def test_any_first_order_step():
    # F(h) = E + hA + O(h²) ⇒ F(t/m)ᵐ → e^{tA}; порядок похибки 1, 1 і 2
    a = np.array([[0.1, -1.0], [1.3, -0.2]])
    for scheme, order in ((G.explicit, 1), (G.implicit, 1), (G.midpoint, 2)):
        e = [np.linalg.norm(G.compound(scheme(a), 2.0, m) - expm(2 * a)) for m in (200, 400)]
        assert math.log2(e[0] / e[1]) == pytest.approx(order, abs=0.05)
    b = np.array([[0.0, 0.5], [0.2, 0.3]])
    split = G.compound(lambda h: expm(h * a) @ expm(h * b), 1.0, 4000)
    assert np.allclose(split, expm(a + b), atol=1e-3)


@given(st.complex_numbers(max_magnitude=4))
def test_euler_formula(z):
    assert np.allclose(expm(G.multiplication(z)), G.multiplication(cmath.exp(z)), atol=1e-9)
    m = 10**6
    assert (1 + z / m) ** m == pytest.approx(cmath.exp(z), abs=1e-3)


def test_euler_polygons_converge_uniformly():
    a = np.array([[0.0, -1], [1, 0]])
    worst = []
    for n in (50, 100, 200):
        nodes = G.euler_polygon(a, [1, 0], 3.0, n)
        t = np.linspace(0, 3, n + 1)
        worst.append(np.abs(nodes - np.stack([np.cos(t), np.sin(t)], 1)).max())
    assert worst[0] / worst[1] == pytest.approx(2, rel=0.05)
    assert worst[1] / worst[2] == pytest.approx(2, rel=0.05)


def test_task_shell():
    b = G.spiral_growth(3)
    assert b == pytest.approx(0.1749, abs=1e-4)
    assert math.degrees(math.atan(1 / b)) == pytest.approx(80.1, abs=0.05)
    assert 3 ** (3 / 18) == pytest.approx(1.20, abs=0.005)
    assert math.log(5) / math.log(3) == pytest.approx(1.46, abs=0.01)
    # поворот на φ — те саме, що стиск в e^{−bφ}
    th = np.linspace(0, 20, 50)
    phi = 0.8
    turned = np.exp((b + 1j) * th) * np.exp(1j * phi)
    scaled = np.exp((b + 1j) * (th + phi)) * math.exp(-b * phi)
    assert np.allclose(turned, scaled)


def test_task_echo():
    offsets = np.random.default_rng(1).normal(0, 0.25, 4000)
    tau, t2 = 60.0, 100.0
    fid, echo = G.echo_signal(np.array([30.0, 120.0]), tau, offsets, t2)
    assert fid < 0.05
    assert echo == pytest.approx(math.exp(-1.2))
    assert G.best_echo(200, 80) == pytest.approx(122, abs=0.5)
    assert math.exp(-122 / 200) - math.exp(-122 / 80) == pytest.approx(0.326, abs=0.002)
    assert -120 / math.log(0.30) == pytest.approx(99.7, abs=0.1)


def test_task_blur():
    assert G.spread(np.array([1, 2, 1]) / 4) ** 2 == pytest.approx(0.5)
    k = G.repeated(np.array([1, 2, 1]) / 4, 50)
    n = np.arange(len(k)) - 50
    gauss = np.exp(-(n**2) / 50) / math.sqrt(50 * math.pi)
    assert np.abs(k - gauss).max() < 0.004 * gauss.max()
    three = G.repeated(np.ones(10) / 10, 3)
    assert G.spread(three) == pytest.approx(math.sqrt(99 / 4))
    m = np.arange(len(three)) - (len(three) - 1) / 2
    exact = np.exp(-(m**2) / 2 / 24.75) / math.sqrt(2 * math.pi * 24.75)
    assert np.abs(three - exact).max() < 0.07 * exact.max()


def test_task_rotary():
    rates = G.rotary_rates(64)
    assert len(rates) == 32
    assert (rates * 8192 < 2 * math.pi).sum() == 7
    assert 2 * math.pi / rates[-1] == pytest.approx(47117, rel=1e-3)
    rng = np.random.default_rng(0)
    q, k = rng.normal(size=(2, 64))
    near = G.rotary(q, 5, rates) @ G.rotary(k, 12, rates)
    far = G.rotary(q, 1005, rates) @ G.rotary(k, 1012, rates)
    assert near == pytest.approx(far)
    assert near == pytest.approx(q @ G.rotary(k, 7, rates))
