"""Арнольд, §10: похідна вздовж поля, комутатор, перші інтеграли; задачі."""

import math

import numpy as np
import pytest

from mathkit.core import first_integrals as F
from mathkit.core.ode import kepler, kepler_invariants
from mathkit.core.pushforward import push_vector
from mathkit.core.rectification import transition

RNG = np.random.default_rng(10)


def test_problem1_hamiltonian_derivative():
    def h(z):
        return z[1] ** 2 / 2 + z[0] ** 4 - z[0] * z[1]

    def v(z):
        return np.array([z[1] - z[0], -(4 * z[0] ** 3 - z[1])])

    for z in RNG.normal(size=(5, 2)):
        assert F.lie_derivative(h, v, z) == pytest.approx(0, abs=1e-7)


def test_partial_derivative_depends_on_other_coordinates():
    # f = y; у координатах (x, z = x + y) маємо f = z − x
    x, z, h = 0.3, 1.1, 1e-6
    assert ((z - (x + h)) - (z - (x - h))) / (2 * h) == pytest.approx(-1)


def test_naturality():
    def g(p):
        return np.array([p[0] + 0.3 * np.sin(p[1]), p[1] + 0.2 * p[0] ** 2])

    def f(p):
        return p[0] * p[1] + p[1] ** 2

    def v(p):
        return np.array([1 + p[1], p[0]])

    x = np.array([0.4, -0.2])
    # f∘g уздовж v дорівнює f уздовж g_*v
    left = F.lie_derivative(lambda p: f(g(p)), v, x)
    w = push_vector(g, x, v(x))
    assert left == pytest.approx(F.lie_derivative(f, lambda _: w, g(x)), abs=1e-6)


def test_bracket_properties():
    def a(p):
        return np.array([p[1], -np.sin(p[0])])

    def b(p):
        return np.array([p[0] ** 2, p[0] * p[1]])

    def c(p):
        return np.array([1 + p[1] ** 2, np.cos(p[0])])

    x = np.array([0.5, 0.7])
    assert np.allclose(F.bracket(lambda _: np.array([1.0]), lambda p: p, [0.3]), [1])
    assert np.allclose(F.bracket(a, b, x), -F.bracket(b, a, x))
    total = sum(
        F.bracket(lambda p, u=u, v=v: F.bracket(u, v, p), w, x)
        for u, v, w in ((a, b, c), (b, c, a), (c, a, b))
    )
    assert np.allclose(total, 0, atol=1e-3)


def test_problem8_rotations_sign():
    al, be, x = RNG.normal(size=(3, 3))
    got = F.bracket(lambda p: np.cross(al, p), lambda p: np.cross(be, p), x)
    assert np.allclose(got, -np.cross(np.cross(al, be), x), atol=1e-7)


def test_problem7_loops():
    def shift(t, p):
        return np.array([p[0] + t, p[1]])

    def shear(t, p):
        return np.array([p[0], p[1] + t * p[0]])

    def scale(t, p):
        return np.array([p[0], p[1] * math.exp(t)])

    x = np.array([0.7, 0.2])
    for eps in (0.1, 0.05):
        assert np.allclose(F.loop_defect(shift, shear, x, eps) / eps**2, [0, 1])
        assert np.allclose(F.loop_defect(shift, scale, x, eps), 0)
    assert np.allclose(
        F.bracket(lambda _: np.array([1.0, 0]), lambda p: np.array([0, p[0]]), x), [0, 1]
    )


def test_first_integrals_of_nodes_and_saddles():
    def saddle(p):
        return np.array([p[0], -2 * p[1]])

    for p in RNG.normal(size=(5, 2)):
        assert F.lie_derivative(lambda q: q[0] ** 2 * q[1], saddle, p) == pytest.approx(0, abs=1e-6)
    # промені: неперервна функція, стала вздовж них, дорівнює своєму значенню в нулі
    s = np.exp(-np.arange(0, 40, 5.0))
    assert np.hypot(3 * s[-1], 4 * s[-1]) < 1e-13


def test_central_fields():
    z = transition(kepler, np.array([1.0, 0, 0.2, 1.1]), 0, 9, 6000)
    start = np.array([1.0, 0, 0.2, 1.1])
    assert np.allclose(kepler_invariants(z), kepler_invariants(start), atol=1e-9)

    def spring3(_, w):
        return np.concatenate([w[3:], -np.linalg.norm(w[:3]) * w[:3]])

    w0 = np.array([1.0, 0.2, -0.3, 0.1, 0.8, 0.5])
    w = transition(spring3, w0, 0, 5, 4000)
    assert np.allclose(np.cross(w[:3], w[3:]), np.cross(w0[:3], w0[3:]), atol=1e-8)


def test_time_dependent_integral():
    # ẋ = −x + t: (x − t + 1)eᵗ стала вздовж розв'язків
    x = transition(lambda t, x: -x + t, np.array([0.4]), 0, 2, 2000)
    assert (x[0] - 2 + 1) * math.exp(2) == pytest.approx(1.4, abs=1e-8)


def test_balanced_layers():
    # градієнтний потік дволанкової лінійної мережі зберігає W₁W₁ᵀ − W₂ᵀW₂
    target = RNG.normal(size=(2, 3))
    w = np.concatenate([RNG.normal(size=12), RNG.normal(size=8)])

    def field(_, w):
        a, b = w[:12].reshape(4, 3), w[12:].reshape(2, 4)
        g = b @ a - target
        return -np.concatenate([(b.T @ g).ravel(), (g @ a.T).ravel()])

    def balance(w):
        a, b = w[:12].reshape(4, 3), w[12:].reshape(2, 4)
        return a @ a.T - b.T @ b

    end = transition(field, w, 0, 3, 4000)
    assert np.allclose(balance(end), balance(w), atol=1e-8)
    assert np.abs(end - w).max() > 0.1


def test_task_asteroid():
    speed, mu, earth = 10.0, 398600.0, 6371.0
    near = F.closest_approach(10_000, speed)
    assert near == pytest.approx(6779, abs=2)
    assert F.capture_distance(earth, speed) == pytest.approx(9559, abs=3)
    assert F.closest_approach(F.capture_distance(earth, speed), speed) == pytest.approx(earth)
    # пряме інтегрування
    unit = mu / speed**2
    z = np.array([-400.0, 10_000 / unit, math.sqrt(1 + 2 / 400), 0.0])
    r = []
    t = 0.0
    while t < 800:
        h = 0.004 * np.hypot(z[0], z[1]) ** 1.5 if np.hypot(z[0], z[1]) < 40 else 1.0
        z, t = transition(kepler, z, 0, h, 1), t + h
        r.append(np.hypot(z[0], z[1]))
    assert min(r) * unit == pytest.approx(near, rel=0.02)
    assert F.capture_distance(earth, 2.0) / earth == pytest.approx(5.7, abs=0.05)


def test_task_shield():
    need = F.rigidity(1.0)
    assert need == pytest.approx(5.66, abs=0.01)
    assert need / 5 == pytest.approx(1.13, abs=0.01)
    for angle, factor in ((0.0, 1.0), (math.radians(30), 0.5), (math.radians(-30), 1.5)):
        width = need / 5 * factor
        stopped = F.layer_path(angle, 5 / need, width * 1.03)
        passed = F.layer_path(angle, 5 / need, width * 0.97)
        assert stopped[0, -1] < 0 < width < passed[0, -1]


def test_task_integrators():
    h = 2 * math.pi / 100
    euler = F.discrete_oscillator(h, 1000, symplectic=False)
    good = F.discrete_oscillator(h, 1000, symplectic=True)
    energy = (euler**2).sum(axis=0)
    assert energy[-1] == pytest.approx((1 + h * h) ** 1000) and energy[-1] == pytest.approx(
        51.4, abs=0.3
    )
    x, p = good
    assert np.allclose(x * x + p * p - h * x * p, 1)
    assert np.abs((good**2).sum(axis=0) - 1).max() < 0.07


def test_task_phone():
    inertia = F.box_inertia(150, 72, 8)
    assert np.argsort(inertia).tolist() == [0, 1, 2]
    rate = F.flip_rate(inertia)
    assert rate == pytest.approx(0.781, abs=0.001)
    omega = 4 * math.pi
    assert math.log(math.degrees(1)) / (rate * omega) == pytest.approx(0.412, abs=0.002)
    w = np.array([math.radians(1), 1.0, 0.0]) * omega
    field, flipped = F.euler_top(inertia), None
    z = w
    for k in range(400):
        z = transition(field, z, 0, 0.0025, 4)
        if z[1] < 0 and flipped is None:
            flipped = 0.0025 * (k + 1)
    assert 0.3 < flipped < 0.7
    assert (inertia * z**2).sum() == pytest.approx((inertia * w**2).sum(), rel=1e-6)
    assert ((inertia * z) ** 2).sum() == pytest.approx(((inertia * w) ** 2).sum(), rel=1e-6)
