"""Арнольд, §2: єдиність на прямій, прямі добутки, відокремлення змінних, Лотка — Вольтерра; задачі."""

import math

import numpy as np
import pytest

from mathkit.core import line_fields as L
from mathkit.core.ode import residual, rk4
from mathkit.core.phase_space import barrow_time


def test_ex_two_solutions_through_zero():
    for delay in (0.0, 0.7, 2.0):
        assert (
            residual(
                lambda t, d=delay: L.delayed_cubic(t, d),
                lambda _, x: np.cbrt(x) ** 2,
                np.linspace(-1, 4, 26),
            )
            < 1e-4
        )
        assert L.delayed_cubic(0.0, delay) == 0


def test_thm_uniqueness_time_to_equilibrium():
    # гладке поле: часу до рівноваги потрібно нескінченно багато, він росте як ln(1/δ)
    smooth = [barrow_time(lambda x: -np.sin(x), 1, d) for d in (1e-2, 1e-4, 1e-6)]
    assert np.allclose(np.diff(smooth), math.log(100), atol=1e-3)
    # x^{2/3}: скінченно
    assert barrow_time(lambda x: -(np.cbrt(x) ** 2), 1, 1e-12) == pytest.approx(3, abs=1e-3)


def test_prop_osgood_beyond_lipschitz():
    # v = −x ln(1/x): умови Ліпшиця немає, а єдиність є — час росте як ln ln
    time = [barrow_time(lambda x: x * math.log(x), 0.5, d) for d in (1e-3, 1e-9)]
    assert time[1] - time[0] == pytest.approx(math.log(3), abs=1e-3)


def test_problem1_faster_than_exponential():
    # на інтервалі (0, 1): ẏ = −2y√ln(1/y) має розв'язки e^{−(t+s)²}, вони зближуються швидше за e^{−kt}
    def speed(_, y):
        return -2 * y * np.sqrt(np.log(1 / y))

    for s in (0.0, 0.5):
        assert (
            residual(lambda t, s=s: np.exp(-((t + s) ** 2)), speed, np.linspace(0.6, 2.5, 20))
            < 1e-6
        )
    gap = [math.exp(-(t**2)) - math.exp(-((t + 0.5) ** 2)) for t in (4, 8)]
    assert gap[1] < gap[0] * math.exp(-10 * 4)


def test_thm_product_and_nodes():
    t = np.linspace(-2, 2, 41)
    for k in (2.0, 1.0, 0.5, 0.0, -1.0):
        x1, x2 = L.product_flow(k, (0.7, -0.4), t)
        assert np.allclose(np.abs(x2), 0.4 / 0.7**k * np.abs(x1) ** k)
        _, z = rk4(lambda _, z, k=k: np.array([z[0], k * z[1]]), 0, [0.7, -0.4], 2, 200)
        assert np.allclose(z[-1], [x1[-1], x2[-1]], atol=1e-6)


def test_ex_inverted_pendulum_one_right_speed():
    ends = []
    for push in (-1.001, -1.0, -0.999):
        _, z = rk4(lambda _, z: np.array([z[1], z[0]]), 0, [1, push], 10, 2000)
        ends.append(z[-1, 0])
    assert ends[0] < -5
    assert abs(ends[1]) < 1e-3
    assert ends[2] > 5


def test_thm_separable_variables():
    # dy/dx = −x/y: кола; фазові криві ẋ = y, ẏ = −x — ті самі
    _, z = rk4(lambda _, z: np.array([z[1], -z[0]]), 0, [0.6, 0.8], 5, 500)
    assert np.allclose((z**2).sum(1), 1)
    # ∫dξ/g = ∫dη/f для dy/dx = y²/(1 + x²): 1 − 1/y = arctg x
    _, y = rk4(lambda x, y: y**2 / (1 + x**2), 0, 1, 1, 200)
    assert y[-1, 0] == pytest.approx(1 / (1 - math.atan(1)))


PARAMS = (1.0, 0.8, 0.6, 0.5)


def test_thm_lotka_volterra_closed():
    _, _, l_, b = PARAMS
    for low in (0.3, 0.05):
        period, _, z = L.prey_orbit((l_ / b, low), *PARAMS)
        assert np.allclose(z[:, 0], z[:, -1], rtol=1e-6)
        assert np.ptp(L.prey_integral(z, *PARAMS)) < 1e-6
        _, w = rk4(L.predator_prey(*PARAMS), 0, z[:, 0], period, 6000)
        assert np.allclose(w[-1], z[:, 0], rtol=1e-4)


def test_prop_volterra_averages():
    k, a, l_, b = PARAMS
    for low in (0.9, 0.2, 0.01):
        period, t, z = L.prey_orbit((l_ / b, low), *PARAMS, n=20001)
        assert np.trapezoid(z, t, axis=1) / period == pytest.approx([l_ / b, k / a], rel=1e-3)


def test_problem_period_grows_like_logarithm():
    _, _, l_, b = PARAMS
    periods = [L.prey_orbit((l_ / b, 10.0**-e), *PARAMS)[0] for e in (20, 40, 60)]
    slopes = np.diff(periods) / (20 * math.log(10))
    assert slopes == pytest.approx([1 / l_] * 2, rel=0.03)


def test_thm_equilibrium_is_robust_cycles_are_not():
    k, a, l_, b = PARAMS
    start = np.array([l_ / b, 0.5])
    level = []
    for eps in (-0.03, 0.0, 0.03):
        field = L.predator_prey(*PARAMS, extra=lambda x, y, e=eps: (e * x, 0.0))
        _, w = rk4(field, 0, start, 60, 12000)
        level.append(L.prey_integral(w[-1], *PARAMS))
        spot = np.array([l_ / b, (k + eps * l_ / b) / a])
        assert np.allclose(field(0, spot), 0)
    assert level[0] < level[1] - 0.05
    assert level[2] > level[1] + 0.05


def test_problem3_birth_and_death_of_cycles():
    assert L.cycle_radii(0.3) == ()
    assert L.cycle_radii(0.25) == pytest.approx((math.sqrt(0.5),))
    assert L.cycle_radii(-0.1) == pytest.approx((math.sqrt((1 + math.sqrt(1.4)) / 2),))
    small, big = L.cycle_radii(0.01)
    assert small == pytest.approx(0.1, rel=0.01)
    slope = [0.01 - 3 * r**2 + 5 * r**4 for r in (small, big)]
    assert slope[0] < 0 < slope[1]
    # біля катастрофи відстань між циклами ~ √Δ
    gaps = [np.diff(L.cycle_radii(0.25 - d))[0] for d in (1e-4, 1e-6)]
    assert gaps[0] / gaps[1] == pytest.approx(10, rel=1e-3)


def test_task_water_clock():
    hole = math.pi * 0.0005**2
    drop = 0.05 / 3600
    assert L.vessel_radius(0.3, hole, drop) == pytest.approx(0.209, abs=1e-3)
    # рівень спадає рівномірно: πr²ẋ = −a√(2gx)
    x = np.linspace(0.01, 0.3, 30)
    speed = hole * np.sqrt(2 * L.G * x) / (math.pi * L.vessel_radius(x, hole, drop) ** 2)
    assert np.allclose(speed, drop)
    first, last = 1 - L.cylinder_level(1 / 6), L.cylinder_level(5 / 6)
    assert (first, last) == pytest.approx((11 / 36, 1 / 36))
    assert 1 - math.sqrt(0.5) == pytest.approx(0.293, abs=1e-3)


def test_task_epidemic():
    r0 = 2.5
    assert L.infected(1 / r0, r0) == pytest.approx(0.2335, abs=1e-4)
    assert 1 - L.spared(r0) == pytest.approx(0.893, abs=1e-3)
    _, z = rk4(
        lambda _, z: np.array([-r0 * z[0] * z[1], (r0 * z[0] - 1) * z[1]]),
        0,
        [1 - 1e-4, 1e-4],
        60,
        6000,
    )
    assert z[-1, 0] == pytest.approx(L.spared(r0), abs=1e-3)
    assert z[:, 1].max() == pytest.approx(0.2335, abs=1e-3)
    assert all(L.spared(r) < 1 / r for r in (1.2, 2, 5, 15))


def test_task_adriatic():
    k, l_, effort, ratio = 1.0, 0.5, 0.3, 0.37
    share = ratio / (1 + ratio)
    fished = ratio * (k - effort) / k * l_ / (l_ + effort)
    assert share == pytest.approx(0.27, abs=0.005)
    assert fished / (1 + fished) == pytest.approx(0.14, abs=0.005)
    a, b = 1.0, 0.185
    _, t, z = L.prey_orbit(((l_ + effort) / b, 0.4), k - effort, a, l_ + effort, b, n=20001)
    mean = np.trapezoid(z, t, axis=1) / t[-1]
    assert mean == pytest.approx([(l_ + effort) / b, (k - effort) / a], rel=1e-3)


def test_task_pencil():
    length, mass = 0.18, 0.005
    omega, inertia = math.sqrt(3 * L.G / (2 * length)), mass * length**2 / 3
    assert omega == pytest.approx(9.04, abs=0.01)
    tilt = L.quantum_tilt(inertia, omega)
    assert tilt == pytest.approx(2.3e-16, rel=0.02)
    assert L.fall_time(tilt, omega) == pytest.approx(4.0, abs=0.06)
    # один градус спокою: зростальна складова — половина; звірка з точним рівнянням
    start = math.radians(1)
    quick = L.fall_time(start / 2, omega)
    assert quick == pytest.approx(0.58, abs=0.01)
    _, z = rk4(lambda _, z: np.array([z[1], omega**2 * np.sin(z[0])]), 0, [start, 0], quick, 2000)
    assert z[-1, 0] == pytest.approx(math.pi / 2, abs=0.01)
    assert math.log(10) / omega == pytest.approx(0.25, abs=0.005)


def test_lorenz_forgets_the_start():
    runs = [rk4(L.lorenz, 0, [1, 1, 20 + d], 30, 6000)[1] for d in (0, 1e-6)]
    gap = np.linalg.norm(runs[0] - runs[1], axis=1)
    assert gap[1000] < 1e-3
    assert gap[-1000:].max() > 10
