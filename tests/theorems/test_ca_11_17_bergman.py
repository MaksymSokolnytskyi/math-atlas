"""Шабат, ч. 2, §17: кернфункція, метрика Бергмана, інваріант кулі й бікруга, межова поведінка; задачі."""

import math

import numpy as np
import pytest
from hypothesis import given, settings
from hypothesis import strategies as st

from mathkit.core import bergman_kernel as B

seeds = st.integers(0, 10_000)
quick = settings(max_examples=25, deadline=None)


def board(t):
    return 1 + 0.22 * np.cos(2 * t) + 0.1 * np.cos(3 * t + 1)


@pytest.fixture(scope="module")
def plate():
    return B.Region(board, 45)


@pytest.fixture(scope="module")
def disc():
    return B.Region(lambda t: 1 + 0 * t, 60)


def inside(rng, size):
    z = rng.normal(size=2) + 1j * rng.normal(size=2)
    return size * z / np.linalg.norm(z)


def test_series_gives_the_closed_formula(disc):
    z, a = np.array([0.3 + 0.2j, -0.5]), 0.4j
    assert np.allclose(disc.kernel(z, a), 1 / np.pi / (1 - z * np.conj(a)) ** 2)


@quick
@given(seeds)
def test_kernel_reproduces_and_bounds(seed):
    """(12) і (17): інтеграл від fK дає f, а |f(z)|² ≤ K(z)‖f‖²."""
    rng = np.random.default_rng(seed)
    s, w = np.polynomial.legendre.leggauss(20)
    t = 2 * np.pi * np.arange(80) / 80
    r = (s[:, None] + 1) / 2
    z = r * np.exp(1j * t)
    weight = w[:, None] / 2 * r * 2 * np.pi / 80
    c = rng.normal(size=6) + 1j * rng.normal(size=6)
    a = 0.4 * np.exp(1j * rng.uniform(0, 6.3))
    f = np.polyval(c, z)
    assert np.isclose(
        np.sum(weight * f / np.pi / (1 - a * np.conj(z)) ** 2), np.polyval(c, a), atol=1e-6
    )
    assert abs(np.polyval(c, a)) ** 2 <= np.sum(weight * abs(f) ** 2) / np.pi / (
        1 - abs(a) ** 2
    ) ** 2 * (1 + 1e-9)


def test_transformation_law(plate, disc):
    """(5) на с. 560: K* = K/|f′|², а не K|f′|² — перевірка на розтягу вдвічі."""
    double = B.Region(lambda t: 2 + 0 * t, 20)
    assert np.isclose(double.kernel(0.6, 0.6).real, disc.kernel(0.3, 0.3).real / 4)


@quick
@given(seeds, st.floats(0, 0.8))
def test_metric_formula_for_the_ball(seed, size):
    z = inside(np.random.default_rng(seed), size)
    g = B.metric(B.ball_kernel, z)
    left = 1 - size**2
    assert np.allclose(
        g, 3 * (np.eye(2) / left + np.outer(np.conj(z), z) / left**2), rtol=1e-3, atol=1e-2
    )


@quick
@given(seeds, st.floats(0, 0.6))
def test_ball_and_bidisc_are_not_equivalent(seed, size):
    """Число det g/K стале в кожній області: 9π²/2 і 4π²."""
    z = inside(np.random.default_rng(seed), size)
    assert np.isclose(B.invariant(B.ball_kernel, z), 4.5 * np.pi**2, rtol=1e-3)
    assert np.isclose(B.invariant(B.polydisc_kernel, z), 4 * np.pi**2, rtol=1e-3)


def test_boundary_limit_depends_on_direction():
    """с. 568–569: |z − ζ|^{n+1}K(z) має границю n!κ/(4πⁿ) лише вздовж нормалі."""
    for angle in (0, 0.6, 1.2):
        z = 1 - 1e-5 * np.exp(1j * angle)
        value = abs(z - 1) ** 2 * B.ball_kernel([z], [z]).real
        assert np.isclose(value, 1 / (4 * np.pi * math.cos(angle) ** 2), rtol=1e-3)
    d = 1e-5
    point = [1 - d, 0]
    assert np.isclose(d**3 * B.ball_kernel(point, point).real, 2 / (4 * np.pi**2) / 2, rtol=1e-3)


def test_problem_ten_needs_power_p():
    """с. 570, задача 10: для f(z) = z і p = 1,5 нерівність з |z|² хибна."""
    assert 0.5**1.5 > 0.5**2


def test_square_radius():
    square = B.Region(lambda t: 1 / np.maximum(abs(np.cos(t)), abs(np.sin(t))), 40, 800)
    assert np.isclose(1 / np.sqrt(np.pi * square.kernel(0, 0).real), 1.0787, atol=1e-4)


def test_task_chip(plate):
    t = np.linspace(0, 2 * np.pi, 24)
    for a in (0.1, 0.35 + 0.1j, -0.5 - 0.2j):
        assert np.allclose(abs(plate.riemann(board(t) * np.exp(1j * t), a)), 1, atol=2e-3)
    z = board(t) * np.exp(1j * t) * 0.6
    near = plate.riemann(z, 0.1)
    h = 1e-5
    slope = (plate.riemann(z + h, 0.1) - plate.riemann(z - h, 0.1)) / (2 * h)
    across = (plate.riemann(z + 1j * h, 0.1) - plate.riemann(z - 1j * h, 0.1)) / (2j * h)
    assert np.allclose(slope, across, atol=1e-6) and np.all(abs(near) < 1)
    radius = lambda a: 1 / np.sqrt(np.pi * plate.kernel(a, a).real)  # noqa: E731
    assert np.isclose(radius(-0.07 + 0.04j), 0.927, atol=0.002) and radius(1.0) < 0.5


def test_task_plan():
    x = np.linspace(-1, 1, 201)
    v = np.vander(x, 4, increasing=True)
    w = B.plan(v)
    assert np.isclose(B.spread(v, w, v).max(), 4, atol=1e-2)
    assert np.isclose(w @ B.spread(v, w, v), 4)
    assert np.isclose(B.spread(v, np.full(201, 1 / 201), v).max(), 15.4, atol=0.05)
    for place in (-1, -1 / np.sqrt(5), 1 / np.sqrt(5), 1):
        assert np.isclose(w[abs(x - place) < 0.03].sum(), 0.25, atol=0.01)


def test_task_recover(disc):
    f = lambda z: 1 / (1.3 - z) + 0.3 / (1.2 + z)  # noqa: E731
    s = np.linspace(0, 1, 400, endpoint=False) + 1 / 800
    t = 2 * np.pi * np.arange(400) / 400
    z = s[:, None] * np.exp(1j * t)
    norm = np.sqrt(np.sum(abs(f(z)) ** 2 * s[:, None]) * 2 * np.pi / 400 / 400)
    assert 1.5 < norm < 6
    points = np.linspace(-0.6, 0.6, 7)
    where = np.linspace(-0.9, 0.9, 37)
    guess, error = B.recover(points, f(points), where, 6)
    assert np.all(abs(guess - f(where)) <= error + 1e-6)
    assert error[np.isclose(where, 0.5)] < 0.02 < 2 < error[-1]


@quick
@given(st.floats(-3, 3), st.floats(-3, 3))
def test_task_barrier(p, q):
    a = np.array([[-1, 0], [0, -1], [1, 2], [3, 1], [1, 1]], float)
    b = np.array([0, 0, 8, 9, 5.0])
    path = B.interior(a, b, [-3, -4], [0.5, 0.5])
    assert np.allclose(path[-1], (2, 3), atol=1e-5) and np.all(path @ a.T < b)
    scale = np.diag([10.0**p, 10.0**q])
    other = B.interior(
        a @ np.linalg.inv(scale), b, np.array([-3, -4]) @ np.linalg.inv(scale), scale @ [0.5, 0.5]
    )
    assert len(other) == len(path) and np.allclose(other @ np.linalg.inv(scale), path, atol=1e-5)
