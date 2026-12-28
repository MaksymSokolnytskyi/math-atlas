"""Арнольд, §16: визначник як об'єм, слід, det(E + εA), det e^A = e^{tr A}, формула Ліувілля; задачі."""

import math

import numpy as np
import pytest
from hypothesis import given
from hypothesis import strategies as st
from hypothesis.extra.numpy import arrays
from scipy.linalg import expm

from mathkit.core import linearization as L
from mathkit.core import volume_flow as V
from mathkit.core.trajectories import trajectory

matrices = arrays(float, (3, 3), elements=st.floats(-2, 2))


@given(matrices, matrices)
def test_volume_ratio_does_not_depend_on_the_body(a, p):
    assert V.signed_volume(a @ p) == pytest.approx(np.linalg.det(a) * V.signed_volume(p), abs=1e-8)


@given(matrices)
def test_determinant_of_exponential(a):
    assert np.linalg.det(expm(a)) == pytest.approx(math.exp(np.trace(a)), rel=1e-6)


@given(matrices)
def test_trace_is_the_linear_term(a):
    e = 1e-4
    assert abs(np.linalg.det(np.eye(3) + e * a) - 1 - e * np.trace(a)) <= 40 * e**2


def test_trace_does_not_depend_on_basis():
    a, h = np.random.default_rng(0).normal(size=(2, 5, 5))
    b = h @ a @ np.linalg.inv(h)
    assert np.trace(b) == pytest.approx(np.trace(a))
    w = np.linalg.eigvals(a)
    assert w.sum().real == pytest.approx(np.trace(a))
    assert w.prod().real == pytest.approx(np.linalg.det(a))
    assert np.allclose(
        np.sort_complex(np.linalg.eigvals(expm(a))), np.sort_complex(np.exp(w)), rtol=1e-6
    )


def test_pendulum_areas():
    s = np.linspace(0, 2 * np.pi, 200, endpoint=False)
    blob = np.stack([1 + 0.5 * np.cos(s), 0.4 * np.sin(s) + 0.1 * np.cos(2 * s)], 1)
    for k in (-0.4, 0.0, 0.4):
        moved = blob @ expm(1.7 * V.damped_pendulum(k)).T
        assert V.polygon_area(moved) / V.polygon_area(blob) == pytest.approx(math.exp(1.7 * k))


def test_negative_trace_is_not_stability():
    a = np.diag([1.0, -3.0])
    assert np.trace(a) < 0
    assert np.linalg.norm(expm(3 * a) @ [1, 1]) > 20


@given(matrices, matrices)
def test_jacobi_formula(m, d):
    m = m + 9 * np.eye(3)
    e = 1e-5
    slope = (math.log(np.linalg.det(m + e * d)) - math.log(np.linalg.det(m - e * d))) / (2 * e)
    assert V.log_det_derivative(m, d) == pytest.approx(slope, abs=1e-5)


def test_divergence_controls_volume():
    # нелінійне поле: площа малої області змінюється зі швидкістю ∫ div v
    def field(x):
        return np.stack([x[0] - x[0] * x[1] ** 2, np.sin(x[0]) - x[1]])

    s = np.linspace(0, 2 * np.pi, 4000, endpoint=False)
    ring = np.stack([0.5 + 0.2 * np.cos(s), 0.3 + 0.2 * np.sin(s)])
    t = 1e-3
    after = trajectory(field, ring, [0, t], 1)[..., -1]
    before = trajectory(field, ring, [0, -t], 1)[..., -1]
    rate = (V.polygon_area(after.T) - V.polygon_area(before.T)) / (2 * t)
    # div v = −y²; ∫ y² по кругу радіуса r з центром (·, c) = πr²(c² + r²/4)
    assert rate == pytest.approx(-math.pi * 0.04 * (0.09 + 0.01), rel=1e-4)


def test_rank_one():
    u, v = np.random.default_rng(1).normal(size=(2, 6))
    assert np.linalg.det(np.eye(6) + np.outer(u, v)) == pytest.approx(1 + u @ v)


def test_task_rain():
    p = np.array([[0, 0], [120e3, 0], [40e3, 100e3]])
    _, a = L.fit_affine(p, [[6.0, 3.0], [1.2, 9.0], [7.4, 3.0]])
    assert np.trace(a) == pytest.approx(-6e-5)
    # те саме — швидкість зміни площі трикутника
    v = np.array([[6.0, 3.0], [1.2, 9.0], [7.4, 3.0]])
    s0, s1 = V.polygon_area(p), V.polygon_area(p + v)
    assert (s1 - s0) / s0 == pytest.approx(-6e-5, rel=1e-3)
    assert -np.trace(a) * 1000 == pytest.approx(0.06)
    assert V.rain_rate(6e-5, 1000, 1.2, 0.012) == pytest.approx(3.1, abs=0.05)


def test_task_cork():
    m = np.eye(3) + V.stretch_tensor(1e-3, 0.3)
    assert np.linalg.det(m) - 1 == pytest.approx(4e-4, rel=2e-3)
    assert V.squeezed_length(45, 24, 18.5) == pytest.approx(75.7, abs=0.1)
    assert 1 - (18.5 / 24) ** 2 == pytest.approx(0.406, abs=0.001)


def test_task_lorenz():
    x = np.random.default_rng(0).normal(size=(3, 20)) * 10
    div = V.divergence(V.lorenz, x)
    assert np.allclose(div, -(10 + 1 + 8 / 3), atol=1e-5)
    assert math.exp(-41 / 3) == pytest.approx(1.16e-6, rel=0.01)
    third, dim = V.attractor_dimension(0.906, -41 / 3)
    assert third == pytest.approx(-14.57, abs=0.01)
    assert dim == pytest.approx(2.062, abs=0.001)


def test_task_lorenz_exponents():
    # незалежна перевірка: показники за QR-розкладом уздовж траєкторії
    def field(z):
        x, m = z[:3], z[3:].reshape(3, 3)
        a, b, c = x
        j = np.array([[-10, 10, 0], [28 - c, -1, -a], [b, a, -8 / 3]])
        return np.concatenate([V.lorenz(x), (j @ m).ravel()])

    z = np.concatenate([trajectory(V.lorenz, [1.0, 1, 1], [0, 20], 2000)[:, -1], np.eye(3).ravel()])
    total = np.zeros(3)
    for _ in range(400):
        z = trajectory(field, z, [0, 0.25], 25)[:, -1]
        q, r = np.linalg.qr(z[3:].reshape(3, 3))
        total += np.log(np.abs(np.diag(r)))
        z = np.concatenate([z[:3], q.ravel()])
    rates = total / 100
    assert rates.sum() == pytest.approx(-41 / 3, abs=1e-3)
    assert rates[0] == pytest.approx(0.9, abs=0.12)
    assert rates[1] == pytest.approx(0, abs=0.08)


def test_task_triangles():
    a = V.adjacency(V.KARATE, 34)
    assert a.sum() / 2 == 78
    brute = sum(a[i, j] * a[j, k] * a[k, i] for i in range(34) for j in range(i) for k in range(j))
    assert brute == 45
    assert np.trace(a @ a @ a) / 6 == pytest.approx(45)
    by_rank = V.spectral_triangles(a)
    assert by_rank[-1] == pytest.approx(45)
    assert by_rank[5] == pytest.approx(48.5, abs=0.1)
    guess = V.probe_triangles(a, 20000, np.random.default_rng(0))
    assert guess.mean() == pytest.approx(45, abs=1.0)
    cube = a @ a @ a
    off = V.frobenius(cube - np.diag(np.diag(cube))) * math.sqrt(2) / 6
    assert guess.std() == pytest.approx(off, rel=0.05)
    assert off == pytest.approx(80, abs=1)


def test_triangle_bound():
    # Σλ³ ≤ (Σλ²)^{3/2}: трикутників не більше ніж (2m)^{3/2}/6
    rng = np.random.default_rng(3)
    for p in (0.1, 0.4, 1.0):
        a = np.triu(rng.random((25, 25)) < p, 1).astype(float)
        a = a + a.T
        assert np.trace(a @ a @ a) / 6 <= a.sum() ** 1.5 / 6
    d = V.adjacency(V.KARATE, 34).sum(0)
    assert (d * (d - 1)).sum() / 2 == 528
    assert 156**1.5 / 6 == pytest.approx(325, abs=1)
