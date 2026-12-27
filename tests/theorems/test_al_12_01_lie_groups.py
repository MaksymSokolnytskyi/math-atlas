"""Вінберг, гл. 12 §1: приклади груп Лі, їхні розмірності, компоненти; задачі."""

import math

import numpy as np
import pytest

from mathkit.core import lie_groups as L
from mathkit.core.linear import axis_angle_quat, quat_rotate, rotation


def _form(n):
    one, zero = np.eye(n), np.zeros((n, n))
    return np.block([[zero, one], [-one, zero]])


@pytest.mark.parametrize("n", [2, 3, 4])
def test_dimensions(n):
    one = np.eye(n)
    split = np.diag([1.0] * (n - 1) + [-1])
    assert len(L.tangent(lambda g: np.linalg.det(g) - 1, n)) == n * n - 1
    assert len(L.tangent(lambda g: g @ g.T - one, n)) == n * (n - 1) // 2
    assert len(L.tangent(lambda g: g.T @ split @ g - split, n)) == n * (n - 1) // 2
    assert len(L.tangent(lambda g: g @ g.conj().T - one, n, True)) == n * n
    lower = np.tril_indices(n, -1)
    assert len(L.tangent(lambda g: g[lower], n)) == n * (n + 1) // 2


def test_dimension_symplectic_and_su():
    for m in (1, 2):
        j = _form(m)
        assert len(L.tangent(lambda g, j=j: g.T @ j @ g - j, 2 * m)) == m * (2 * m + 1)

    def su(g):
        return np.append(np.ravel(g @ g.conj().T - np.eye(3)), np.linalg.det(g) - 1)

    assert len(L.tangent(su, 3, True)) == 8


def test_tangent_of_orthogonal_is_skew():
    for x in L.tangent(lambda g: g @ g.T - np.eye(3), 3):
        assert np.allclose(x, -x.T, atol=1e-6)


def test_problem_1_tangent_at_any_point():
    g = rotation(0.8)
    curve = (rotation(0.8 + 1e-6) - rotation(0.8 - 1e-6)) / 2e-6
    x = curve @ np.linalg.inv(g)
    assert np.allclose(x, -x.T, atol=1e-6)


def test_prop1_dense_winding_is_not_closed():
    # {(e^{it}, e^{i√2t})} підходить як завгодно близько до (1, −1), але не проходить через неї
    t = 2 * np.pi * np.arange(1, 5000)
    gap = np.abs(np.exp(1j * math.sqrt(2) * t) + 1)
    assert 0 < gap.min() < 1e-3


def test_prop3_neighbourhood_generates():
    small = rotation(0.1)
    g = rotation(2.6)
    assert np.allclose(np.linalg.matrix_power(small, 26), g)


# ── Задачі ──────────────────────────────────────────────────────────────────────────────────


def test_task_lens():
    system = L.gap(0.3) @ L.lens(0.1) @ L.gap(0.12) @ L.lens(-0.05) @ L.gap(1.0)
    assert np.linalg.det(system) == pytest.approx(1)
    a, f, b = L.three_piece(system)
    assert np.allclose(L.gap(a) @ L.lens(f) @ L.gap(b), system)
    telescope = L.lens(0.05) @ L.gap(0.55) @ L.lens(0.5)
    assert telescope[1, 0] == pytest.approx(0)
    assert telescope[1, 1] == pytest.approx(-10)
    assert telescope[0, 0] == pytest.approx(-0.1)
    half = math.radians(0.2665)
    limit = 1 / math.sin(half) ** 2
    assert limit == pytest.approx(46_200, rel=1e-3)
    assert (1361 * limit / 5.670374e-8) ** 0.25 == pytest.approx(5770, abs=5)


def test_task_stewart():
    rng = np.random.default_rng(0)
    base, plate = L.stewart()
    even_base, even_plate = L.hexagon(2, np.pi / 6), L.hexagon(1, np.pi / 6)
    for _ in range(20):
        q = axis_angle_quat(rng.normal(size=3), rng.uniform(0, 0.5))
        turn = np.array([quat_rotate(q, e) for e in np.eye(3)]).T
        shift = np.array([0, 0, 1.6]) + 0.2 * rng.normal(size=3)
        good = np.linalg.svd(L.leg_jacobian(base, plate, shift, turn), compute_uv=False)
        bad = np.linalg.svd(L.leg_jacobian(even_base, even_plate, shift, turn), compute_uv=False)
        assert good[-1] > 0.5
        assert bad[-1] < 1e-9
    # похідна довжин ніг — справді цей рядок
    shift, v = np.array([0, 0, 1.6]), np.array([0.3, -0.2, 0.5])

    def lengths(s):
        return np.linalg.norm(plate + shift + s * v - base, axis=1)

    slope = (lengths(1e-6) - lengths(-1e-6)) / 2e-6
    assert np.allclose(slope, L.leg_jacobian(base, plate, shift)[:, :3] @ v)
    quarter = np.eye(3)
    quarter[:2, :2] = rotation(np.pi / 2)
    assert abs(np.linalg.det(L.leg_jacobian(base, plate, shift, quarter))) < 1e-9


def test_task_glove():
    stuck = L.train_layers(np.diag([1.0, -1.0]))
    assert all(np.linalg.det(p) > 0 for _, p in stuck)
    assert min(e for e, _ in stuck) > 1 - 1e-6
    assert stuck[-1][0] == pytest.approx(1, abs=2e-3)
    free = L.train_layers(np.diag([1.0, -1.0, -1.0]))
    assert free[-1][0] < 1e-9
    assert L.train_layers(-np.eye(2))[-1][0] < 1e-9


def test_task_mesh():
    n = 6
    k = np.arange(n)
    u = np.exp(2j * np.pi * np.outer(k, k) / n) / math.sqrt(n)
    gates, phases = L.split_unitary(u)
    assert len(gates) == n * (n - 1) // 2
    assert 2 * len(gates) + n == n * n
    for col in range(n):
        states = L.apply_mesh(gates, phases, np.eye(n)[col])
        assert np.allclose(states[-1], u[:, col])
        assert all(np.linalg.norm(s) == pytest.approx(1) for s in states)
    assert 64 * 63 // 2 == 2016


def test_task_coil():
    pitch = 3.0
    r, v = L.coil_motion((0.6, 0.2, 0), (0.3, 1.1, 0.9), pitch, 4000)
    spin = r[:, 0] * v[:, 1] - r[:, 1] * v[:, 0]
    kept = spin + pitch / (2 * np.pi) * v[:, 2]
    assert np.ptp(kept) < 1e-9
    assert np.ptp(spin) > 1
    assert np.ptp(v[:, 2]) > 2
