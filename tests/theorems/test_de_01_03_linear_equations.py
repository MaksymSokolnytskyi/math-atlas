"""Арнольд, §3: лінійні рівняння першого порядку, мультиплікатор, функція впливу; задачі."""

import math

import numpy as np
import pytest

from mathkit.core import linear_first_order as F
from mathkit.core.linear_ode import green
from mathkit.core.ode import residual, rk4

TAU = 2 * math.pi


def f(x):
    return 0.3 + np.cos(x)


def test_thm_homogeneous():
    x = np.linspace(0, 5, 2001)
    y = F.solution(f, np.zeros_like, x, 2.0)
    assert np.allclose(y, 2 * np.exp(0.3 * x + np.sin(x)))
    # розтяги вздовж y переводять розв'язки в розв'язки
    assert np.allclose(F.solution(f, np.zeros_like, x, -6.0), -3 * y)


def test_thm_multiplier():
    for mean in (0.1, -0.1, 0.0):
        lam = F.multiplier(lambda x, m=mean: m + np.sin(x) + np.cos(3 * x), TAU)
        assert lam == pytest.approx(math.exp(TAU * mean))
        x = np.linspace(0, 3 * TAU, 6001)
        y = F.solution(lambda x, m=mean: m + np.sin(x) + np.cos(3 * x), np.zeros_like, x, 1.0)
        assert y[[2000, 4000, 6000]] == pytest.approx([lam, lam**2, lam**3], rel=1e-6)
        assert np.allclose(y[2000:4001], lam * y[:2001], rtol=1e-6)


def test_problem1_multiplier_is_the_slope_of_the_return_map():
    # Y' = f(X)Y + Y²: Φ'(0) = λ
    def back(start):
        return rk4(lambda x, y: (np.cos(x) - 0.1) * y + y**2, 0, start, TAU, 2000)[1][-1, 0]

    slope = (back(1e-5) - back(-1e-5)) / 2e-5
    assert slope == pytest.approx(F.multiplier(lambda x: np.cos(x) - 0.1, TAU), rel=1e-6)


def test_ex_multiplier_one_decides_nothing():
    ends = [rk4(lambda _, y, s=s: s * y**3, 0, 0.1, 40, 4000)[1][-1, 0] for s in (1, -1)]
    assert ends[0] == pytest.approx(0.1 / math.sqrt(1 - 0.8))
    assert ends[1] == pytest.approx(0.1 / math.sqrt(1 + 0.8))


def test_problem2_stable_cycle():
    def field(phi, r):
        return (r**2 - 1) * (2 * r * np.cos(phi) - 1)

    lam = F.multiplier(lambda phi: 2 * (2 * np.cos(phi) - 1), TAU)
    assert lam == pytest.approx(math.exp(-4 * math.pi))
    for start in (0.9, 1.02):
        _, r = rk4(field, 0, start, TAU, 4000)
        assert (r[-1, 0] - 1) / (start - 1) == pytest.approx(lam, rel=2)
        assert abs(r[-1, 0] - 1) < 1e-4
    # на частині циклу x > 1/2 сусідні криві відходять
    _, r = rk4(field, -math.pi / 3, 1.001, math.pi / 3, 400)
    assert r[-1, 0] - 1 > 0.003


def test_thm_variation_of_constant():
    x = np.linspace(0, 4, 4001)
    y = F.solution(f, np.sin, x, 0.7)
    _, z = rk4(lambda x, y: f(x) * y + np.sin(x), 0, 0.7, 4, 4000)
    assert np.allclose(y, z[:, 0], atol=1e-8)
    other = F.solution(f, np.sin, x, -1.3)
    assert np.allclose(y - other, 2 * np.exp(0.3 * x + np.sin(x)))


def test_superposition_and_influence():
    x = np.linspace(0, 4, 4001)
    both = F.solution(f, lambda x: np.sin(x) + 2 * x, x)
    parts = F.solution(f, np.sin, x) + 2 * F.solution(f, lambda x: x, x)
    assert np.allclose(both, parts)
    # y(x) = ∫ G_ξ(x) g(ξ) dξ
    xi = np.linspace(0, 4, 401)
    kernel = np.array([math.exp(0.3 * (4 - s) + math.sin(4) - math.sin(s)) for s in xi])
    assert np.trapezoid(kernel * np.sin(xi), xi) == pytest.approx(
        F.solution(f, np.sin, x)[-1], rel=1e-4
    )
    assert F.influence(f, np.array([0.5, 3.0]), 1.0) == pytest.approx(
        [0, green([f], 3.0, 1.0)], rel=1e-6
    )


def test_delta_sequence_and_problem1():
    x = np.linspace(-1, 1, 200001)
    values = [np.trapezoid(F.bump(x, n) * np.cos(x + 0.3), x) for n in (5, 50, 500)]
    assert abs(values[2] - math.cos(0.3)) < 1e-3
    assert abs(values[2] - math.cos(0.3)) < abs(values[0] - math.cos(0.3))
    for n in (2, 10):
        grid = np.linspace(1 - 0.4 / n, 1 + 0.4 / n, 9)
        assert (
            residual(
                lambda s, n=n: F.bump_response(s, n), lambda s, y, n=n: y + F.bump(s - 1, n), grid
            )
            < 1e-5
        )
    assert F.bump_response(2.0, 1000) == pytest.approx(math.e, rel=1e-6)
    assert F.bump_response(0.9, 1000) == 0


def test_thm_periodic_solution():
    for mean in (-0.3, 0.3):
        g = np.sin
        start = F.periodic_start(lambda x, m=mean: m + np.cos(x), g, TAU)
        x = np.linspace(0, TAU, 4001)
        y = F.solution(lambda x, m=mean: m + np.cos(x), g, x, start)
        assert y[-1] == pytest.approx(start, abs=1e-6)
        near = F.solution(lambda x, m=mean: m + np.cos(x), g, x, start + 1)
        assert near[-1] - y[-1] == pytest.approx(math.exp(TAU * mean), rel=1e-6)
    # задача 1, с. 58
    assert F.periodic_start(lambda x: 0 * x - 1, np.sin, TAU) == pytest.approx(-0.5, abs=1e-6)
    assert (
        residual(
            lambda x: (np.sin(x) - np.cos(x)) / 2,
            lambda x, y: -y + np.sin(x),
            np.linspace(0, 6, 20),
        )
        < 1e-6
    )


def test_resonance_when_the_mean_is_zero():
    # f = 0, g = 1 + cos x: λ = 1, періодичного розв'язку немає; g = cos x — усі періодичні
    x = np.linspace(0, 10 * TAU, 20001)
    assert F.solution(np.zeros_like, lambda x: 1 + np.cos(x), x)[-1] == pytest.approx(10 * TAU)
    assert F.solution(np.zeros_like, np.cos, x, 5.0)[-1] == pytest.approx(5)


def test_problem2_equation_in_variations():
    # ẋ = −x + εx², x(0) = 1: ψ' = −ψ + e^{−2t}, ψ(0) = 0
    t = np.linspace(0, 2, 2001)
    psi = F.solution(lambda t: 0 * t - 1, lambda t: np.exp(-2 * t), t)
    eps = 1e-5
    runs = [rk4(lambda _, x, e=e: -x + e * x**2, 0, 1, 2, 2000)[1][:, 0] for e in (eps, -eps)]
    assert np.allclose((runs[0] - runs[1]) / (2 * eps), psi, atol=1e-6)


def test_task_doses():
    days = [24.0 * n for n in range(40)]
    keep = 2 ** (-24 / 36)
    peak = F.dose_level(days[-1], 36, days, [1] * 40)
    assert peak == pytest.approx(1 / (1 - keep))
    assert (1 / (1 - keep), keep / (1 - keep)) == pytest.approx((2.70, 1.70), abs=0.005)
    assert math.log(0.1) / math.log(keep) == pytest.approx(4.98, abs=0.01)
    loaded = F.dose_level(np.array(days), 36, days, [1 / (1 - keep)] + [1] * 39)
    assert np.allclose(loaded, 1 / (1 - keep))
    assert peak * keep**2 == pytest.approx(1.07, abs=0.005)
    slow = 1 / (1 - 2 ** (-24 / 72))
    assert (slow, slow / peak) == pytest.approx((4.85, 1.79), abs=0.01)


def test_task_seasons():
    assert F.relaxation_time(30, 365.25) == pytest.approx(33, abs=0.3)
    assert F.relaxation_time(60, 365.25) == pytest.approx(97, abs=1)
    assert F.relaxation_time(3, 24) == pytest.approx(3.82, abs=0.01)
    assert F.damping(33, 365.25) == pytest.approx(0.87, abs=0.005)
    assert F.damping(97, 365.25) == pytest.approx(0.51, abs=0.005)
    tau, omega = 1.7, 1.3
    t, y = rk4(lambda t, y: (np.cos(omega * t) - y) / tau, 0, 0, 40, 8000)
    late = t > 40 - TAU / omega
    assert y[late, 0].max() == pytest.approx(F.damping(tau, TAU / omega), abs=1e-4)
    top = t[late][y[late, 0].argmax()] % (TAU / omega)
    assert F.relaxation_time(top, TAU / omega) == pytest.approx(tau, rel=0.02)


def test_task_adam():
    steps = np.arange(1, 6001)
    boost = F.adam_boost(steps)
    assert boost[0] == pytest.approx(3.16, abs=0.01)
    assert (steps[boost.argmax()], boost.max()) == (12, pytest.approx(6.57, abs=0.01))
    assert steps[(boost < 1.1) & (steps > 12)][0] == pytest.approx(1750, abs=3)
    # рекурсія — точний розв'язок рівняння з кусково сталим градієнтом
    m = 0.0
    for n in range(1, 30):
        m = 0.9 * m + 0.1 * 2.5
        assert m == pytest.approx(2.5 * (1 - 0.9**n))


def test_task_brownian():
    d = F.diffusion(0.5e-6)
    assert d == pytest.approx(4.29e-13, rel=0.01)
    assert math.sqrt(2 * d * 60) == pytest.approx(7.2e-6, rel=0.01)
    assert 1e-6 / (2 * d) / 86400 == pytest.approx(13.5, abs=0.1)
    mass = 1050 * 4 / 3 * math.pi * 0.5e-6**3
    assert mass / (6 * math.pi * 1e-3 * 0.5e-6) == pytest.approx(5.8e-8, rel=0.02)
    v, x = F.langevin(np.random.default_rng(1), 4000, 1000, 0.05)
    assert v[:, -1].var() == pytest.approx(1, abs=0.07)
    t = 50
    exact = 2 * t - 3 + 4 * math.exp(-t) - math.exp(-2 * t)
    assert (x[:, -1] ** 2).mean() == pytest.approx(exact, rel=0.07)
