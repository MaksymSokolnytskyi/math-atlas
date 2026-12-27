"""Арнольд, §7: випрямлення, ряди Ньютона, залежність від початкових умов і параметрів, продовження; задачі."""

import math

import numpy as np
import pytest

from mathkit.core import rectification as W
from mathkit.core.ode import residual, rk4
from mathkit.core.pushforward import jacobian, push_vector

RNG = np.random.default_rng(7)


def test_problem1_local_straightening():
    t = np.linspace(-0.5, 0.5, 9)
    for c in (-0.4, 0.3):
        assert np.allclose((c + t**2 / 2) - t**2 / 2, c)
        x = c / (1 - c * t)
        assert np.allclose(x / (1 + t * x), c)


def test_problem3_planes_that_no_surface_touches():
    def alpha(x):
        return np.array([x[1], 0.0, 1.0])

    assert W.contact_defect(alpha, np.array([0.3, -1.2, 2.0])) == pytest.approx(-1)

    def exact(x):
        return np.array([x[1], x[0], 1.0])

    assert W.contact_defect(exact, np.array([0.3, -1.2, 2.0])) == pytest.approx(0, abs=1e-8)


def test_problem4_no_global_straightening():
    ts = np.linspace(-3, 3, 13)
    assert residual(lambda t: W.two_branches(t, 0.2), lambda t, x: -2 * t * x**2, ts) < 1e-5
    # сусідні розв'язки наближаються до обох гілок x = 1/t² водночас
    for t in (-1.0, 1.0):
        assert W.two_branches(t, 1e-6) == pytest.approx(1, abs=1e-5)
    assert W.two_branches(0.0, 1e-6) > 1e5


def test_problem6_time_preserving():
    ts, x = rk4(lambda t, x: x + t, 0, 0.4, 2, 2000)
    assert np.allclose(W.straighten_affine(ts, x[:, 0]), 1.4)


def test_thm_newton_series():
    assert np.allclose(
        W.newton_coefficients({(0, 1): 1.0}, 1.0, 8), [1 / math.factorial(k) for k in range(9)]
    )
    assert np.allclose(
        W.newton_coefficients({(0, 2): 1.0}, 0.5, 6), [0.5 ** (k + 1) for k in range(7)]
    )
    # ẋ = x² + t, порівняння з RK4
    c = W.newton_coefficients({(0, 2): 1.0, (1, 0): 1.0}, 0.2, 14)
    _, x = rk4(lambda t, x: x**2 + t, 0, 0.2, 0.7, 2000)
    assert np.polyval(c[::-1], 0.7) == pytest.approx(x[-1, 0], abs=1e-6)


def test_cor4_problems_on_variations():
    h = 1e-4

    def ends(field, start, t):
        return (
            W.transition(field, start(h), 0, t, 2000) - W.transition(field, start(-h), 0, t, 2000)
        ) / (2 * h)

    got = ends(lambda t, x: x**2 + x * np.sin(t), lambda a: np.array([a]), 2.0)
    assert got[0] == pytest.approx(math.exp(1 - math.cos(2)), abs=1e-6)
    got = ends(lambda _, z: np.array([z[1], -np.sin(z[0])]), lambda a: np.array([a, 0.0]), 2.0)
    assert got[0] == pytest.approx(math.cos(2), abs=1e-6)
    # y = ε e^{x−1}/x для узагальненої системи Лотки — Вольтерри
    eps = 1e-6
    _, y = rk4(lambda x, y: y * (x - 1) / (x * (1 - y * (2 + x))), 1, eps, 2, 2000)
    assert y[-1, 0] / eps == pytest.approx(math.e / 2, abs=1e-4)


def test_problem4_soft_pendulum_expansion():
    a, t = 0.05, 2.0
    z = W.transition(lambda _, z: np.array([z[1], -(z[0] ** 3)]), np.array([0.0, a]), 0, t, 2000)
    assert z[0] == pytest.approx(a * t - a**3 * t**5 / 20, abs=1e-6)
    assert abs(z[0] - a * t) > 1e-5


def test_cor5_transition_maps():
    z = RNG.normal(size=(2, 10)) * 0.5
    whole = W.transition(W.driven, z, 0, 3)
    assert np.allclose(
        whole, W.transition(W.driven, W.transition(W.driven, z, 0, 1.2), 1.2, 3), atol=1e-7
    )
    # g_0^{kT+s} = g_0^s A^k, а не A^k g_0^s
    period, s = 2 * math.pi, 1.0
    once = W.transition(W.driven, z, 0, period, 1500)
    right = W.transition(W.driven, once, 0, s)
    assert np.allclose(W.transition(W.driven, z, 0, period + s, 2000), right, atol=1e-6)
    wrong = W.transition(W.driven, W.transition(W.driven, z, 0, s), 0, period, 1500)
    assert np.abs(wrong - right).max() > 0.05


def test_cor6_parameters():
    h, t = 1e-4, 1.5

    def logistic(a):
        return W.transition(lambda _, x: x * (a - x), np.array([1.0]), 0, t, 2000)[0]

    assert (logistic(1 + h) - logistic(1 - h)) / (2 * h) == pytest.approx(
        1 - math.exp(-t), abs=1e-6
    )

    def torque(a):
        return W.transition(
            lambda _, z: np.array([z[1], a - np.sin(z[0])]), np.zeros(2), 0, t, 2000
        )[0]

    assert (torque(h) - torque(-h)) / (2 * h) == pytest.approx(1 - math.cos(t), abs=1e-6)


def test_cor7_continuation():
    # ẋ = x² + 1 залишає кожен компакт: x = tg t
    _, x = rk4(lambda _, x: x**2 + 1, 0, 0, 1.5, 6000)
    assert x[-1, 0] == pytest.approx(math.tan(1.5), rel=1e-5)
    # поле напрямів фазових кривих маятника в кільці: крива до межі не доходить
    _, z = rk4(lambda _, z: [z[1], -z[0]], 0, [1.2, 0], 30, 6000)
    r = np.hypot(*z.T)
    assert r.min() > 1 and r.max() < math.sqrt(2)


def test_cor10_box():
    for z in RNG.uniform(-1, 1, size=(8, 2)):
        v = np.array([z[0], 1 - z[0] ** 2])
        assert np.allclose(push_vector(W.straighten_box, z, v), [1, 0], atol=1e-7)
        assert np.allclose(W.unstraighten_box(W.straighten_box(z)), z)
        x = z + np.array([2.0, 0.0])
        first = push_vector(
            lambda q: np.array([np.log(q[0]), q[1] / q[0] ** 2]), x, [x[0], 2 * x[1]]
        )
        assert np.allclose(first, [1, 0], atol=1e-7)
        second = push_vector(lambda q: np.array([q[0], q[1] + np.cos(q[0])]), z, [1, np.sin(z[0])])
        assert np.allclose(second, [1, 0], atol=1e-7)
    assert abs(np.linalg.det(jacobian(W.straighten_box, np.array([0.3, 0.2])))) > 0.1


def test_task_euler():
    exact = W.euler_exact(0.1)
    errors = [abs(W.euler_partial(0.1, n) - exact) for n in range(1, 31)]
    best = int(np.argmin(errors)) + 1
    assert best in (9, 10, 11)
    assert min(errors) == pytest.approx(1.8e-5, rel=0.25)
    assert errors[29] > 1
    h = 1e-4
    slope = (W.euler_exact(0.1 + h) - W.euler_exact(0.1 - h)) / (2 * h)
    assert 0.01 * slope == pytest.approx(0.1 - exact, abs=1e-7)


def test_task_clock():
    for degrees, loss in ((5, 41.1), (4, 26.3)):
        a = math.radians(degrees)
        assert 86400 * (W.pendulum_period(a) / (2 * math.pi) - 1) == pytest.approx(loss, abs=0.1)
        assert 86400 * a**2 / 16 == pytest.approx(loss, abs=0.1)
    # перша поправка теорії збурень: (a³/16)·t·sin t + …
    a, t = 0.05, 10.0
    z = W.transition(lambda _, z: np.array([z[1], -np.sin(z[0])]), np.array([a, 0.0]), 0, t, 6000)
    first = a**3 * (t * math.sin(t) / 16 + (math.cos(t) - math.cos(3 * t)) / 192)
    assert z[0] - a * math.cos(t) == pytest.approx(first, abs=2e-7)


def test_task_smoke():
    wind, side, omega, now = 5.0, 2.0, 2 * math.pi / 600, 130.0
    age = np.array([0.0, 100.0, 450.0])

    def blow(t, _):
        return np.array([wind, side * math.cos(omega * t)])

    for k, a in enumerate(age):
        assert np.allclose(
            W.transition(blow, np.zeros(2), now - a, now),
            W.plume(now, age, wind, side, omega)[:, k],
            atol=1e-6,
        )
    h = 1e-3
    p, q = W.plume(now, np.array([100 - h, 100 + h]), wind, side, omega).T
    slope = (q[1] - p[1]) / (q[0] - p[0])
    assert slope == pytest.approx(side / wind * math.cos(omega * (now - 100)), abs=1e-6)


def test_task_forecast():
    rate = W.lorenz_rate(total=30, count=40)
    assert rate == pytest.approx(0.906, abs=0.05)
    assert math.log(10) / 0.906 == pytest.approx(2.54, abs=0.01)
    assert 1.5 * math.log2(10) == pytest.approx(4.98, abs=0.01)
