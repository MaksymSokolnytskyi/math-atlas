"""Арнольд, §8: рівняння вищих порядків, різниці, системи, космонавт, Клеро й Лежандр; задачі."""

import math

import numpy as np
import pytest

from mathkit.core import higher_order as H
from mathkit.core.ode import residual, rk4
from mathkit.core.rectification import transition


def test_thm_companion():
    field = H.companion(lambda _, z: -z[0])
    _, z = rk4(field, 0, [0, 1], 2, 2000)
    assert np.allclose(z[-1], [math.sin(2), math.cos(2)])
    # x''' = −x' має розв'язками 1, cos t, sin t
    _, z = rk4(H.companion(lambda _, z: -z[1]), 0, [3, 1, -2], 2, 2000)
    assert z[-1, 0] == pytest.approx(1 + math.sin(2) + 2 * math.cos(2))


def test_problem_differences():
    table = H.differences([k**3 for k in range(8)])
    assert set(table[3]) == {6} and set(table[4]) == {0}
    assert [H.newton_forward([0, 0, 2], k) for k in range(8)] == [k * k - k for k in range(8)]


def test_problem1_order_at_least_four():
    # t і sin t збігаються з похідними до другого порядку, третя — інша
    assert [0, 1, 0] == [round(v, 12) for v in (math.sin(0), math.cos(0), -math.sin(0))]
    _, z = rk4(H.companion(lambda _, z: -z[2]), 0, [0, 1, 0, -1], 3, 3000)
    assert z[-1, 0] == pytest.approx(math.sin(3))
    _, z = rk4(H.companion(lambda _, z: -z[2]), 0, [0, 1, 0, 0], 3, 3000)
    assert z[-1, 0] == pytest.approx(3)


def test_problem3_singular_equation():
    t = np.linspace(-1, 1, 9)
    assert np.allclose(2 * t**2, t**2 * 2)
    # перше наближення впливу опору: відставання εh/(3g)
    g, h, eps = 9.81, 20.0, 1e-3
    fall = math.sqrt(2 * h / g)
    z = transition(
        lambda _, z: np.array([z[1], -g - eps * z[1]]), np.array([h, 0.0]), 0, fall, 2000
    )
    assert z[0] / (g * fall) == pytest.approx(eps * h / (3 * g), rel=1e-3)


def test_problem3_blow_up():
    # ẍ = x²: x = 6/(1 − t)² доходить до нескінченності за час 1
    assert (
        residual(
            lambda t: 6 / (1 - t) ** 2,
            lambda t, x: 12 / (1 - t) ** 3 + 0 * x,
            np.linspace(0, 0.6, 9),
        )
        < 1e-4
    )
    t = 0.4
    assert 36 / (1 - t) ** 4 == pytest.approx((6 / (1 - t) ** 2) ** 2)


def test_problem_coriolis():
    assert 1000 * H.coriolis_deflection(10, math.radians(60)) == pytest.approx(0.35, abs=0.01)
    g, spin, lat = 9.81, 7.292e-5, math.radians(60)
    omega = spin * np.array([0, math.cos(lat), math.sin(lat)])  # схід, північ, угору

    def field(_, z):
        return np.concatenate([z[3:], np.array([0, 0, -g]) + 2 * np.cross(z[3:], omega)])

    z = transition(field, np.zeros(6), 0, math.sqrt(20 / g), 500)
    assert z[0] == pytest.approx(H.coriolis_deflection(10, lat), rel=1e-4)


def test_shaft_orbit():
    # шахта вздовж радіуса, однорідна Земля: гармонічний рух з періодом близького супутника
    minutes = 2 * math.pi * math.sqrt(6.371e6 / 9.81) / 60
    assert minutes == pytest.approx(84.4, abs=0.1)
    semi_minor = 7.292e-5 * 6.371e6 * math.sqrt(6.371e6 / 9.81)
    assert semi_minor / 1000 == pytest.approx(374, abs=2)
    z = H.shaft_orbit(np.linspace(0, 1, 5), 0.2)
    assert np.allclose(z[0] ** 2 + (z[1] / 0.2) ** 2, 1)


def test_problem2_leonov():
    v, t = 1e-3, np.linspace(0, 2 * math.pi, 9)
    first = H.relative_motion(t, radial=-v)
    assert np.allclose(first, [-v * np.sin(t), 2 * v * (1 - np.cos(t))])
    for k, s in enumerate(t[1:], 1):
        z = transition(H.orbit_field, np.array([1.0, 0, -v, 1.0]), 0, s, 2000)
        assert np.allclose([z[0] - 1, z[1] - s], first[:, k], atol=12 * v**2)
    push = H.relative_motion(3.0, along=v)
    z = transition(H.orbit_field, np.array([1.0, 0, 0, 1 + v]), 0, 3.0, 2000)
    assert np.allclose([z[0] - 1, z[1] - 3.0], push, atol=40 * v**2)


def test_clairaut():
    t = np.linspace(0.3, 3, 9)
    assert np.allclose(t * t - t**2 / 2, t**2 / 2)
    # x = tẋ − ẋ³: огинаюча 4t³ = 27x²
    p = np.linspace(-1, 1, 9)
    e = H.clairaut_envelope(lambda p: 3 * p**2, lambda p: p**3, p)
    assert np.allclose(4 * e[0] ** 3, 27 * e[1] ** 2)
    # дотик прямих до огинаючої
    for q in (0.4, 0.9):
        h = 1e-5
        a, b = (H.clairaut_envelope(lambda p: 3 * p**2, lambda p: p**3, q + s) for s in (-h, h))
        assert (b[1] - a[1]) / (b[0] - a[0]) == pytest.approx(q, abs=1e-6)


def test_problem2_square_equals_time():
    # x = 2p³/3 − C, t = p²: (x + C)² = 4t³/9 і dx = p dt
    p = np.linspace(-1.2, 1.2, 9)
    assert np.allclose((2 * p**3 / 3) ** 2, 4 * p**6 / 9)
    assert np.allclose(2 * p**2, p * 2 * p)


def test_legendre():
    p = np.linspace(-6, 6, 4801)
    t = np.linspace(-1.5, 1.5, 7)
    for a in (1.5, 2.0, 3.0):
        b = a / (a - 1)
        assert np.allclose(H.legendre(p, np.abs(p) ** a / a, t), np.abs(t) ** b / b, atol=1e-5)
    f = np.cosh(p)
    s = np.linspace(-150, 150, 60001)
    assert np.allclose(H.legendre(s, H.legendre(p, f, s), t), np.cosh(t), atol=1e-3)


def test_task_docking():
    period = 92 * 60
    v = -10_000 / (3 * period)
    assert v == pytest.approx(-0.604, abs=0.001)
    omega = 2 * math.pi / period
    r, s = H.relative_motion(2 * math.pi, along=v) / omega
    assert s == pytest.approx(10_000) and abs(r) < 1e-9
    lowest = 4 * v / omega
    assert lowest == pytest.approx(-2122, abs=2)
    # якщо натомість додати ходу, відставання росте
    assert H.relative_motion(2 * math.pi, along=0.604)[1] < 0


def test_task_ladder():
    flat = H.longest_ladder(1.2, 0.9)
    assert flat == pytest.approx(2.96, abs=0.005)
    assert math.hypot(flat, 2.5) == pytest.approx(3.87, abs=0.01)
    angle = np.linspace(0.05, 1.52, 4001)
    assert (1.2 / np.sin(angle) + 0.9 / np.cos(angle)).min() == pytest.approx(flat, abs=1e-5)
    # огинаюча — астроїда
    p = np.linspace(-3, -0.2, 9)
    e = H.clairaut_envelope(lambda p: (1 + p**2) ** -1.5, lambda p: p / np.sqrt(1 + p**2), p)
    assert np.allclose(np.abs(e[0]) ** (2 / 3) + np.abs(e[1]) ** (2 / 3), 1)


def test_task_navigation():
    bias = 1e-4 * 9.81
    assert H.schuler_error(3600.0, bias) / 1000 == pytest.approx(0.79, abs=0.01)
    assert bias * 3600**2 / 2 / 1000 == pytest.approx(6.36, abs=0.01)
    assert H.schuler_error(np.linspace(0, 36000, 3001), bias).max() / 1000 == pytest.approx(
        1.274, abs=0.002
    )
    z = transition(
        lambda _, z: np.array([z[1], bias - 9.81 / 6.371e6 * z[0]]), np.zeros(2), 0, 3600, 2000
    )
    assert z[0] == pytest.approx(H.schuler_error(3600.0, bias), rel=1e-6)


def test_task_galileo():
    g, h = 9.81, 56.0
    lag = []
    for mass in (45.0, 0.45):
        k = H.drag_rate(mass)
        t0 = math.sqrt(2 * h / g)
        first = k * g * t0**3 / 12
        assert H.fall_time(h, k) - t0 == pytest.approx(first, rel=0.03)
        lag.append(first)
    assert lag[1] - lag[0] == pytest.approx(0.028, abs=0.001)
    assert (lag[1] - lag[0]) * math.sqrt(2 * g * h) == pytest.approx(0.92, abs=0.03)
