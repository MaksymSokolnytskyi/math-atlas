"""Арнольд, §32: похідна за початковою точкою задовольняє рівняння у варіаціях; випрямлення; задачі."""

import math

import numpy as np
import pytest
from hypothesis import given, settings
from hypothesis import strategies as st

from mathkit.core import variational as V


def pendulum(t, x):
    return np.array([x[1], -math.sin(x[0]) * (1 + 0.3 * math.cos(t))])


def pendulum_slope(t, x):
    return np.array([[0, 1.0], [-math.cos(x[0]) * (1 + 0.3 * math.cos(t)), 0]])


@settings(max_examples=15, deadline=None)
@given(st.floats(-2, 2), st.floats(-2, 2), st.floats(0.5, 4))
def test_derivative_of_the_flow(a, b, span):
    t = np.array([0, span])
    x0, h = np.array([a, b]), 1e-5
    _, z = V.with_variations(pendulum, pendulum_slope, x0, t)
    columns = []
    for e in np.eye(2):
        hi, _ = V.with_variations(pendulum, pendulum_slope, x0 + h * e, t)
        lo, _ = V.with_variations(pendulum, pendulum_slope, x0 - h * e, t)
        columns.append((hi[-1] - lo[-1]) / (2 * h))
    assert np.allclose(z[-1], np.array(columns).T, atol=1e-5)
    # слід матриці нульовий — площа збережена
    assert np.linalg.det(z[-1]) == pytest.approx(1, abs=1e-7)


def test_velocity_is_carried_to_velocity():
    t = np.linspace(0, 1, 5)
    x, z = V.with_variations(V.lorenz, V.lorenz_slope, [1.0, 2.0, 20.0], t)
    start = V.lorenz(0, x[0])
    for p, m in zip(x, z, strict=True):
        assert np.allclose(m @ start, V.lorenz(0, p), rtol=1e-6)


def test_square_becomes_a_parallelogram():
    # квадрат зі стороною s відрізняється від паралелограма на O(s²)
    t = np.array([0, 2.5])
    x0 = np.array([1.0, 0.3])
    x, z = V.with_variations(pendulum, pendulum_slope, x0, t)
    gaps = []
    for s in (0.1, 0.05, 0.025):
        d = np.array([s, s])
        y, _ = V.with_variations(pendulum, pendulum_slope, x0 + d, t)
        gaps.append(np.linalg.norm(y[-1] - x[-1] - z[-1] @ d))
    assert gaps[0] / gaps[1] == pytest.approx(4, rel=0.25)
    assert gaps[1] / gaps[2] == pytest.approx(4, rel=0.15)


def test_task_lorenz():
    e = V.exponents(V.lorenz, V.lorenz_slope, [1.0, 1.0, 20.0], 0.01, 12_000)
    assert e[0] == pytest.approx(0.906, abs=0.04)
    assert e[1] == pytest.approx(0, abs=0.01)
    # сума показників — слід: −(σ + 1 + b)
    assert e.sum() == pytest.approx(-(10 + 1 + 8 / 3), abs=1e-3)
    assert math.log(1000) / 0.906 == pytest.approx(7.6, abs=0.03)
    assert math.log(10) / 0.906 == pytest.approx(2.54, abs=0.01)


def test_task_eight():
    p, errors = V.close_orbit([0.97, -0.24, 0.47, 0.43], 6.3, 6)
    assert errors[0] > 0.1
    assert errors[-1] < 1e-10
    # та сама орбіта з точністю до масштабу: T·|E|^{3/2} не залежить від розміру

    def energy(shape):
        s = V.eight_start(shape)
        q = s[:6].reshape(3, 2)
        return (s[6:] @ s[6:]) / 2 - sum(
            1 / np.linalg.norm(q[i] - q[j]) for i, j in ((0, 1), (0, 2), (1, 2))
        )

    known = 6.32591398 * abs(energy(V.EIGHT)) ** 1.5
    assert p[4] * abs(energy(p[:4])) ** 1.5 == pytest.approx(known, rel=1e-6)


def test_task_capacity():
    c = V.enough(25_000, 900, 4)
    assert c[-1] == pytest.approx(887.95, abs=0.02)
    high, slope = V.peak(c[-1])
    assert high == pytest.approx(25_000, rel=1e-3)
    assert slope * c[-1] / high == pytest.approx(-78, abs=1)
    assert (V.peak(889)[0] - V.peak(887)[0]) / 2 == pytest.approx(slope, rel=0.02)
    assert V.peak(1000)[0] == pytest.approx(180, abs=1)
    assert V.peak(850)[0] == pytest.approx(160_000, rel=0.01)


def test_task_gyre():
    x, y = np.meshgrid(np.linspace(0.02, 1.98, 60), np.linspace(0.02, 0.98, 30))
    s = V.carry(x, y, 0.0, 15.0)
    assert np.allclose(s[2] * s[5] - s[3] * s[4], 1, atol=1e-4)
    assert s[0].min() > 0
    assert s[0].max() < 2
    rate = V.stretching(x, y, 0.0, 15.0)
    assert rate.min() > -1e-6
    assert rate.max() > 3 * np.median(rate)
