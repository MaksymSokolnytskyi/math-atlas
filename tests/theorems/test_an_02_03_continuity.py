"""Шварц, гл. II §3 — неперервні відображення, гомеоморфізми."""

from __future__ import annotations

import math

import numpy as np
import pytest
from hypothesis import given, settings
from hypothesis import strategies as st

from mathkit.core import continuity as C


def _random_in_disc(rng, n, r=0.999):
    p = rng.uniform(-1, 1, size=(4 * n, 2))
    p = p[np.linalg.norm(p, axis=1) < r]
    return p[:n]


# ── означення неперервності ────────────────────────────────────────────────────


def test_eta_for_reciprocal():
    """Приклад с. 53: 1/x неперервна на ℝ∖{0}; η залежить від a: η = εa²/(1 + εa)."""
    for a in (0.5, 1.0, 3.0):
        for eps in (0.1, 0.01):
            exact = eps * a * a / (1 + eps * a)
            assert math.isclose(C.eta_for(lambda x: 1 / x, a, eps, hi=a / 2), exact, rel_tol=1e-3)


@settings(deadline=None, max_examples=30)
@given(st.floats(-5, 5), st.floats(-5, 5))
def test_norm_is_1_lipschitz(x, y):
    """Теорема 9: | ‖x‖ − ‖a‖ | ≤ ‖x − a‖, тож η = ε."""
    rng = np.random.default_rng(int(abs(x * 1000)) % 100)
    a, b = rng.standard_normal(4) * x, rng.standard_normal(4) * y
    for o in (1, 2, np.inf):
        assert abs(np.linalg.norm(a, o) - np.linalg.norm(b, o)) <= np.linalg.norm(a - b, o) + 1e-12


# ── задача 1: явні гомеоморфізми ───────────────────────────────────────────────


def test_problem_interval_to_line():
    t = np.linspace(0.001, 0.999, 999)
    assert np.allclose(C.line_to_interval(C.interval_to_line(t)), t)
    assert np.all(np.diff(C.interval_to_line(t)) > 0)


@pytest.mark.parametrize(
    "fwd,back,inside_target",
    [
        (C.disc_to_plane, C.plane_to_disc, lambda q: np.ones(len(q), bool)),
        (C.disc_to_square, C.square_to_disc, lambda q: np.max(np.abs(q), axis=1) < 1),
        (C.disc_to_polygon, C.polygon_to_disc, lambda q: C.gauge(q) < 1),
    ],
)
def test_problem_disc_homeomorphisms(fwd, back, inside_target):
    rng = np.random.default_rng(0)
    p = _random_in_disc(rng, 2000)
    q = fwd(p)
    assert np.all(inside_target(q))
    assert np.allclose(back(q), p, atol=1e-9)
    # неперервність у нулі й локальна ліпшицевість: малі зсуви — малі зміни
    inner = p[np.linalg.norm(p, axis=1) < 0.9]
    h = 1e-7 * rng.standard_normal(inner.shape)
    assert np.max(np.linalg.norm(fwd(inner + h) - fwd(inner), axis=1)) < 1e-4


def test_problem_disc_to_square_boundary():
    """Коло радіуса r переходить у «квадрат» ‖·‖_∞ = r."""
    t = np.linspace(0, 2 * np.pi, 400)
    for r in (0.3, 0.9):
        q = C.disc_to_square(r * np.c_[np.cos(t), np.sin(t)])
        assert np.allclose(np.max(np.abs(q), axis=1), r)


def test_problem_parabolas():
    rng = np.random.default_rng(1)
    x = rng.uniform(-3, 3, 500)
    y = x**2 + rng.exponential(1, 500)
    p = np.c_[x, y]
    assert np.all(C.above_to_halfplane(p)[:, 1] > 0)
    q = C.above_to_below(p)
    assert np.all(q[:, 1] < q[:, 0] ** 2)
    assert np.allclose(C.above_to_below(q), p)  # інволюція: сама собі обернена


# ── задача 2: відкриті множини матриць ───────────────────────────────────────


@settings(deadline=None, max_examples=40)
@given(st.integers(0, 10_000))
def test_problem_gl_radius(seed):
    rng = np.random.default_rng(seed)
    a = rng.standard_normal((3, 3))
    r = C.gl_radius(a)
    e = rng.standard_normal((3, 3))
    e *= 0.99 * r / np.linalg.norm(e, 2)
    assert abs(np.linalg.det(a + e)) > 0
    s = C.nearest_singular(a)
    assert math.isclose(np.linalg.norm(a - s, 2), r, rel_tol=1e-9)
    assert abs(np.linalg.det(s)) < 1e-9


def test_problem_gl_example():
    a = np.array([[2.0, 1.0], [1.0, 2.0]])
    assert math.isclose(C.gl_radius(a), 1.0)
    assert math.isclose(C.spd_radius(a), 1.0)


def test_problem_spd_open_orthogonal_closed():
    rng = np.random.default_rng(2)
    m = rng.standard_normal((4, 4))
    a = m @ m.T + 0.5 * np.eye(4)
    r = C.spd_radius(a)
    for _ in range(200):
        b = rng.standard_normal((4, 4))
        b = (b + b.T) / 2
        b *= 0.99 * r / np.linalg.norm(b, 2)
        assert np.linalg.eigvalsh(a + b)[0] > 0
    q, _ = np.linalg.qr(rng.standard_normal((4, 4)))
    assert C.orthogonality_defect(q) < 1e-12


# ── задача 3: образи не зберігають відкритість і замкненість ─────────────────


def test_problem_images():
    lo, hi = C.image_bounds(lambda x: x**2, -1, 1)
    assert lo == 0.0 and hi < 1  # x² (]−1, 1[) = [0, 1[ — не відкрита
    lo, hi = C.image_bounds(np.arctan, -1e6, 1e6)
    assert -math.pi / 2 < lo and hi < math.pi / 2  # arctan(ℝ) = ]−π/2, π/2[ — не замкнена
    xs = C.hyperbola_projection(np.linspace(-3, 3, 601))
    assert 0 not in xs and np.min(np.abs(xs)) < 0.01  # 0 — точка дотику, але не образ


# ── задача 4: неперервна бієкція [0, 2π[ → S¹ ────────────────────────────────


@pytest.mark.parametrize("delta", [0.1, 0.01, 1e-4])
def test_problem_circle_inverse_jump(delta):
    p, q = C.circle_param(delta), C.circle_param(2 * np.pi - delta)
    assert np.linalg.norm(p - q) <= 2 * delta + 1e-12
    assert math.isclose(C.inverse_jump(delta), 2 * np.pi - 2 * delta, rel_tol=1e-9)


def test_circle_param_bijective():
    t = np.linspace(0, 2 * np.pi, 1000, endpoint=False)
    assert np.allclose(C.circle_inverse(C.circle_param(t)), t)


# ── задача 5: рис. 1 ─────────────────────────────────────────────────────────


def test_problem_whiskers():
    s = np.linspace(0, 2, 2001)
    e, f = C.whisker_E(s), C.whisker_F(s)
    assert np.allclose(C.e_to_f(e), f)
    # E і F як підмножини площини різні: вус E зовні кола, вус F усередині
    assert np.all(np.linalg.norm(e[s > 1.01], axis=1) > 1)
    assert np.all(np.linalg.norm(f[s > 1.01], axis=1) < 1)


# ── застосування ─────────────────────────────────────────────────────────────


def test_flow_preserves_order():
    """Потік скалярного ОДР — гомеоморфізм ℝ: траєкторії не перетинаються, порядок зберігається."""
    x0 = np.linspace(-2, 2, 41)
    traj = C.flow_1d(x0, lambda x, t: np.sin(3 * x) + np.cos(2 * t) * x)
    assert np.all(np.diff(traj, axis=1) > 0)


def test_backward_heat():
    amp = C.backward_heat_amplification(np.arange(1, 11), 0.1)
    assert amp[-1] > 2e4 and np.all(np.diff(amp) > 0)


def test_angle_error():
    assert math.isclose(float(C.angle_regression_error(0.05, 2 * np.pi - 0.05)), 0.1)
