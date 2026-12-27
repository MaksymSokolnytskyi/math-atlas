"""Арнольд, §12: рівні енергії, період, лема Морса, продовження розв'язків, автоколивання; задачі."""

import math

import numpy as np
import pytest

from mathkit.core import conservative as C
from mathkit.core.rectification import transition


def double_well(x):
    return x**4 / 4 - x**2 / 2 + 0.1 * x


def double_slope(x):
    return x**3 - x + 0.1


def test_energy_is_conserved():
    field = C.newton(double_slope)
    z0 = np.array([0.3, 0.9])
    z = transition(field, z0, 0, 20, 8000)

    def energy(z):
        return z[1] ** 2 / 2 + double_well(z[0])

    assert energy(z) == pytest.approx(energy(z0), abs=1e-9)


def test_noncritical_level_is_a_cycle():
    # рух справді періодичний, і період — інтеграл (4)
    e = -0.1
    a, b = C.turning_points(double_well, e, -1.0, 2.0)
    t = C.period(double_well, e, a, b)
    z = transition(C.newton(double_slope), np.array([a, 0.0]), 0, t, 8000)
    assert np.allclose(z, [a, 0], atol=1e-5)
    half = transition(C.newton(double_slope), np.array([a, 0.0]), 0, t / 2, 8000)
    assert half[0] == pytest.approx(b, abs=1e-5)


def test_turning_points_give_up():
    with pytest.raises(ValueError):
        C.turning_points(lambda x: -x, 0.0, 1.0, 5.0)


def test_separatrix_tangents():
    # біля максимуму U сепаратриси мають нахил ±√|U″|
    def u(x):
        return 1 - x**2 + x**3 / 2

    for x in (1e-3, -1e-3):
        v = math.sqrt(2 * (u(0) - u(x)))
        assert v / abs(x) == pytest.approx(math.sqrt(2), rel=1e-3)


def test_morse_and_hadamard():
    def f(x):
        return 1 - np.cos(x) + x**3 / 5

    x = np.linspace(-0.5, 0.5, 1001)
    y = C.morse_coordinate(f, x)
    assert np.allclose(y**2, f(x))
    d = np.diff(y) / np.diff(x)
    assert (d > 0).all() and np.abs(np.diff(d)).max() < 2e-3  # дифеоморфізм без зламу в нулі
    assert d[500] == pytest.approx(math.sqrt(0.5), abs=1e-3)


def test_continuation():
    # U > 0: апріорна оцінка |ẋ| ≤ √(2E₀)
    field = C.newton(lambda x: -np.sin(x))  # U = 1 + cos x ≥ 0
    z = np.array([0.5, 0.7])
    e0 = z[1] ** 2 / 2 + 1 + math.cos(z[0])
    top = 0
    for _ in range(100):
        z = transition(field, z, 0, 0.5, 100)
        top = max(top, abs(z[1]))
    assert top <= math.sqrt(2 * e0)
    # U = −x⁴/2: x = 1/(t − 1)
    z = transition(C.newton(lambda x: -2 * x**3), np.array([-1.0, -1.0]), 0, 0.9, 20000)
    assert z[0] == pytest.approx(-10, rel=1e-5)


def test_pendulum_period():
    for a in (0.1, 1.0, 2.5, 3.0):
        t = C.period(lambda x: -math.cos(x), -math.cos(a), -a, a)
        assert t == pytest.approx(C.pendulum_period(a), rel=1e-5)
    assert C.pendulum_period(0.1) / (2 * math.pi) == pytest.approx(1 + 0.1**2 / 16, abs=1e-6)
    for gap in (1e-3, 1e-6, 1e-9):
        a = math.acos(-(1 - gap))
        assert C.pendulum_period(a) == pytest.approx(2 * math.log(32 / gap), rel=1e-3)


def test_van_der_pol():
    def f2(x, y):
        return y * (1 - x**2)

    def zero(x, y):
        return 0 * x

    for a in (0.5, 1.7, 2.0, 3.0):
        assert C.energy_gain(zero, f2, a) == pytest.approx(math.pi * (a**2 - a**4 / 4), abs=1e-9)
    for start in (0.5, 4.0):
        z = transition(C.van_der_pol(0.05), np.array([start, 0.0]), 0, 200, 20000)
        assert np.hypot(*z) == pytest.approx(2, abs=0.05)
    # формула (5) для одного оберту
    eps, a = 0.01, 1.0
    z = transition(C.van_der_pol(eps), np.array([a, 0.0]), 0, 2 * math.pi, 4000)
    assert (z @ z - a * a) / 2 == pytest.approx(eps * 0.75 * math.pi, abs=5 * eps**2)


def test_problem2_running_pendulum():
    # ẍ + sin x + εẋ = M: обертання живе, поки M > 4ε/π
    eps = 0.05
    edge = 4 * eps / math.pi
    for torque, runs in ((1.1 * edge, True), (0.9 * edge, False)):
        z = transition(C.newton(np.sin, eps, torque), np.array([0.0, 2.3]), 0, 300, 15000)
        assert (z[1] > 0.3 and z[0] > 50) == runs


def test_task_molecule():
    w, c, d = C.anharmonic(2886, 5668)
    assert (w, c) == (2990, 52)
    assert 3 * w - 12 * c == 8346
    assert d == pytest.approx(42981, abs=1) and d / 8065.5 == pytest.approx(5.33, abs=0.01)
    # площа під рівнем E для потенціалу Морзе: 2π√2(√D − √(D − E)), звідси рівні квадратичні за n
    depth, energy = 1.0, 0.6

    def u(x):
        return depth * (1 - math.exp(-x)) ** 2

    a, b = (-math.log(1 + s * math.sqrt(energy / depth)) for s in (1, -1))
    x = np.linspace(a, b, 400001)
    v = np.sqrt(np.maximum(2 * (energy - depth * (1 - np.exp(-x)) ** 2), 0))
    area = 2 * float(((v[1:] + v[:-1]) / 2 * np.diff(x)).sum())
    assert area == pytest.approx(2 * math.pi * math.sqrt(2) * (1 - math.sqrt(1 - energy)), rel=1e-5)
    assert C.period(u, energy, a, b) == pytest.approx(
        math.pi * math.sqrt(2) / math.sqrt(depth - energy), rel=1e-5
    )


def test_task_black_hole():
    assert C.circular_orbits(3.4) == ()
    inner, outer = C.circular_orbits(math.sqrt(12) + 1e-9)
    assert inner == pytest.approx(6, abs=1e-3) and outer == pytest.approx(6, abs=1e-3)
    assert C.black_hole_potential(6, math.sqrt(12)) == pytest.approx(-1 / 18)
    assert 1 - math.sqrt(1 + 2 * (-1 / 18)) == pytest.approx(0.0572, abs=1e-4)
    # h = 4: гребінь рівно на рівні нуля — тіло, що прилетіло здалеку, вже провалюється
    inner, outer = C.circular_orbits(4)
    assert (inner, outer) == (4, 12) and C.black_hole_potential(4, 4) == pytest.approx(0)


def test_task_grid():
    angle = C.critical_angle(0.5)
    assert math.degrees(angle) == pytest.approx(79.56, abs=0.01)
    limit = C.clearing_time(0.5, 4)
    assert limit == pytest.approx(0.297, abs=0.001)
    t = np.linspace(0, 3, 3001)
    assert C.swing(0.5, 4, limit - 0.004, t).max() < math.pi
    assert C.swing(0.5, 4, limit + 0.004, t).max() > math.pi


def test_task_clock():
    mass, length, amplitude = 1.0, 0.994, math.radians(2)
    energy = mass * 9.81 * length * amplitude**2 / 2
    push = 4 * 9.81 * 1.6 / (8 * 86400) * 2
    assert energy == pytest.approx(5.94e-3, rel=1e-2) and push == pytest.approx(1.817e-4, rel=1e-3)
    quality = 2 * math.pi * energy / push
    assert quality == pytest.approx(205, abs=1)
    assert C.clock_energy(5000, 0, push, quality) == pytest.approx(energy, rel=1e-3)
    assert C.clock_energy(5000, 9 * energy, push, quality) == pytest.approx(energy, rel=1e-3)
    # відхилення енергії спадає в e разів за Q/2π періодів
    n = quality / (2 * math.pi)
    left = (C.clock_energy(n, 0, push, quality) - energy) / -energy
    assert left == pytest.approx(math.exp(-1), abs=0.01) and n == pytest.approx(33, abs=1)
