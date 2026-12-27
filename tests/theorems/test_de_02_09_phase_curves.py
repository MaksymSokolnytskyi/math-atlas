"""Арнольд, §9: зсув у часі, замкнені фазові криві, періоди, замикання; задачі."""

import math

import numpy as np
import pytest

from mathkit.core import phase_curves as P
from mathkit.core.higher_order import companion
from mathkit.core.ode import rk4
from mathkit.core.rectification import driven, transition


def pendulum(_, z):
    return np.array([z[1], -np.sin(z[0])])


def test_thm_time_shift():
    start = np.array([1.0, 0.3])
    later = transition(pendulum, start, 0, 0.7)
    assert np.allclose(
        transition(pendulum, later, 0, 2), transition(pendulum, start, 0, 2.7), atol=1e-8
    )
    # неавтономна система: та сама точка, інший момент — інше майбутнє
    a = transition(driven, start, 0, 2)
    b = transition(driven, start, 1.5, 3.5)
    assert np.abs(a - b).max() > 0.1


def test_problem1_nonautonomous_single_curve():
    # ẋ = 1 + t²: x = c + t + t³/3 пробігає всю пряму при кожному c
    t = np.linspace(-20, 20, 4001)
    for c in (-3.0, 0.0, 5.0):
        x = c + t + t**3 / 3
        assert (np.diff(x) > 0).all() and x[0] < -1000 and x[-1] > 1000


def test_lemma1_return_means_period():
    # обертання маятника по циліндру: швидкість повертається, коли θ зросте на 2π
    field = companion(lambda _, z: -np.sin(z[0]))
    t, z = rk4(field, 0, [0.5, 0], 9, 9000)
    back = next(i for i in range(100, len(t) - 1) if z[i, 1] > 0 >= z[i + 1, 1])
    period = t[back] + (t[back + 1] - t[back]) * z[back, 1] / (z[back, 1] - z[back + 1, 1])
    again = transition(
        pendulum, transition(pendulum, np.array([0.5, 0.0]), 0, 1.0), 0, period, 4000
    )
    assert np.allclose(again, transition(pendulum, np.array([0.5, 0.0]), 0, 1.0), atol=1e-4)


def test_lemma4_periods():
    s = np.linspace(0, 40, 500)

    def f(t):
        return np.cos(6 * t) + np.sin(4 * t)

    assert P.period_defect(f, math.pi, s) < 1e-9
    assert P.period_defect(f, math.pi / 2, s) > 0.5
    assert P.period_defect(f, math.pi / 3, s) > 0.5

    def dirichlet(t):
        return np.isclose(np.asarray(t) * 12, np.round(np.asarray(t) * 12)).astype(float)

    q = np.arange(0, 48) / 12
    assert all(P.period_defect(dirichlet, k / 12, q) == 0 for k in range(1, 12))


def test_problem2_closures():
    # раціональне відношення — замкнена крива, √2 — усюди щільна на торі
    s = np.linspace(0, 30, 300)
    assert np.abs(P.two_springs(s + 2 * math.pi, 2.0) - P.two_springs(s, 2.0)).max() < 1e-9
    gaps = [P.largest_gap(math.sqrt(2), n) for n in (10, 100, 1000)]
    assert gaps[0] > gaps[1] > gaps[2] and gaps[2] < 0.003
    assert P.largest_gap(1.5, 1000) == pytest.approx(0.5)
    z = P.two_springs(s, math.sqrt(2))
    assert np.allclose(z[0] ** 2 + z[1] ** 2, 1) and np.allclose(2 * z[2] ** 2 + z[3] ** 2, 2)
    x = P.torus_winding(s, math.sqrt(2))
    assert np.allclose((np.hypot(x[0], x[1]) - 1) ** 2 + x[2] ** 2, 0.42**2)


def test_task_saros():
    records = P.near_returns(P.SYNODIC, P.DRACONIC, 371)
    assert [(k, n) for k, n, _ in records][-3:] == [(35, 38), (47, 51), (223, 242)]
    k, _, gap = records[-1]
    days = k * P.SYNODIC
    assert days == pytest.approx(6585.32, abs=0.01)
    assert days - (18 * 365 + 4) == pytest.approx(11.3, abs=0.1)
    assert abs(gap) * 24 == pytest.approx(0.87, abs=0.02)
    assert abs(days - 239 * P.ANOMALISTIC) == pytest.approx(0.216, abs=0.01)
    shift = abs(gap) / P.DRACONIC * 360
    assert shift == pytest.approx(0.48, abs=0.01)
    assert 34 / shift * days / 365.25 == pytest.approx(1280, abs=40)


def test_task_screensaver():
    width, height = 1720, 960
    assert math.lcm(width, height) == 41280
    assert 41280 / 60 == pytest.approx(688)
    n = np.arange(3 * 41280)
    for x0, y0 in ((300, 100), (301, 100), (0, 0)):
        x, y = P.bounce(n, x0, width), P.bounce(n, y0, height)
        hits = n[(x % width == 0) & (y % height == 0)]
        first = P.corner_time(x0, y0, width, height)
        if first is None:
            assert len(hits) == 0 and (x0 - y0) % 40
        else:
            assert first in hits and (np.diff(hits) == 41280).all()
    share = np.mean([P.corner_time(a, 7, width, height) is not None for a in range(400)])
    assert share == pytest.approx(1 / 40)


def test_task_generators():
    size = 2**14
    rng = np.random.default_rng(5)
    random_maps, permutations = [], []
    for _ in range(150):
        table = rng.integers(0, size, size).tolist()
        random_maps.append(sum(P.tail_and_cycle(table.__getitem__, 0)))
        order = rng.permutation(size).tolist()
        tail, cycle = P.tail_and_cycle(order.__getitem__, 0)
        assert tail == 0
        permutations.append(cycle)
    assert np.mean(random_maps) == pytest.approx(math.sqrt(math.pi * size / 2), rel=0.15)
    assert np.mean(permutations) == pytest.approx(size / 2, rel=0.2)
    assert math.sqrt(math.pi * 2**32 / 2) == pytest.approx(82137, abs=1)


def test_task_ring():
    a = np.linspace(0, 2 * math.pi, 60)
    inner = np.concatenate([r * np.array([np.cos(a), np.sin(a)]) for r in (0, 0.5, 1)], axis=1)
    outer = np.concatenate([r * np.array([np.cos(a), np.sin(a)]) for r in (2, 2.5, 3)], axis=1)
    assert P.lift(inner, 1)[2].max() == pytest.approx(-1.5)
    assert P.lift(outer, 1)[2].min() == pytest.approx(1.5)
    # потік на площині переводить коло навколо центра в криву навколо образу центра
    ring = transition(driven, 2 * np.array([np.cos(a), np.sin(a)]), 0, 1.5)
    centre = transition(driven, np.zeros(2), 0, 1.5)
    turn = np.unwrap(np.arctan2(ring[1] - centre[1], ring[0] - centre[0]))
    assert abs(turn[-1] - turn[0]) == pytest.approx(2 * math.pi, abs=1e-6)
