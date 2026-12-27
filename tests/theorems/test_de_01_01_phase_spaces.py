"""Арнольд, §1: поля напрямів, рівняння на прямій, вилов, сходи Ламерея, маятники; задачі."""

import math

import numpy as np
import pytest

from mathkit.core import phase_space as P
from mathkit.core.form_integrals import linking_number
from mathkit.core.ode import pendulum, pendulum_energy, residual, rk4


def test_thm1_wagons_cannot_pass():
    rng = np.random.default_rng(0)
    u = np.linspace(0, 1, 600)[:, None]
    modes = np.sin(np.pi * u * np.arange(1, 5))
    for _ in range(20):
        cars = np.clip(u * [1, 1] + modes @ rng.normal(size=(4, 2)) * 0.25, 0, 1)
        wagons = np.clip(u * [1, -1] + [0, 1] + modes @ rng.normal(size=(4, 2)) * 0.25, 0, 1)
        i, j = P.common_point(cars, wagons)
        assert np.linalg.norm(cars[i] - wagons[j]) < 0.02


def test_ex_translation_invariant_field_is_integration():
    t = np.linspace(0, 2, 41)
    for start in (-1.0, 0.0, 2.0):
        _, x = rk4(lambda s, _: np.cos(s), 0, start, 2, 40)
        assert np.allclose(x[:, 0], start + np.sin(t))


def test_thm3_barrow_formula():
    def speed(x):
        return 1 + x**2 / 2

    _, x = rk4(lambda _, y: speed(y), 0, -0.5, 1.5)
    assert P.barrow_time(speed, -0.5, x[-1, 0]) == pytest.approx(1.5, abs=1e-8)


def test_thm3_needs_nonzero_speed():
    times = [P.barrow_time(lambda x: x, d, 1) for d in (1e-2, 1e-4, 1e-6)]
    assert np.allclose(np.diff(times), math.log(100))


def test_ex_growth_explosion_logistic():
    assert residual(lambda t: 3 * np.exp(0.7 * t), lambda _, x: 0.7 * x, [0.0, 1.0, 2.0]) < 1e-6
    assert residual(lambda t: 1 / (2 - t), lambda _, x: x**2, [0.0, 1.0, 1.5]) < 1e-6
    for x0 in (0.1, 0.7, 1.8):
        assert (
            residual(lambda t, a=x0: P.logistic(t, a), lambda _, x: (1 - x) * x, [0.0, 1.0, 3.0])
            < 1e-6
        )
        assert P.logistic(40.0, x0) == pytest.approx(1)
    edge = math.log(1 - 1 / 1.8)
    assert P.logistic(edge + 1e-6, 1.8) > 1e5


def test_ex_quota():
    for quota in (0.05, 0.16, 0.24):
        low, high = P.harvest_equilibria(quota)

        def field(_, x, c=quota):
            return (1 - x) * x - c

        assert rk4(field, 0, low + 0.01, 60, 3000)[1][-1, 0] == pytest.approx(high, abs=1e-3)
        assert rk4(field, 0, low - 0.01, 8 / (high - low), 3000)[1][-1, 0] < low - 0.02
    assert P.harvest_equilibria(0.25) == (0.5,)
    assert P.harvest_equilibria(0.26) == ()


def test_ex_relative_quota_gives_the_same_catch():
    share = np.linspace(0, 1, 1001)
    catch = share * (1 - share)
    assert share[catch.argmax()] == pytest.approx(0.5)
    assert catch.max() == pytest.approx(0.25)
    _, x = rk4(lambda _, y: (1 - y) * y - y / 2, 0, 0.02, 40)
    assert x[-1, 0] == pytest.approx(0.5, abs=1e-6)


def test_prop_successor_function():
    corners = P.staircase(lambda a: 0.5 + 0.4 * (a - 0.5), 0.1, 12)
    assert np.allclose(corners[-1], 0.5, atol=1e-4)
    away = P.staircase(lambda a: 0.5 + 1.6 * (a - 0.5), 0.49, 6)
    assert abs(away[-1, 0] - 0.5) > 0.1


def test_ex_small_oscillations_and_pendulum():
    t = np.linspace(0, 7, 50)
    x = P.swing([1.0, 0.5, 0, 0], t)
    assert np.allclose(x[:, 0], np.cos(t) + 0.5 * np.sin(t))
    assert np.allclose((x**2).sum(1), 1.25)
    _, z = rk4(pendulum, 0, [2.0, 0.3], 10, 2000)
    assert np.ptp(pendulum_energy(z)) < 1e-8
    assert np.allclose(pendulum(0, np.array([math.pi, 0.0])), 0)


def test_thm_spherical_pendulum():
    t = np.linspace(0, 2 * np.pi, 60)
    rng = np.random.default_rng(1)
    a, b = (v / np.linalg.norm(v) for v in rng.normal(size=(2, 4)))
    path = P.swing(a, t)
    assert np.allclose((path**2).sum(1), 1)
    assert np.linalg.matrix_rank(path, tol=1e-9) == 2
    label = P.hopf(path)
    assert np.allclose(label, label[0])
    assert np.linalg.norm(label[0]) == pytest.approx(1)
    assert np.linalg.norm(P.hopf(a) - P.hopf(b)) > 0.1


def test_thm_linked_circles():
    pairs = [((0.5, 0.3), (0.5, 2.5)), ((0.4, 0.0), (0.9, 1.0)), ((0.7, 1.0), (1.1, 4.0))]
    for one, two in pairs:
        number = linking_number(
            lambda t, p=one: P.hopf_circle(*p, t), lambda t, p=two: P.hopf_circle(*p, t)
        )
        assert abs(number) == pytest.approx(1, abs=0.02)


def test_exercise_powers_on_projective_line():
    # y = 1/x: ẏ = −y^{2−n}; гладке в y = 0 лише при 2 − n ≥ 0
    for n in (0, 1, 2, 3):
        y = np.array([1e-3, 1e-6])
        speed = -(y**2) * (1 / y) ** n
        assert np.allclose(speed, -(y ** (2.0 - n)))
        assert (abs(speed).max() < 2) == (n <= 2)


def test_task_bottleneck():
    whole = P.passage_time(0.01, 1, 0)
    assert whole == pytest.approx(27.5, abs=0.05)
    assert whole / 0.3 == pytest.approx(91.6, abs=0.1)
    assert P.passage_time(0.01, 0.6, 0.4) / whole == pytest.approx(0.57, abs=0.005)
    assert P.passage_time(0.01, 0.4, 0) / 0.3 == pytest.approx(19.6, abs=0.1)
    _, x = rk4(lambda _, y: (1 - y) * y - 0.26, 0, 1, whole, 4000)
    assert x[-1, 0] == pytest.approx(0, abs=1e-6)
    ratio = P.passage_time(0.0025, 1, 0) / whole
    assert ratio == pytest.approx(2, abs=0.2)
    assert P.harvest_equilibria(0.24)[1] == pytest.approx(0.6)


def test_task_doomsday():
    date = P.blow_up_date(1900, 1.65, 1960, 3.02)
    assert date == pytest.approx(2032, abs=0.5)
    k = (1 / 1.65 - 1 / 3.02) / 60
    assert 1 / (k * (date - 2000)) == pytest.approx(6.8, abs=0.1)
    assert 1 / (k * (date - 2026)) == pytest.approx(34.9, abs=0.5)


def test_task_neutrons():
    heights = [1e6 * P.neutron_height(n) for n in (1, 2, 3)]
    assert heights == pytest.approx([13.6, 24.0, 32.4], abs=0.1)
    # точні рівні — нулі функції Ейрі: 2,338 і 4,088 у масштабі (ħ²/2m²g)^{1/3}
    scale = 1e6 * ((P.PLANCK / 2 / np.pi) ** 2 / (2 * P.NEUTRON_MASS**2 * P.GRAVITY)) ** (1 / 3)
    assert [2.3381 * scale, 4.0879 * scale] == pytest.approx(heights[:2], rel=0.01)
    # площа під фазовою параболою
    top, m = P.neutron_height(1), P.NEUTRON_MASS
    z = np.linspace(0, top, 20001)
    loop = 2 * np.trapezoid(m * np.sqrt(2 * P.GRAVITY * (top - z)), z)
    assert loop / P.PLANCK == pytest.approx(0.75, abs=1e-4)


def test_task_clock():
    kept, push = 0.98, 0.01
    steady = math.sqrt(2 * push / (1 - kept))
    assert steady == pytest.approx(1)
    assert P.clock_return(steady, kept, push) == pytest.approx(steady)
    slope = (P.clock_return(1 + 1e-5, kept, push) - P.clock_return(1 - 1e-5, kept, push)) / 2e-5
    assert slope == pytest.approx(kept, abs=1e-6)
    for start in (0.2, 1.8):
        v = start
        for _ in range(400):
            v = float(P.clock_return(v, kept, push))
        assert v == pytest.approx(1, abs=1e-3)
    assert math.log(2) / -math.log(kept) == pytest.approx(34.3, abs=0.05)
    assert P.clock_return(math.sqrt(1.1), kept, 1.1 * push) == pytest.approx(math.sqrt(1.1))
