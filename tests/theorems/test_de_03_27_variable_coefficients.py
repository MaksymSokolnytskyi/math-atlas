"""Арнольд, §27: перетворення за час, вронскіан, Ліувілль, Штурм, задача Штурма — Ліувілля; задачі."""

import math
from itertools import pairwise

import numpy as np
import pytest
from hypothesis import given, settings
from hypothesis import strategies as st
from scipy.linalg import expm

from mathkit.core import variable_coefficients as V


def _random_system(seed, n):
    a, b, c = np.random.default_rng(seed).normal(size=(3, n, n))
    return lambda t: a + b * math.sin(3 * t) + c * t


@settings(max_examples=25)
@given(st.integers(0, 10_000), st.integers(1, 4))
def test_transition_and_liouville(seed, n):
    a = _random_system(seed, n)
    t = np.linspace(0, 1, 201)
    g = V.transition(a, t)
    # g₀¹ = g_{½}¹·g₀^{½}; det g = exp ∫tr A
    late = V.transition(a, t[100:])[-1]
    assert np.allclose(late @ g[100], g[-1], rtol=1e-6, atol=1e-6)
    trace = np.array([np.trace(a(s)) for s in t])
    integral = float(np.sum((trace[1:] + trace[:-1]) / 2) * (t[1] - t[0]))
    assert np.linalg.det(g[-1]) == pytest.approx(math.exp(integral), rel=1e-3)
    size = max(np.linalg.norm(a(s), 2) for s in t)
    assert np.linalg.norm(g[-1], 2) <= math.exp(size) * (1 + 1e-6)


def test_volume_of_the_cube():
    # задача 1, с. 253
    a = np.array([[2.0, -1, -1], [1, 1, 1], [1, -1, -1]])
    assert np.linalg.det(expm(a)) == pytest.approx(math.exp(2))


def test_frozen_coefficients_deceive():
    for s in np.linspace(0, 3, 13):
        w = np.linalg.eigvals(V.frozen_trap(s))
        assert np.allclose(w.real, -0.25)
    t = np.linspace(0, 6, 1201)
    x = V.transition(V.frozen_trap, t) @ np.array([-1.0, 0])
    want = np.exp(t / 2)[:, None] * np.stack([-np.cos(t), np.sin(t)], 1)
    assert np.allclose(x, want, rtol=1e-5, atol=1e-5)


def test_wronskian_of_arbitrary_functions():
    # задачі 1–3, с. 250–252: для довільних функцій усе можливо
    t = np.linspace(-1, 1, 201)
    w = t**2 * 2 * np.abs(t) - 2 * t * t * np.abs(t)
    assert np.allclose(w, 0)
    assert np.linalg.matrix_rank(np.stack([t**2, t * np.abs(t)])) == 2


def test_swings_are_never_asymptotically_stable():
    t = np.linspace(0, 30, 6001)
    g = V.transition(
        V.swing(lambda s: 1 + 0.5 * math.cos(2 * s) + 0.3 * math.sin(math.sqrt(5) * s)), t
    )
    assert np.allclose(np.linalg.det(g), 1, atol=1e-6)
    # тертя додатне, а рівновага нестійка (задача 2, с. 255)
    pumped = V.transition(
        lambda s: np.array([[0.0, 1], [-1 - 0.5 * math.cos(2 * s), -0.05]]),
        np.linspace(0, 60, 6001),
    )
    assert np.linalg.norm(pumped[-1]) > 20


@settings(max_examples=25)
@given(st.integers(0, 10_000))
def test_sturm_interlacing_and_comparison(seed):
    c = np.random.default_rng(seed).uniform(-2, 2, 4)

    def q(s):
        return 6 + c[0] * np.sin(s) + c[1] * np.cos(2.3 * s) + c[2] * np.sin(3.1 * s)

    t = np.linspace(0, 8, 1601)
    first = V.zeros_of(q, t, 0.0)
    for start in (0.7, 1.9, 2.8):
        other = V.zeros_of(q, t, start)
        for a, b in pairwise(first):
            assert np.sum((other > a) & (other < b)) == 1
        fast = V.zeros_of(lambda s: q(s) + 0.5, t, start)
        for a, b in pairwise(first):
            assert np.any((fast >= a - 1e-9) & (fast <= b + 1e-9))
    gaps = np.diff(first)
    values = q(t)
    assert gaps.max() <= math.pi / math.sqrt(values.min()) + 1e-4
    assert gaps.min() >= math.pi / math.sqrt(values.max()) - 1e-4


def test_angle_agrees_with_the_solution():
    t = np.linspace(0, 6, 1201)
    x = V.solution(lambda s: 4 + s, t)
    phi = V.sturm_angle(lambda s: 4 + s, t)
    assert np.allclose(np.sin(phi) * np.hypot(*x.T), x[:, 0], atol=1e-5)


def test_string_and_general_sturm_liouville():
    t = np.linspace(0, 2, 601)
    lam = V.eigenvalues(lambda s: 0.0, t, 4, -5, 100)
    assert np.allclose(lam, (np.arange(1, 5) * math.pi / 2) ** 2, rtol=1e-4)
    # задача 2, с. 260: λ_k лежить між (πk/l)² − max q і (πk/l)² − min q
    lam = V.eigenvalues(lambda s: 3 * np.sin(5 * s), t, 6, -10, 200)
    base = (np.arange(1, 7) * math.pi / 2) ** 2
    assert np.all((base - 3 <= lam + 1e-3) & (lam <= base + 3 + 1e-3))
    # k-та власна функція має k − 1 нуль усередині
    for k in (1, 3, 5):
        z = V.zeros_of(lambda s, e=lam[k - 1]: 3 * np.sin(5 * s) + e, t)
        assert np.sum((z > 1e-6) & (z < 2 - 1e-3)) == k - 1


def test_task_ammonia():
    low, high = V.well_levels(10, steps=800), V.well_levels(20, steps=800)
    assert low[0] == pytest.approx(5.333, abs=5e-3)
    assert high[1] - high[0] == pytest.approx(0.250, abs=5e-3)
    assert (low[1] - low[0]) / (high[1] - high[0]) > 2.5
    assert high[2] - high[1] > 40 * (high[1] - high[0])
    assert np.all(np.diff(high) > 0)


def test_task_sunlight():
    assert V.sun_limit() == pytest.approx(46_200, rel=0.01)
    lens = np.array([[1, 0], [-1 / 0.1, 1]])
    gap = np.array([[1, 0.1], [0, 1]])
    assert np.linalg.det(gap @ lens) == pytest.approx(1)
    gain, cone = V.lens_spot(0.1, 0.05)
    # параксіальний закон збереження: радіус × кут
    assert math.sqrt(gain) * math.tan(math.radians(0.2665)) == pytest.approx(math.tan(cone))
    assert gain < V.sun_limit()
    assert 5772 * (gain / V.sun_limit()) ** 0.25 == pytest.approx(4080, abs=10)


def test_task_replicas():
    steady = V.loss_probability(lambda t: 1e-3, 0.1, 2160.0)
    stormy = V.loss_probability(V.burst(1e-3, 0.9, 1 / 30, 720.0), 0.1, 2160.0)
    assert steady == pytest.approx(6.2e-4, rel=0.02)
    assert stormy == pytest.approx(0.105, abs=0.002)
    # груба оцінка: 3λ·(2λ/μ)·(λ/2μ)·t
    assert steady == pytest.approx(3 * 1e-9 / 0.01 * 2160, rel=0.1)
    # стовпці матриці — розподіли
    g = V.transition(V.replica_rates(lambda t: 1e-3, 0.1), np.linspace(0, 100, 201))[-1]
    assert np.allclose(g.sum(axis=0), 1)
    assert np.linalg.det(g) == pytest.approx(math.exp(-100 * (6e-3 + 0.3)), rel=1e-4)


def test_task_adiabatic_invariant():
    spread = []
    for duration in (0.5, 3, 10, 30):
        _, w, g = V.slow_pendulum(2.0, duration)
        ang = np.linspace(0, math.pi, 13)
        end = g[-1] @ np.stack([np.cos(ang), np.sin(ang)])
        ratio = V.action(end[0], end[1], w[-1]) / 0.5
        spread.append(np.ptp(ratio) / 2)
        assert np.linalg.det(g[-1]) == pytest.approx(1, abs=1e-6)
    assert spread[0] > 0.6
    assert spread[2] < 0.02
    assert spread[3] < 5e-4
