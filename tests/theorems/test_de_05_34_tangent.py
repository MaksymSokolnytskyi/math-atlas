"""Арнольд, §34: вектори в двох картах, репер на S³, поле на сфері з одним нулем; задачі."""

import math

import numpy as np
import pytest
from hypothesis import given, settings
from hypothesis import strategies as st
from scipy.stats import ortho_group

from mathkit.core import tangent as T
from mathkit.core.atlases import from_north, from_south, inversion, to_sphere

NUM = st.floats(-3, 3)


@settings(max_examples=50, deadline=None)
@given(NUM, NUM, NUM, NUM)
def test_components_change_by_the_jacobian(a, b, c, d):
    u, v = np.array([a, b]), np.array([c, d])
    if u @ u < 0.05:
        return
    h = 1e-6
    num = (inversion(u + h * v) - inversion(u - h * v)) / (2 * h)
    assert np.allclose(T.carry_vector(u, v), num, atol=1e-3)
    # той самий вектор у просторі: дотичний до сфери, і не залежить від карти
    w = T.lift(u, v)
    assert abs(w @ to_sphere(u)) < 1e-9
    p = to_sphere(u)
    assert np.allclose((from_north(p + h * w) - from_north(p - h * w)) / (2 * h), v, atol=1e-4)
    assert np.allclose(
        (from_south(p + h * w) - from_south(p - h * w)) / (2 * h), T.carry_vector(u, v), atol=1e-3
    )


def test_combed_three_sphere():
    q = np.random.default_rng(0).normal(size=4)
    q /= np.linalg.norm(q)
    f = np.vstack([q, T.quaternion_frame(q)])
    assert np.allclose(f @ f.T, np.eye(4))


def test_constant_field_has_one_zero():
    # поле, стале в карті φ₁, гладке на всій сфері й нульове лише в N, де в карті φ₂ воно квадратичне
    far = T.lift(np.array([1e4, 0.0]), np.array([1.0, 0.0]))
    assert np.linalg.norm(far) < 1e-7
    w = 1e-3 * np.array([math.cos(1.0), math.sin(1.0)])
    got = T.carry_vector(inversion(w), np.array([1.0, 0.0]))
    z = complex(*w)
    assert np.allclose(got, [-(z**2).real, -(z**2).imag], rtol=1e-9)


def test_task_average():
    hours = np.array([23, 23.5, 0.5, 1])
    assert hours.mean() == 12
    a = 2 * np.pi * hours / 24
    assert math.atan2(np.sin(a).mean(), np.cos(a).mean()) == pytest.approx(0, abs=1e-12)
    x = to_sphere(np.random.default_rng(1).normal(0, 0.5, (400, 2)))
    m, steps = T.center(x)
    assert steps[12] < 1e-9
    cost = np.sum(np.linalg.norm(T.log_map(m, x), axis=1) ** 2)
    for e in np.eye(3):
        side = e - (e @ m) * m
        assert np.sum(np.linalg.norm(T.log_map(T.exp_map(m, 0.01 * side), x), axis=1) ** 2) >= cost
    v = np.array([0.3, -0.2, 0.0])
    south = np.array([0, 0, -1.0])
    assert np.allclose(T.log_map(south, T.exp_map(south, v)[None])[0], v)


def test_task_codes():
    lam = 2.0 ** -np.arange(8)
    cov = np.diag(lam)
    bound = 4 * np.prod(lam) ** (1 / 8)
    assert T.loss(cov, 2) == pytest.approx(0.939, abs=1e-3)
    assert T.loss(np.diag(lam[[0, 7, 1, 6, 2, 5, 3, 4]]), 2) == pytest.approx(bound)
    rng = np.random.default_rng(0)
    r = ortho_group.rvs(8, random_state=0)
    s = r.T @ cov @ r
    a = rng.normal(size=(8, 8))
    a -= a.T
    from scipy.linalg import expm

    hi, lo = expm(1e-6 * a), expm(-1e-6 * a)
    num = (T.loss(hi.T @ s @ hi, 2) - T.loss(lo.T @ s @ lo, 2)) / 2e-6
    assert np.sum(T.slope(s, 2) * a) == pytest.approx(num, rel=1e-5)
    best, history = T.turn(cov, 2, r, 200)
    assert np.allclose(best.T @ best, np.eye(8), atol=1e-12)
    assert np.all(np.diff(history) < 0)
    assert bound <= history[-1] < 1.02 * bound
    x = rng.normal(size=(8000, 8)) * np.sqrt(lam)
    assert T.block_code_error(x, 2, 64) / T.block_code_error(x @ best, 2, 64) == pytest.approx(
        2.5, abs=0.15
    )


def test_task_antenna():
    n = T.directions(20_000)
    one, two = T.intensity(n, [1, 0, 0]), T.intensity(n, [1, 1j, 0])
    assert one.min() < 1e-3
    assert one.max() / one.mean() == pytest.approx(1.5, abs=1e-3)
    assert two.min() == pytest.approx(1, abs=1e-3)
    assert two.max() / two.min() == pytest.approx(2, abs=1e-3)
    # будь-який дійсний диполь (лінійна поляризація) має нулі
    d = np.random.default_rng(3).normal(size=3)
    assert T.intensity(d / np.linalg.norm(d), d) == pytest.approx(0, abs=1e-12)


def test_task_pendulum():
    t = np.linspace(0, 40, 801)
    cost = []
    for spin in (1, 0.01, 1e-4):
        a, slow = T.swing_angles(1.0, spin, t)
        b, fast = T.swing_space(1.0, spin, t)
        assert np.allclose(a, b, atol=1e-4)
        assert np.allclose(np.sum(b**2, 1), 1, atol=1e-6)
        cost.append((slow, fast))
    assert cost[0][0] < 1.5 * cost[0][1]
    assert cost[2][0] > 7 * cost[2][1]
    assert cost[2][1] < 1.1 * cost[1][1]
