"""Вінберг, гл. 12 §2: exp, log, межі сюр'єктивності, гомоморфізми; задачі."""

import math

import numpy as np
import pytest

from mathkit.core import exponential_map as X
from mathkit.core.constant_ode import expm


def _random(n=3, seed=0, size=1.0):
    return size * np.random.default_rng(seed).normal(size=(n, n))


def test_exp_is_tangent_to_identity():
    a = _random()
    gaps = [np.linalg.norm(expm(t * a) - np.eye(3) - t * a) / t for t in (1e-1, 1e-2, 1e-3)]
    assert gaps[2] < gaps[1] / 5 < gaps[0] / 25


def test_log_series():
    a = _random(size=0.1)
    assert np.allclose(X.log_series(expm(a)), a)


def test_prop1_only_the_velocity_matters():
    def curve(t):
        return np.array([[1 + t, t**2], [np.sin(3 * t), 1 / (1 + t)]])

    goal = expm(np.array([[1.0, 0], [3, -1]]))
    gaps = [np.abs(X.power_limit(curve, n) - goal).max() for n in (10, 100, 1000)]
    assert gaps[2] < gaps[1] / 8 < gaps[0] / 64


def test_thm1_exp_stays_in_the_group():
    skew = _random() - _random().T
    g = expm(skew)
    assert np.allclose(g @ g.T, np.eye(3))
    z = _random(4, 1) + 1j * _random(4, 2)
    u = expm(z - z.conj().T)
    assert np.allclose(u @ u.conj().T, np.eye(4))
    a = _random(seed=3)
    assert np.linalg.det(expm(a)) == pytest.approx(math.exp(np.trace(a)))


def test_remark3_exp_is_not_onto():
    rng = np.random.default_rng(4)
    for a, b, c in rng.normal(size=(300, 3)) * 3:
        assert np.trace(expm(np.array([[a, b], [c, -a]]))) >= -2 - 1e-9
    assert np.trace(np.diag([-2, -0.5])) < -2


def test_slice_curves_lie_on_the_hyperboloid():
    for q, s in ((0.4, 1), (1, 0.5), (1, 1)):
        p, rise, side = X.subgroup_curve(q, s, np.linspace(-1, 1, 11)).T
        assert np.allclose(p**2 + side**2 - rise**2, 1)
        assert np.allclose(rise * s, side * q)


def test_thm3_homomorphism_commutes_with_exp():
    # f(g) = g ⊗ g, df(A) = A ⊗ E + E ⊗ A
    a, one = _random(2, 5), np.eye(2)
    assert np.allclose(np.kron(expm(a), expm(a)), expm(np.kron(a, one) + np.kron(one, a)))


# ── Задачі ──────────────────────────────────────────────────────────────────────────────────


def test_task_asteroid():
    h, rate = 1 / 60, 2.0
    x = X.skew([0, 0, rate])
    grown = np.linalg.matrix_power(np.eye(3) + h * x, 3600)
    assert np.linalg.norm(grown[:, 0]) == pytest.approx(7.38, abs=0.01)
    assert grown[2, 2] == pytest.approx(1)
    kept = np.linalg.matrix_power(X.turn([0, 0, rate * h]), 3600)
    assert np.allclose(kept @ kept.T, np.eye(3))
    w = np.array([0.3, -1.1, 0.7])
    angle, y = np.linalg.norm(w), X.skew(w)
    formula = np.eye(3) + math.sin(angle) / angle * y + (1 - math.cos(angle)) / angle**2 * y @ y
    assert np.allclose(formula, X.turn(w))


def test_task_rating():
    def table(a):
        return np.array([[0.9, 0.1 - a, a], [0.05, 0.8, 0.15], [0, 0, 1]])

    q = X.generator(table(0))
    assert np.allclose(expm(q), table(0))
    assert np.allclose(q.sum(1), 0)
    month = expm(q / 12)
    assert month[0, 2] == pytest.approx(-0.00071, abs=1e-5)
    assert np.allclose(np.linalg.matrix_power(month, 12), table(0))
    assert X.generator(table(0.0081))[0, 2] < 0 < X.generator(table(0.0082))[0, 2]


def test_task_tensors():
    a, b = np.diag([10.0, 1, 1]), np.diag([1.0, 10, 1])
    assert np.linalg.det((a + b) / 2) == pytest.approx(30.25)
    mean = X.log_mean(a, b)
    assert np.linalg.det(mean) == pytest.approx(10)
    assert np.allclose(np.diag(mean), [math.sqrt(10), math.sqrt(10), 1])
    m, n = (_random(3, s) for s in (7, 8))
    m, n = m @ m.T + np.eye(3), n @ n.T + np.eye(3)
    geometric = math.sqrt(np.linalg.det(m) * np.linalg.det(n))
    assert np.linalg.det(X.log_mean(m, n)) == pytest.approx(geometric)
    assert np.linalg.det((m + n) / 2) > geometric


def test_task_blades():
    for rpm, seen in ((300, 0), (310, 10), (290, -10), (360, 60)):
        assert X.apparent_turn(rpm / 60 / 25, 5) * 25 * 60 == pytest.approx(seen, abs=1e-9)
    assert abs(X.apparent_turn(np.linspace(0, 3, 500), 5)).max() <= 0.1 + 1e-12


def test_task_neutrino():
    ratio = np.linspace(0, 2000, 50)
    assert np.allclose(X.survival(ratio), 1 - np.sin(1.267 * 2.5e-3 * ratio) ** 2)
    energy = np.linspace(0.8, 1.2, 400)
    assert X.survival(15 / energy).mean() == pytest.approx(1, abs=0.003)
    assert X.survival(12800 / energy).mean() == pytest.approx(0.5, abs=0.04)
    assert X.survival(295 / 0.6) < 0.001
    mixed = X.survival(ratio, mixing=0.3)
    assert mixed.min() == pytest.approx(1 - math.sin(0.6) ** 2, abs=0.01)
