"""Арнольд, §29: φ = g^t c(t), ċ = (g^t)⁻¹h; осцилятор; задачі про будинок, перигелій, рейтинги, годинник."""

import math

import numpy as np
import pytest
from hypothesis import given, settings
from hypothesis import strategies as st
from scipy.integrate import solve_ivp

from mathkit.core import variation_of_constants as C


@settings(max_examples=15, deadline=None)
@given(st.integers(0, 10_000), st.integers(1, 3))
def test_formula_with_variable_coefficients(seed, n):
    rng = np.random.default_rng(seed)
    a, b = rng.normal(size=(2, n, n))
    p, q, start = rng.normal(size=(3, n))

    def field(t):
        return a + b * math.sin(2 * t)

    def push(t):
        return p + q * np.cos(3 * np.asarray(t))[..., None]

    t = np.linspace(0, 1.5, 3001)

    def rate(s, y):
        g = y[: n * n].reshape(n, n)
        x = y[n * n :]
        return np.concatenate([(field(s) @ g).ravel(), field(s) @ x + push(s)])

    s = solve_ivp(
        rate, (0, 1.5), np.concatenate([np.eye(n).ravel(), start]), t_eval=t, rtol=1e-10, atol=1e-12
    )
    flow = s.y[: n * n].T.reshape(-1, n, n)
    got = C.forced(flow, push(t), t, start)
    assert np.allclose(got, s.y[n * n :].T, atol=1e-4 * (1 + np.abs(got).max()))


def test_oscillator_answer():
    # задача 1, с. 269: f = sin t — резонанс, x = (sin t − t cos t)/2
    t = np.linspace(0, 20, 20_001)
    x = C.forced(C.rotation(1.0, t), np.stack([0 * t, np.sin(t)], 1), t, [0, 0])
    assert np.allclose(x[:, 0], (np.sin(t) - t * np.cos(t)) / 2, atol=1e-5)


def test_constants_rest_without_force():
    t = np.linspace(0, 10, 101)
    c = C.constants(C.rotation(2.0, t), np.zeros((101, 2)), t, [1.0, -3])
    assert np.allclose(c, [1, -3])


def test_task_quake():
    t = np.linspace(0, 30, 6001)
    ground = C.quake(t)
    # інтеграл Дюамеля проти прямого розв'язування
    w, z = 2 * math.pi / 0.5, 0.05
    s = solve_ivp(
        lambda s, y: [y[1], -2 * z * w * y[1] - w * w * y[0] - np.interp(s, t, ground)],
        (0, 15),
        [0, 0],
        t_eval=t[:3001:50],
        rtol=1e-8,
        atol=1e-10,
        max_step=0.02,
    )
    assert np.allclose(C.building(0.5, z, t, ground)[:3001:50], s.y[0], atol=2e-4)
    assert np.abs(ground).max() == pytest.approx(1.96, abs=0.01)
    fine = np.linspace(0, 30, 24_001)
    assert C.spectrum([0.02], z, fine, C.quake(fine))[0] == pytest.approx(1.96, rel=0.03)
    half, isolated = C.spectrum([0.5, 3.0], z, t, ground)
    assert half == pytest.approx(5.94, abs=0.05)
    assert isolated < 0.15
    soft = C.spectrum([0.71], 0.2, t, ground)[0]
    assert C.spectrum([0.71], 0.02, t, ground)[0] / soft == pytest.approx(10.3 / 2.74, rel=0.03)


def test_task_perihelion():
    assert C.perihelion_shift(5.7909e10, 0.20563, 87.969) == pytest.approx(42.98, abs=0.02)
    assert C.perihelion_shift(1.49598e11, 0.016709, 365.256) == pytest.approx(3.84, abs=0.01)
    for small in (0.01, 0.003):
        phi, u, du = C.orbit(small, 0.2, 10)
        c1, c2 = C.elements(phi, u, du)
        angle = math.atan2(c2[-1], c1[-1])
        assert angle == pytest.approx(2 * math.pi * 10 * small, rel=6 * small)
        assert math.hypot(c1[-1], c2[-1]) == pytest.approx(0.2, rel=0.02)


@settings(max_examples=30, deadline=None)
@given(st.integers(0, 10_000))
def test_task_decay_board(seed):
    rng = np.random.default_rng(seed)
    events = sorted(
        (float(t), int(k))
        for t, k in zip(rng.uniform(0, 72, 300), rng.integers(0, 25, 300), strict=True)
    )
    board = C.DecayBoard(25, math.log(2) / 6)
    for t, k in events:
        board.hit(t, k)
    for now in (72.0, 100.0):
        want = C.naive_scores(events, 25, math.log(2) / 6, now)
        assert np.allclose(board.scores(now), want)
        assert board.top(10) == list(np.argsort(-want)[:10])
    assert board.writes == 300
    # звичайний float вистачило б на 1024 півперіоди
    assert 1024 * 6 / 24 == 256


def test_task_clock():
    assert C.clock_error(1e4, math.radians(10)) == pytest.approx(0.76, abs=0.005)
    assert C.clock_error(1e4, 0.0) == 0
    for deg in (-20, 0, 10):
        shift = C.clock_run(1e4, math.radians(deg), 400)[-1]
        assert shift == pytest.approx(-math.pi / 1e4 * math.tan(math.radians(deg)), abs=1e-7)


def test_state_space_layer():
    a, b = np.array([[-0.2, 1.0], [-1.0, -0.2]]), np.array([[0.0], [1.0]])
    e, f = C.ssm_step(a, b, 0.5)
    fine_e, fine_f = C.ssm_step(a, b, 0.05)
    x = np.zeros(2)
    for _ in range(10):
        x = fine_e @ x + fine_f[:, 0]
    assert np.allclose(x, f[:, 0])
    assert np.allclose(f, np.linalg.solve(a, (e - np.eye(2)) @ b))
