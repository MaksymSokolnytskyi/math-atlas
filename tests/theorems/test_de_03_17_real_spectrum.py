"""Арнольд, §17: експонента через власні вектори, вузол і сідло маятника, рекурентні послідовності; задачі."""

import math

import numpy as np
import pytest
from hypothesis import assume, given
from hypothesis import strategies as st
from scipy.linalg import expm

from mathkit.core import real_spectrum as R


@given(st.lists(st.floats(-2, 2), min_size=3, max_size=3), st.integers(0, 100))
def test_algorithm_agrees_with_series(w, seed):
    assume(min(abs(w[0] - w[1]), abs(w[1] - w[2]), abs(w[0] - w[2])) > 0.1)
    rng = np.random.default_rng(seed)
    h = np.linalg.qr(rng.normal(size=(3, 3)))[0] + 0.2 * rng.normal(size=(3, 3))
    assume(abs(np.linalg.det(h)) > 0.1)
    a = h @ np.diag(w) @ np.linalg.inv(h)
    x = rng.normal(size=3)
    t = np.linspace(-1, 2, 5)
    direct = np.stack([expm(s * a) @ x for s in t], -1)
    assert np.allclose(R.solve(a, x, t), direct, atol=1e-6)


def test_book_example():
    a = R.pendulum(10 / 3)
    w, v = R.modes(a)
    assert np.allclose(w, [-1 / 3, -3])
    assert np.allclose(a @ [-3, 1], np.array([-3, 1]) * -1 / 3)
    assert np.allclose(a @ [1, -3], np.array([1, -3]) * -3)
    assert np.trace(a) == pytest.approx(-10 / 3)
    assert v.shape == (2, 2)


@given(st.floats(2.05, 8), st.floats(-3, 3), st.floats(-3, 3))
def test_velocity_changes_sign_at_most_once(k, x, y):
    assume(abs(x) + abs(y) > 0.1)
    p = R.solve(R.pendulum(k), [x, y], np.linspace(0, 12, 4000))
    big = p[:, np.abs(p).max(0) > 1e-7]
    for row in big:
        s = np.sign(row[np.abs(row) > 1e-9])
        assert (np.diff(s) != 0).sum() <= 1


def test_almost_all_curves_touch_the_slow_direction():
    a = R.pendulum(10 / 3)
    rng = np.random.default_rng(0)
    for x in rng.normal(size=(20, 2)):
        p = R.solve(a, x, np.array([9.0]))[:, 0]
        assert abs(p[0] + 3 * p[1]) < 1e-3 * np.linalg.norm(p)
    fast = R.solve(a, [1, -3], np.array([5.0]))[:, 0]
    assert fast[1] / fast[0] == pytest.approx(-3)


def test_three_motions():
    # I: ліворуч від швидкої прямої, II: на ній, III: праворуч — лише III перескакує рівновагу
    a, t = R.pendulum(10 / 3), np.linspace(0, 20, 4000)
    x = [R.solve(a, s, t)[0] for s in ([-1.5, 3], [-1, 3], [-0.5, 3])]
    assert x[0].max() < 0
    assert x[1].max() < 0
    assert x[2].max() > 0.1


@given(st.floats(-5, 5))
def test_inverted_pendulum_is_always_a_saddle(k):
    w, v = R.modes(R.inverted(k))
    assert w[0] > 0 > w[1]
    assert w.prod() == pytest.approx(-1)
    assert np.allclose(v[1] / v[0], w)


def test_discrete_case():
    fib = [0, 1]
    for _ in range(30):
        fib.append(fib[-1] + fib[-2])
    assert R.recurrence([1, 1], [0, 1], 30) == pytest.approx(fib[30])
    assert math.log(R.recurrence([1, 1], [0, 1], 60)) / 60 == pytest.approx(
        math.log((1 + 5**0.5) / 2), abs=0.02
    )
    # a_n = 2a_{n-1} + a_{n-2} − 2a_{n-3}: λ = 2, 1, −1
    seq = [1.0, 0.0, 4.0]
    for _ in range(12):
        seq.append(2 * seq[-1] + seq[-2] - 2 * seq[-3])
    assert R.recurrence([2, 1, -2], [1, 0, 4], 14) == pytest.approx(seq[14])


def test_task_anaesthesia():
    a = R.compartments(0.4, 6.0, 1.6)
    w, _ = R.modes(a)
    assert np.allclose(w, [-0.0808, -7.919], atol=1e-3)
    assert math.log(2) / -w[0] == pytest.approx(8.6, abs=0.05)
    assert 60 * math.log(2) / -w[1] == pytest.approx(5.25, abs=0.01)
    sleep = 60 * R.wake_times(a, 0.35, 5)
    assert sleep[0] == pytest.approx(12.3, abs=0.1)
    assert np.all(np.diff(sleep) > 0)
    # частка ліків, що справді вивелася до першого пробудження
    left = R.solve(a, [1, 0], np.array([sleep[0] / 60]))[:, 0]
    assert 1 - left.sum() == pytest.approx(0.048, abs=0.001)
    print(sleep)


def test_task_milking():
    parent, child = math.log(2) / 66, math.log(2) / 6.01
    t = R.daughter_peak(parent, child)
    assert t == pytest.approx(22.9, abs=0.1)
    a = np.array([[-parent, 0], [parent, -child]])
    p = R.solve(a, [1, 0], np.linspace(0, 80, 8001))
    assert np.linspace(0, 80, 8001)[p[1].argmax()] == pytest.approx(t, abs=0.02)
    now = R.solve(a, [1, 0], np.array([t]))[:, 0]
    # у максимумі активності рівні
    assert now[0] * parent == pytest.approx(now[1] * child)
    assert now[0] == pytest.approx(0.786, abs=0.002)
    six = R.solve(a, [1, 0], np.array([6.0]))[:, 0]
    assert six[1] / now[1] == pytest.approx(0.61, abs=0.01)


def test_task_replicas():
    lam, mu = 0.04, 8760 / 8
    a = R.replicas(lam, mu)
    w, v = R.modes(a)
    life = R.mean_life(a)
    assert life == pytest.approx((3 * lam + mu) / (2 * lam**2))
    assert life == pytest.approx(342e3, rel=0.01)
    assert -1 / w[0] == pytest.approx(life, rel=1e-3)
    assert w[1] == pytest.approx(-mu, rel=1e-3)
    assert v[1, 0] / v[0, 0] == pytest.approx(2 * lam / mu, rel=1e-3)
    three = R.mean_life(R.replicas(lam, mu, 3))
    assert three == pytest.approx(mu**2 / (6 * lam**3), rel=0.01)
    assert life / 20000 == pytest.approx(17, abs=0.2)


def test_task_streaks():
    r = 1000.0
    a = R.streak(r)
    t = np.linspace(0, 6 * r, 60001)
    u = R.solve(a, [1, 0], t)[1]
    assert u.max() == pytest.approx(r / 4, rel=1e-6)
    assert t[u.argmax()] == pytest.approx(r * math.log(2), abs=0.2)
    w, v = R.modes(a)
    assert w.max() < 0
    v = v / np.linalg.norm(v, axis=0)
    angle = math.degrees(math.acos(abs(v[:, 0] @ v[:, 1])))
    assert angle == pytest.approx(math.degrees(1 / r), rel=1e-3)
    # симетричний оператор із тими самими власними числами ніколи не росте
    assert max(np.linalg.norm(expm(s * np.diag(w)), 2) for s in (1, 10, 1000)) <= 1
