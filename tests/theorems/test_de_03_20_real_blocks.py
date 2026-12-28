"""Арнольд, §20: дійсні розв'язки з комплексних, інваріантні площини, комплексна структура, маятник; задачі."""

import math

import numpy as np
import pytest
from hypothesis import given
from hypothesis import strategies as st
from scipy.linalg import expm

from mathkit.core import real_blocks as B
from mathkit.core.trajectories import trajectory

seeds = st.integers(0, 10_000)


@given(seeds)
def test_real_solution_formula(seed):
    rng = np.random.default_rng(seed)
    a, x = rng.normal(size=(5, 5)), rng.normal(size=5)
    t = np.array([0.0, 0.4, 1.1])
    assert np.allclose(
        B.real_solution(a, x, t), np.stack([expm(s * a) @ x for s in t], -1), atol=1e-7
    )


@given(seeds)
def test_decomposition_into_lines_and_planes(seed):
    a = np.random.default_rng(seed).normal(size=(5, 5))
    parts = B.blocks(a)
    basis = np.concatenate([b for _, b in parts], axis=1)
    assert basis.shape == (5, 5)
    assert abs(np.linalg.det(basis)) > 1e-9
    for lam, b in parts:
        if b.shape[1] == 1:
            assert np.allclose(a @ b, lam.real * b)
        else:
            p, w = lam.real, lam.imag
            assert np.allclose(a @ b, b @ np.array([[p, w], [-w, p]]))
    # непарна розмірність: дійсне власне число є завжди
    assert any(b.shape[1] == 1 for _, b in parts)


@given(seeds)
def test_conjugate_solutions(seed):
    rng = np.random.default_rng(seed)
    a = rng.normal(size=(3, 3))
    z = rng.normal(size=3) + 1j * rng.normal(size=3)
    g = expm(0.8 * a)
    assert np.allclose(g @ z.conj(), (g @ z).conj())
    assert np.allclose((g @ z).real, g @ z.real)


@given(st.floats(-2, 2), st.floats(0.2, 4), st.floats(-2, 2), st.floats(0.3, 3))
def test_complex_structure(alpha, omega, shear, stretch):
    g = np.array([[1.0, shear], [0.0, stretch]])
    a = g @ np.array([[alpha, omega], [-omega, alpha]]) @ np.linalg.inv(g)
    lam, i = B.structure_on_plane(a)
    assert lam == pytest.approx(complex(alpha, omega))
    assert np.allclose(i @ i, -np.eye(2), atol=1e-7)
    turn = expm(0.6 * a)
    assert np.allclose(
        turn,
        math.exp(0.6 * lam.real)
        * (math.cos(0.6 * lam.imag) * np.eye(2) + math.sin(0.6 * lam.imag) * i),
    )


def test_portraits():
    assert B.portrait(np.diag([-1.0, -2])) == "стійкий вузол"
    assert B.portrait(np.diag([1.0, -2])) == "сідло"
    assert B.portrait(np.array([[0.0, 1], [-1, 0]])) == "центр"
    assert B.portrait(np.array([[0.0, 1], [-1, 0.3]])) == "нестійкий фокус"
    assert B.portrait(np.array([[-1.0, 1], [0, -1]])) == "стійкий вузол, кратний корінь"


def test_pendulum_with_small_friction():
    k = 0.3
    a = np.array([[0, 1.0], [-1, -k]])
    lam, _ = B.structure_on_plane(a)
    assert lam == pytest.approx(complex(-k / 2, math.sqrt(1 - k * k / 4)))
    assert abs(lam.imag - (1 - k * k / 8)) < k**4 / 100
    # при k > 2 обвідна e^{−kt/2} не годиться: розв'язок гасне повільніше
    slow = np.array([[0, 1.0], [-1, -3]])
    x = B.real_solution(slow, [1, 0], np.array([1.0, 5, 10]))[0]
    assert np.all(np.diff(x / np.exp(-1.5 * np.array([1.0, 5, 10]))) > 0)
    assert x[2] / math.exp(-15) > 1000


def test_nonlinear_pendulum_loses_energy():
    p = trajectory(B.pendulum_field(0.15), [0.0, 3.6], np.linspace(0, 80, 2001), 4)
    energy = p[1] ** 2 / 2 - np.cos(p[0])
    assert np.all(np.diff(energy) <= 1e-9)
    turns = round(p[0, -1] / (2 * math.pi))
    assert turns >= 1
    assert p[0, -1] == pytest.approx(2 * math.pi * turns, abs=0.02)


def test_fourth_order_equations():
    # задача 1 (с. 198): x⁗ + 4x = 0, x⁗ = x, x‴ + x = 0
    assert np.allclose(np.abs(np.roots([1, 0, 0, 0, 4]).real), 1)
    assert np.allclose(np.abs(np.roots([1, 0, 0, 0, 4]).imag), 1)
    t = np.linspace(0, 1, 5)
    companion = np.zeros((3, 3))
    companion[0, 1] = companion[1, 2] = 1
    companion[2, 0] = -1
    x = np.stack([expm(s * companion)[0] for s in t])
    c = np.stack(
        [
            np.exp(-t),
            np.exp(t / 2) * np.cos(math.sqrt(3) / 2 * t),
            np.exp(t / 2) * np.sin(math.sqrt(3) / 2 * t),
        ],
        1,
    )
    assert np.allclose(c @ np.linalg.lstsq(c, x, rcond=None)[0], x)


def test_task_jet():
    parts = sorted(B.blocks(B.JET), key=lambda p: p[0].real)
    lams = [p[0] for p in parts]
    assert lams[0] == pytest.approx(-0.5627, abs=1e-3)
    assert lams[1] == pytest.approx(-0.0329 + 0.9467j, abs=1e-3)
    assert lams[2] == pytest.approx(-0.0073, abs=1e-3)
    assert 2 * math.pi / lams[1].imag == pytest.approx(6.64, abs=0.01)
    assert math.log(2) / -lams[1].real == pytest.approx(21, abs=0.3)
    assert math.log(2) / -lams[2].real == pytest.approx(95, abs=2)
    assert math.log(2) / -lams[0].real == pytest.approx(1.23, abs=0.01)


def test_task_genes():
    w = np.linalg.eigvals(B.ring(1.7))
    expected = [-2.7, -1 + 0.85 + 1.7j * math.sqrt(3) / 2, -1 + 0.85 - 1.7j * math.sqrt(3) / 2]
    assert max(min(abs(x - y) for y in w) for x in expected) < 1e-9
    # поріг g = 2; для power ≤ 2 його не досягти
    for power in (1.0, 2.0):
        assert max(B.repressilator_gain(s, power)[1] for s in np.logspace(-1, 5, 60)) < 2
    x, g = B.repressilator_gain(10, 3)
    assert g > 2
    p = trajectory(B.repressilator(10, 3), [x + 0.1, x, x - 0.05], np.linspace(0, 120, 4001), 4)
    late = p[:, 2500:]
    assert late.max() - late.min() > 1
    quiet = trajectory(B.repressilator(10, 2), [2.0, 1, 3], np.linspace(0, 120, 401), 8)[:, -1]
    assert np.allclose(quiet, quiet[0], atol=1e-3)
    # парне коло осциляцій не дає: завжди є дійсне λ = −1 + g
    assert np.linalg.eigvals(B.ring(1.2, 4)).real.max() == pytest.approx(0.2)


def test_task_autoscaler():
    k = 1 / 100
    lam, _ = B.structure_on_plane(B.autoscaler(k, 0.02))
    assert lam.imag == pytest.approx(math.sqrt(0.01 - 0.0001))
    assert 2 * math.pi / lam.imag == pytest.approx(63.1, abs=0.1)
    assert math.exp(-math.pi * 0.01 / lam.imag) == pytest.approx(0.73, abs=0.005)
    assert B.portrait(B.autoscaler(k, 0.2)).startswith("стійкий вузол, кратний")


def test_task_cycles():
    w = np.linalg.eigvals(B.accelerator(0.6, 1.2))
    assert abs(w[0]) == pytest.approx(math.sqrt(0.72))
    assert 2 * math.pi / abs(np.angle(w[0])) == pytest.approx(9.25, abs=0.02)
    # межі: коливання ⇔ c(1+v)² < 4v; затухання ⇔ cv < 1
    for c in np.linspace(0.05, 0.95, 10):
        for v in np.linspace(0.05, 4, 12):
            w = np.linalg.eigvals(B.accelerator(c, v))
            assert (np.abs(w.imag).max() > 1e-9) == (c * (1 + v) ** 2 < 4 * v - 1e-12)
            if c * (1 + v) ** 2 < 4 * v:
                assert np.abs(w).max() == pytest.approx(math.sqrt(c * v))
    # постійні витрати 1 дають рівень 1/(1 − c)
    y = [2.5, 2.5]
    for _ in range(200):
        y.append(1.1 + 0.6 * y[-1] + 0.72 * (y[-1] - y[-2]))
    assert y[-1] == pytest.approx(1.1 / 0.4)
    assert max(y) == pytest.approx(2.874, abs=0.001)
