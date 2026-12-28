"""Арнольд, §13: лінеаризація, її інваріантність, лінійні однопараметричні групи; задачі."""

import math

import numpy as np
import pytest
from hypothesis import given
from hypothesis import strategies as st

from mathkit.core import linearization as L
from mathkit.core.rectification import transition


def pendulum(x):
    return np.stack([x[1], -np.sin(x[0])])


def rk(field, z0, t, n=1000):
    return transition(lambda _t, z: field(z), np.asarray(z0, dtype=float), 0, t, n)


def test_pendulum_linearization():
    for k in range(-2, 3):
        a = L.linearize(pendulum, [k * math.pi, 0.0])
        assert np.allclose(a, [[0, 1], [-((-1) ** k), 0]], atol=1e-8)


def test_linearization_is_invariant():
    # y = h(x), h(0) = 0: матриця переходить у HAH⁻¹
    def field(x):
        return np.stack([x[1] + x[0] ** 2, -np.sin(x[0]) + x[0] * x[1]])

    def chart(x):
        return np.stack([x[0] + 2 * x[1] + x[1] ** 2, x[1]])

    def inverse(y):
        return np.stack([y[0] - 2 * y[1] - y[1] ** 2, y[1]])

    def jac(x):
        one, zero = np.ones_like(x[0]), np.zeros_like(x[0])
        return np.array([[one, 2 + 2 * x[1]], [zero, one]])

    image = L.pushforward(field, chart, inverse, jac)
    h = np.array([[1.0, 2.0], [0.0, 1.0]])
    a = L.linearize(field, [0, 0])
    assert np.allclose(L.linearize(image, [0, 0]), h @ a @ np.linalg.inv(h), atol=1e-7)


def test_nonsingular_point_has_no_linearization():
    # v = 1 у координаті y = x + x²/2 — це 1 + x = √(1 + 2y): похідна 1 замість 0
    y = np.array([1e-5, -1e-5])
    w = np.sqrt(1 + 2 * y)
    assert (w[0] - w[1]) / 2e-5 == pytest.approx(1)


def test_flow_derivative_is_linearized_flow():
    # x_ε(t)/ε → ξ(t), похибка порядку ε²
    t = 5.0
    xi = np.array([math.cos(t), -math.sin(t)])
    errors = [np.abs(rk(pendulum, [e, 0], t) / e - xi).max() for e in (0.4, 0.2, 0.1)]
    assert errors[0] / errors[1] == pytest.approx(4, rel=0.1)
    assert errors[1] / errors[2] == pytest.approx(4, rel=0.1)


def test_linearization_can_hide_everything():
    # однакова лінеаризація — обертання, а радіус спадає, стоїть або росте
    def field(a):
        return lambda x: np.stack(
            [-x[1] + a * x[0] * (x**2).sum(0), x[0] + a * x[1] * (x**2).sum(0)]
        )

    for a, r in ((-1, 1 / math.sqrt(4 + 2 * 3)), (0, 0.5), (0.5, 1 / math.sqrt(4 - 3))):
        assert np.allclose(L.linearize(field(a), [0, 0]), [[0, -1], [1, 0]], atol=1e-8)
        assert np.linalg.norm(rk(field(a), [0.5, 0], 3.0)) == pytest.approx(r, rel=1e-6)


@given(st.tuples(*[st.floats(-3, 3)] * 3), st.tuples(*[st.floats(-3, 3)] * 3))
def test_rotation_generator(w, x):
    a = L.cross_matrix(w)
    assert np.allclose(a, -a.T)
    assert np.allclose(a @ np.array(x), np.cross(w, x))


def test_one_parameter_group_solves_linear_equation():
    # g^t — обертання навколо осі (1,1,1): похідна в нулі дає A, рух розв'язує ẋ = Ax
    axis = np.ones(3) / math.sqrt(3)
    k = L.cross_matrix(axis)

    def g(t):
        return np.eye(3) + math.sin(t) * k + (1 - math.cos(t)) * k @ k

    a = (g(1e-5) - g(-1e-5)) / 2e-5
    assert np.allclose(a, k, atol=1e-9)
    x0 = np.array([1.0, 0, 0])
    assert np.allclose(rk(lambda x: a @ x, x0, 2.0), g(2.0) @ x0, atol=1e-8)


def test_exercise_relaxation():
    kf, kb, a0, b0 = 3.0, 0.7, 1.0, 1.6

    def rate(c):
        return kf * (a0 - c) * (b0 - c) - kb * c

    c = min(np.roots([kf, -kf * (a0 + b0) - kb, kf * a0 * b0]).real)
    slope = (rate(c + 1e-6) - rate(c - 1e-6)) / 2e-6
    assert -slope == pytest.approx(L.relaxation_rate(kf, kb, a0 - c, b0 - c), rel=1e-6)


def test_task_plate():
    places = [(21.3, -157.9), (28.9, -118.3)]
    data = np.array([[-54.7, 54.1], [-34.5, 35.4]])
    x = np.array([L.EARTH_KM * L.on_globe(*p) for p in places])
    v = np.array([d @ L.east_north(*p) for d, p in zip(data, places, strict=True)])
    w = L.angular_velocity(x, v)
    lat, lon, size = L.euler_pole(w)
    # ω дивиться в точку, протилежну до 48,7° пн. ш., 78,2° зх. д.: навколо неї плита крутиться за годинником
    assert (-lat, lon - 180) == (pytest.approx(48.7, abs=0.3), pytest.approx(-78.2, abs=0.4))
    assert math.degrees(size) == pytest.approx(0.749, abs=0.004)
    pole = np.cross(v[0], v[1])  # напрям полюса — просто [v₁, v₂]
    assert np.linalg.norm(np.cross(pole / np.linalg.norm(pole), w / size)) < 0.01
    speed = np.linalg.norm(L.plate_velocity(w, 33.7, -118.4))
    assert speed == pytest.approx(45.7, abs=0.3)
    assert 560 / speed == pytest.approx(12.3, abs=0.1)


def test_task_accelerometer():
    v = L.pull_in_voltage(1.0, 2e-6, 1.6e-7)
    assert v == pytest.approx(1.29, abs=0.01)
    u = np.linspace(0, 1, 100001)
    assert u[np.argmax(L.drive(u))] == pytest.approx(1 / 3, abs=1e-5)
    assert L.drive(1 / 3) == pytest.approx(1)
    # жорсткість — похідна повної сили: перевіряємо лінеаризацією
    u0 = 0.2
    c = u0 * (1 - u0) ** 2
    slope = (
        (-(u0 + 1e-6) + c / (1 - u0 - 1e-6) ** 2) - (-(u0 - 1e-6) + c / (1 - u0 + 1e-6) ** 2)
    ) / 2e-6
    assert -slope == pytest.approx(L.stiffness(u0), rel=1e-6)
    s = 0.19 / 2.19
    assert L.stiffness(s) == pytest.approx(0.81)
    assert math.sqrt(L.drive(s)) * v == pytest.approx(0.90, abs=0.01)


def test_task_trawler():
    assert L.metacentric_height(8, 4.8) == pytest.approx(1.45, abs=0.01)
    assert L.metacentric_height(14, 4.8) == pytest.approx(0.47, abs=0.01)
    assert L.critical_load(8, 14, 20) == pytest.approx(29.7, abs=0.05)


def test_task_collision():
    p = [(-100, 60), (140, -20), (40, -120)]
    b, a = L.fit_affine(p, [(-64, 18), (40, 10), (10, -40)])
    assert np.allclose(a, [[0.4, -0.1], [0.1, 0.4]])
    assert np.allclose(np.linalg.solve(a, -b), [40, -20])
    assert 2 / np.trace(a) == pytest.approx(2.5)
