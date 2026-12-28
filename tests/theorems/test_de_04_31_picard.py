"""Арнольд, §31: відображення Пікара, умова Ліпшиця, конус безпеки, ламані Ейлера, вуса; задачі."""

import math

import numpy as np
import pytest
from hypothesis import given, settings
from hypothesis import strategies as st
from scipy.integrate import solve_ivp

from mathkit.core import picard as P


def test_exponential_by_picard():
    # приклад 2, с. 273: Aⁿφ — відрізок ряду Тейлора
    t = np.linspace(0, 1, 2001)
    run = P.picard(lambda t, x: x, 1.0, t, 5)
    want = sum(t**k / math.factorial(k) for k in range(6))
    assert np.allclose(run[5][:, 0], want, atol=1e-6)
    # приклад 1: права частина без x — один крок
    once = P.picard(lambda t, x: np.cos(t)[:, None], 0.0, t, 2)
    assert np.allclose(once[1][:, 0], np.sin(t), atol=1e-6)
    assert np.allclose(once[1], once[2])


@settings(max_examples=20, deadline=None)
@given(st.floats(-3, 3), st.floats(-2, 2))
def test_picard_error_is_factorial(x, y):
    t = np.linspace(0, 2, 1001)
    run = P.picard(P.pendulum, [x, y], t, 25)
    first = np.linalg.norm(run[1] - run[0], axis=1).max()
    for n in (3, 6, 10):
        gap = np.linalg.norm(run[n] - run[25], axis=1).max()
        # хвіст Σ_{k ≥ n} (LT)ᵏ/k!·d, L = 1
        assert gap <= first * sum(2.0**k / math.factorial(k) for k in range(n, 40)) + 1e-9
    s = solve_ivp(P.pendulum, (0, 2), [x, y], t_eval=t, rtol=1e-10, atol=1e-12)
    assert np.allclose(run[25], s.y.T, atol=1e-5)


def test_lipschitz_or_not():
    # задача 1, с. 275
    def slope(f, x, y):
        return abs(f(x) - f(y)) / abs(x - y)

    assert slope(lambda x: x * x, 1e3, 1e3 + 1) > 1e3
    assert slope(math.sqrt, 1e-8, 0) > 1e3
    assert slope(lambda x: x * math.log(x) if x else 0.0, 1e-30, 0) > 60
    assert slope(lambda x: math.sqrt(x * x - 1), 1 + 1e-8, 1) > 1e3
    z = np.exp(1j * np.linspace(0, 6, 50)) * np.linspace(0, 1, 50)
    for a in z:
        assert np.all(abs(a * a - z * z) <= 2 * abs(a - z) + 1e-12)


def test_the_theorem_is_cautious():
    # ẋ = x², x(0) = 1 живе до t = 1; циліндр висоти b дає не більше за чверть
    best = max(P.safe_time((1 + b) ** 2, 2 * (1 + b), b) for b in np.linspace(0.01, 5, 500))
    assert best == pytest.approx(0.25, abs=1e-3)


def test_euler_polygons():
    errors = []
    for n in (100, 200, 400):
        t = np.linspace(0, 3, n + 1)
        x = P.euler(P.pendulum, [1.0, 0.0], t)
        s = solve_ivp(P.pendulum, (0, 3), [1.0, 0.0], t_eval=t, rtol=1e-10, atol=1e-12)
        errors.append(np.abs(x - s.y.T).max())
    assert errors[0] / errors[1] == pytest.approx(2, rel=0.05)
    assert errors[1] / errors[2] == pytest.approx(2, rel=0.05)
    x = P.euler(lambda t, x: x, 1.0, np.linspace(0, 1, 11))
    assert x[-1, 0] == pytest.approx(1.1**10)


def test_whisker_of_the_henon_map():
    p, w, d = P.henon_saddle()
    assert np.allclose(P.henon(p), p)
    assert abs(w[0]) > 1 > abs(w[1])
    # дотична до вуса в сідлі — власний напрям, і вус інваріантний
    c = P.whisker(6, 2001)
    near = c[1001] - c[1000]
    assert abs(near[0] * d[1] - near[1] * d[0]) < 1e-6 * np.linalg.norm(near)
    longer, shorter = P.whisker(9, 4001), P.whisker(8, 4001)
    far = np.linalg.norm(shorter[::50, None] - longer[None], axis=2).min(axis=1)
    assert far.max() < 2e-3


def test_task_true_time():
    assert P.uncertainty(30, 1e-3, 2e-4) == pytest.approx(7e-3)
    wait = P.commit_wait(1e-3, 2e-4, 30)
    assert wait == pytest.approx(14e-3)
    assert 1 / wait == pytest.approx(71, abs=0.5)
    # будь-які годинники в конусі: порядок міток — порядок подій
    rng = np.random.default_rng(3)
    eps = 7e-3
    for _ in range(200):
        t1, gap = rng.uniform(0, 10), rng.exponential(1e-3)
        s1 = t1 + rng.uniform(-eps, eps) + eps
        done = s1 + eps - rng.uniform(-eps, eps)
        s2 = done + gap + rng.uniform(-eps, eps) + eps
        assert s1 < s2


def test_task_parallel_picard():
    assert [P.rounds(10, w) for w in (1, 2, 10)] == [87, 52, 23]


def test_task_camera():
    p = np.array([0.8, 0.6])
    q = P.distort(p, -0.25)
    run = P.undistort(q, -0.25, 60)
    gaps = [np.linalg.norm(x - p) for x in run]
    assert gaps[5] == pytest.approx(0.032, abs=1e-3)
    assert gaps[60] < 1e-7
    assert gaps[21] / gaps[20] == pytest.approx(0.75, abs=0.01)
    # за складкою 3|k|r² > 1 ітерація знаходить інший прообраз
    other = P.undistort(P.distort(p, -0.4), -0.4, 300)[-1]
    assert np.linalg.norm(other) < 0.9
    assert np.allclose(P.distort(other, -0.4), P.distort(p, -0.4))


def test_task_lagrange():
    x, a, rate, vec = P.lagrange()
    assert (1 - P.MOON - x) * P.SPAN == pytest.approx(58_019, abs=2)
    assert P.DAY / rate == pytest.approx(1.483, abs=1e-3)
    assert math.log(1000) / rate * P.DAY == pytest.approx(10.24, abs=0.01)
    assert np.allclose(a @ vec, rate * vec)
    moon, earth = P.tube(1, False, 9), P.tube(-1, True, 9)
    assert np.hypot(moon[0] - 1 + P.MOON, moon[1]).min() * P.SPAN == pytest.approx(5_770, rel=0.01)
    assert np.hypot(earth[0] + P.MOON, earth[1]).min() * P.SPAN == pytest.approx(123_130, rel=0.01)
    for s in (moon, earth):
        assert np.ptp(P.jacobi(s)) < 1e-8
