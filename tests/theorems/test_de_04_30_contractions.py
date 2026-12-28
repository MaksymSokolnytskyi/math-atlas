"""Арнольд, §30: стиск, нерухома точка, оцінка d/(1 − λ), метрика Ляпунова; контрприклади й задачі."""

import math

import numpy as np
import pytest
from hypothesis import given, settings
from hypothesis import strategies as st

from mathkit.core import contractions as C


@settings(max_examples=60)
@given(st.floats(0.05, 0.95), st.floats(-5, 5), st.floats(-5, 5))
def test_accuracy_of_an_approximation(k, b, x):
    def f(s):
        return k * math.sin(s) + b

    limit = C.iterate(f, x, 2000)[-1]
    assert f(limit) == pytest.approx(limit)
    assert abs(x - limit) <= abs(f(x) - x) / (1 - k) + 1e-9


def test_three_maps_of_the_line():
    # задача 1, с. 270: sin і arctg стискають щораз слабше біля нуля, √(x² + 1) — далеко
    small = 1e-3
    assert math.sin(small) / small > 0.999999
    assert math.atan(small) / small > 0.999999
    assert (math.hypot(1e4 + 1, 1) - math.hypot(1e4, 1)) > 0.99999999
    # sin усе ж сходиться, але повільно: xₙ ≈ √(3/n)
    x = C.iterate(math.sin, 1.0, 10_000)[-1]
    assert x == pytest.approx(math.sqrt(3 / 10_000), rel=0.01)
    # √(x² + 1): xₙ = √(x₀² + n) → ∞
    assert C.iterate(lambda s: math.hypot(s, 1), 0.0, 400)[-1] == pytest.approx(20)


@settings(max_examples=40)
@given(st.integers(0, 10_000), st.integers(2, 4))
def test_adapted_metric(seed, n):
    rng = np.random.default_rng(seed)
    a = rng.normal(size=(n, n))
    a *= 0.9 / np.abs(np.linalg.eigvals(a)).max()
    p, lam = C.adapted(a)
    assert lam < 1
    for x in rng.normal(size=(20, n)):
        y = a @ x
        assert math.sqrt(y @ p @ y) <= lam * math.sqrt(x @ p @ x) * (1 + 1e-9)


def test_euclid_may_disagree():
    a = np.array([[0.7, 2.0], [0, 0.6]])
    assert np.linalg.norm(a, 2) > 2
    assert C.adapted(a)[1] < 1


def test_task_map():
    z = C.map_point(1 / 200, math.pi / 6, 3 + 2j)
    a = np.exp(1j * math.pi / 6) / 200
    assert a * z + (3 + 2j) == pytest.approx(z)
    assert (z.real, z.imag) == pytest.approx((3.0080, 2.0162), abs=1e-4)
    # два кроки з будь-якого кута кімнати 10 м
    for start in (0, 10, 10 + 8j):
        assert abs(C.iterate(lambda s: a * s + 3 + 2j, start, 2)[-1] - z) < 4e-4


def test_task_retarded_time():
    path = C.circling(0.6)
    where = np.array([2.5, 1.0])
    run = C.retarded(path, 10.0, where)
    s = run[-1]
    assert np.linalg.norm(where - path(s)) == pytest.approx(10 - s)
    steps = np.abs(np.diff(run))
    assert np.all(steps[1:] <= 0.6 * steps[:-1] + 1e-12)
    # супутник GPS: v/c = 1,3·10⁻⁵, два кроки — частки мікрометра
    light, v, r = 299_792_458.0, 3874.0, 2.656e7

    def sat(s):
        return r * np.array([math.cos(v / r * s), math.sin(v / r * s)])

    run = C.retarded(sat, 0.0, np.array([0.0, 6.371e6]), light, 4)
    assert v * abs(run[1] - run[0]) == pytest.approx(353, abs=1)
    assert v * abs(run[2] - run[1]) < 0.005
    assert v * abs(run[3] - run[2]) < 1e-7


def test_task_magnet():
    assert C.magnet(0.8)[-1] == pytest.approx(0.7104, abs=1e-4)
    assert C.magnet(0.8, -0.01)[-1] == pytest.approx(-0.7104, abs=1e-4)
    assert C.magnet(1.5)[-1] < 1e-12
    counts = [C.patience(r) for r in (2.0, 1.1, 1.01)]
    assert counts[0] < 25
    assert counts[1] > 100
    assert counts[2] > 900
    # біля точки Кюрі m ≈ √(3(1 − T/T_c))
    assert C.magnet(0.99, steps=5000)[-1] == pytest.approx(math.sqrt(0.03), rel=0.02)


def test_task_transactions():
    top = C.limit_rate(0.02, 0.01)
    assert top == pytest.approx(1839, abs=1)
    low, high = C.attempts(1500 * 2e-4)
    assert low == pytest.approx(0.4894, abs=1e-3)
    assert low / 0.3 == pytest.approx(math.exp(low))
    assert math.exp(low) == pytest.approx(1.63, abs=0.01)
    assert high / 2e-4 == pytest.approx(8900, abs=20)
    # понад 1/e рівноваги немає
    y = C.iterate(lambda s: 0.4 * math.exp(min(s, 50)), 0.0, 40)
    assert y[-1] > 1e3
