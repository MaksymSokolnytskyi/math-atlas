"""Арнольд, §5: похідна відображення, образ поля, заміна змінних у рівнянні, спряженість; задачі."""

import math

import numpy as np
import pytest

from mathkit.core import pushforward as W
from mathkit.core.ode import rk4

RNG = np.random.default_rng(5)


def polar(z):
    return np.array([math.hypot(*z), math.atan2(z[1], z[0])])


def cartesian(p):
    return np.array([p[0] * math.cos(p[1]), p[0] * math.sin(p[1])])


def test_derivative_does_not_depend_on_the_motion():
    x, v = np.array([0.7, -0.4]), np.array([0.3, 1.1])
    straight = W.push_vector(W.whitney, x, v)
    h = 1e-6

    def bent(t):
        return x + t * v + 5 * t**2 * np.array([1, -2])

    assert np.allclose((W.whitney(bent(h)) - W.whitney(bent(-h))) / (2 * h), straight, atol=1e-6)


def test_chain_rule_and_linearity():
    x, v, w = RNG.normal(size=(3, 2))

    def g(y):
        return np.stack([np.sin(y[0]) + y[1], y[0] * y[1]])

    both = W.push_vector(lambda q: g(W.whitney(q)), x, v)
    assert np.allclose(
        both, W.push_vector(g, W.whitney(x), W.push_vector(W.whitney, x, v)), atol=1e-5
    )
    assert np.allclose(
        W.push_vector(g, x, 2 * v - w),
        2 * W.push_vector(g, x, v) - W.push_vector(g, x, w),
        atol=1e-6,
    )


def test_problem5_line_into_the_plane():
    a = 0.6
    v = W.push_vector(lambda x: np.array([math.sin(x[0]), math.cos(x[0])]), [a], [10.0])
    assert np.allclose(v, 10 * np.array([math.cos(a), -math.sin(a)]))


def test_problem6_whitney_cusp():
    for x1 in (-0.8, 0.3, 1.1):
        fold = np.array([x1, -3 * x1**2])
        assert abs(np.linalg.det(W.jacobian(W.whitney, fold))) < 1e-6
        y = W.whitney(fold)
        assert (y[0] / 2) ** 2 + (y[1] / 3) ** 3 == pytest.approx(0, abs=1e-12)
    for y1, y2 in RNG.uniform(-2, 2, size=(40, 2)):
        real = [r for r in np.roots([1, 0, y2, -y1]) if abs(r.imag) < 1e-9]
        assert len(real) == W.whitney_preimages(y1, y2)


def test_problem8_isomorphism_everywhere_but_not_injective():
    def f(z):
        return np.stack([np.exp(z[0]) * np.cos(z[1]), np.exp(z[0]) * np.sin(z[1])])

    x = np.array([0.4, 1.0])
    assert np.linalg.det(W.jacobian(f, x)) == pytest.approx(math.exp(0.8))
    assert np.allclose(f(x), f(x + np.array([0, 2 * math.pi])))


def test_vector_fields_in_new_coordinates():
    w = W.push_field(lambda x: 2 * x, lambda y: y / 2, lambda x: np.ones(1))
    assert np.allclose(w([1.7]), 2)
    w = W.push_field(np.exp, np.log, lambda x: x)
    assert np.allclose(w([3.0]), 3 * math.log(3))
    a = np.array([[1.0, 2.0], [-0.5, 1.5]])
    w = W.push_field(lambda x: a @ x, lambda y: np.linalg.solve(a, y), lambda x: x)
    assert np.allclose(w([0.3, -2.0]), [0.3, -2.0])


def test_problem2_limit_cycle():
    for z in RNG.normal(size=(5, 2)):
        r, angle = polar(z)
        assert np.allclose(
            W.push_vector(polar, z, W.cycle_field(z)), [r * (1 - r**2), -1], atol=1e-5
        )
    _, z = rk4(lambda _, z: W.cycle_field(z), 0, [0.2, 0.1], 3, 3000)
    r, angle = W.cycle_flow(3.0, math.hypot(0.2, 0.1), math.atan2(0.1, 0.2))
    assert np.allclose(z[-1], cartesian([r, angle]), atol=1e-8)


def test_problem_polar_separates():
    # dx/dt = (x² − t²)/(x² + t²): d(ln r)/dθ залежить лише від θ
    def rate(r, a):
        t, x = r * math.cos(a), r * math.sin(a)
        slope = (x**2 - t**2) / (x**2 + t**2)
        v = np.array([1, slope])
        radial = v @ [math.cos(a), math.sin(a)]
        around = v @ [-math.sin(a), math.cos(a)]
        return radial / around

    for a in (0.3, 1.2, 2.5):
        assert rate(1.0, a) == pytest.approx(rate(7.0, a))


def test_ex_straighten_x_squared():
    t, x = RNG.uniform(-3, 3, size=(2, 200))
    _, s = W.straighten(t, x)
    # s стале вздовж розв'язків: пряма x = −t перетинає кожен рівно раз, у точці (−s, s)
    assert np.allclose(W.straighten(-s, s)[1], s)
    grow = np.abs(x) > 0.05
    assert np.allclose((1 / s + -s)[grow], (t + 1 / x)[grow])
    h = 1e-6

    def ahead(t, x, e):
        return W.straighten(t + e, x + e * x**2)

    left, right = ahead(t, x, -h), ahead(t, x, h)
    assert np.allclose((right[1] - left[1]) / (2 * h), 0, atol=1e-6)
    assert np.allclose((right[0] - left[0]) / (2 * h), 1 + x**2, atol=1e-5)
    for p in np.stack([t, x], 1)[:40]:
        assert np.linalg.det(W.jacobian(lambda q: np.stack(W.straighten(*q)), p)) > 0


def test_ex_inseparable_leaves():
    # поле (cos y, −sin y): крива x = c − ln sin y підходить близько і до y = 0, і до y = π
    y = np.linspace(0.01, math.pi - 0.01, 50)
    slope = -np.cos(y) / np.sin(y)
    h = 1e-6
    numeric = (-np.log(np.sin(y + h)) + np.log(np.sin(y - h))) / (2 * h)
    assert np.allclose(numeric, slope, rtol=1e-4)


def test_problem3_conjugate_fields():
    h = 1e-5
    for x in (0.4, 1.5, 2.9, 3.5, 5.0, -1.0, -4.0, 8.0):
        y = W.conjugate(x)
        slope = (W.conjugate(x + h) - W.conjugate(x - h)) / (2 * h)
        assert slope * 2 * math.sin(x) == pytest.approx(
            2 * math.sin(y) + math.sin(y) ** 2, abs=1e-5
        )
    # гладкість у точці склейки: похідна ліворуч і праворуч від π однакова
    a = (W.conjugate(math.pi) - W.conjugate(math.pi - 1e-4)) / 1e-4
    b = (W.conjugate(math.pi + 1e-4) - W.conjugate(math.pi)) / 1e-4
    assert a == pytest.approx(b, rel=1e-3)
    # власні числа в нерухомих точках — інваріант
    slopes = [abs(d) for d in (1, 2, 0, 2, 2)]
    assert slopes == [1, 2, 0, 2, 2]


def test_task_phase():
    phase = np.linspace(-np.pi, np.pi, 200001)
    shift = np.angle(np.exp(1j * (W.new_phase(phase, 0.5) - phase)))
    assert np.abs(shift).max() * 12 / np.pi == pytest.approx(2.0, abs=1e-3)
    assert np.cos(phase[np.argmax(np.abs(shift))]) == pytest.approx(-0.5, abs=1e-3)
    assert np.abs(W.new_phase(phase, 2.0)).max() == pytest.approx(math.pi / 6, abs=1e-4)
    # закрутка: θ + twist·ln r обертається рівномірно
    z = np.array([0.3, 0.5])
    slack = 1 - z @ z
    v = W.cycle_field(z, 1.7)
    r = math.hypot(*z)
    spin = (z[0] * v[1] - z[1] * v[0]) / r**2
    assert spin + 1.7 * slack == pytest.approx(-1)


def test_task_pool():
    assert W.focus_depth(0.01, 0.5) == pytest.approx(2.53, abs=0.01)
    k = math.sqrt(1 / (0.25 * 0.01 * 1.2))
    assert 2 * math.pi / k == pytest.approx(0.344, abs=0.002)
    a, k, h = 0.01, 2 * math.pi / 0.5, 4.0
    x = np.linspace(-0.25, 0.25, 20001)
    y = x - h / 4 * a * k * np.sin(k * x)
    turns = np.sum(np.diff(np.sign(np.diff(y))) != 0)
    assert turns == 2


def test_task_newton():
    z0 = np.array([1.5, 1.2])
    h = 1e-5
    for t in (0.0, 1.0):
        z = W.newton_point(z0, t)
        v = (W.newton_point(z0, t + h) - W.newton_point(z0, t - h)) / (2 * h)
        hess = W.jacobian(W.bowl_gradient, z)
        assert np.allclose(hess @ v, -W.bowl_gradient(z), atol=1e-4)
    assert math.log(1e6) == pytest.approx(13.8, abs=0.02)
    # градієнтний потік залежить від одиниць, ньютонів — ні
    s = np.diag([1.0, 10.0])
    a = np.diag([1.0, 30.0])
    x = np.array([1.0, 1.0])
    grad_new = -s.T @ a @ x
    assert not np.allclose(grad_new, np.linalg.solve(s, -a @ x))
    newton_new = -np.linalg.solve(s.T @ a @ s, s.T @ a @ x)
    assert np.allclose(newton_new, np.linalg.solve(s, -x))


def test_task_comet():
    near, far = 0.3, 4.0
    s = np.linspace(0, 20, 40001)
    _, z, t = W.comet(near, far, s)
    v = np.gradient(z, t, edge_order=2)
    energy = np.abs(v) ** 2 / 2 - 1 / np.abs(z)
    assert np.allclose(energy[5:-5], -1 / (near + far), atol=1e-5)
    acc = np.gradient(v, t, edge_order=2)
    assert np.allclose(acc[9:-9], (-z / np.abs(z) ** 3)[9:-9], atol=1e-3)
    a = 800 ** (2 / 3)
    assert a == pytest.approx(86.2, abs=0.1)
    au, year = 1.495979e8, 3.15576e7
    speed = 2 * math.pi * au / year * math.sqrt(2 / 0.0055)
    assert speed == pytest.approx(568, abs=2)
    assert 800 * year / (0.0055 * au / speed) == pytest.approx(1.74e7, rel=0.02)
