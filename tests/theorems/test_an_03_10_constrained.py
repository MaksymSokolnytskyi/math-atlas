"""Шварц, гл. III §10: теорема 34 (множники Лагранжа) і контрприклад на незалежність ∇gᵢ;
найближча точка гіперповерхні (III, 10; 8–9); норми порядку p і їхні границі; теореми 35
(Мінковський) і 36 (Гельдер), наслідки 1–2₂, контрприклад p < 1."""

from __future__ import annotations

import numpy as np
import pytest
from hypothesis import given, settings
from hypothesis import strategies as st

from mathkit.core import constrained as C

vec = st.lists(st.floats(-5, 5), min_size=4, max_size=4).map(np.array)
pos = st.lists(st.floats(0.1, 5), min_size=4, max_size=4).map(np.array)


# ── Теорема 34 ───────────────────────────────────────────────────────────────────


def test_theorem34_sphere_linear():
    """max x + 2y + 2z на сфері x² + y² + z² = 1: ∇f = λ∇g ⇒ x* = (1, 2, 2)/3, λ = 3/2."""
    x, lam = C.lagrange_newton(
        lambda x: np.array([1.0, 2.0, 2.0]),
        lambda x: np.array([x @ x - 1]),
        np.array([0.3, 0.6, 0.7]),
    )
    assert np.allclose(x, np.array([1, 2, 2]) / 3, atol=1e-8)
    assert lam[0] == pytest.approx(1.5)


def test_theorem34_two_constraints():
    """Дві в'язі: extr xyz на x + y + z = 3, x − y = 0 (у точці (1, 1, 1)); перевірка (III, 10; 2)."""

    def grad_f(x):
        return np.array([x[1] * x[2], x[0] * x[2], x[0] * x[1]])

    def g(x):
        return np.array([x.sum() - 3, x[0] - x[1]])

    x, lam = C.lagrange_newton(grad_f, g, np.array([0.9, 1.1, 1.0]))
    assert np.allclose(x, [1, 1, 1], atol=1e-8)
    assert np.allclose(grad_f(x), np.array([[1, 1, 1], [1, -1, 0]]).T @ lam)


def test_theorem34_needs_independence():
    """Зауваження с. 356–357: g = x² + y² (A — вісь z). f = z + x має мінімум уздовж A ніде, але
    ∂f/∂z ≠ 0; а f = x + (z − 1)² має умовний мінімум у (0, 0, 1), хоча ∇f = (1, 0, 0) не
    пропорційний ∇g = 0 — множника немає, бо ∇g(a) = 0."""
    a = np.array([0.0, 0.0, 1.0])
    grad_f = np.array([1.0, 0.0, 2 * (a[2] - 1)])
    grad_g = np.array([2 * a[0], 2 * a[1], 0.0])
    assert np.allclose(grad_g, 0) and not np.allclose(grad_f, 0)
    zs = np.linspace(0, 2, 201)
    assert np.argmin((zs - 1) ** 2) == 100  # на осі z мінімум у z = 1


def test_closest_points_ellipse():
    """(III, 10; 8–9): основи нормалей з точки до еліпса; найближча — справжній мінімум відстані;
    з центру нормалей чотири (min, max, …), з далекої точки — дві."""
    a, b = 2.0, 1.0
    pt = np.array([0.5, 0.3])
    feet = C.closest_point_ellipse(a, b, pt)
    assert len(feet) == 4
    for f in feet:
        assert f[0] ** 2 / a**2 + f[1] ** 2 / b**2 == pytest.approx(1)
        normal = np.array([f[0] / a**2, f[1] / b**2])
        d = f - pt
        assert abs(d[0] * normal[1] - d[1] * normal[0]) < 1e-9  # f − pt ∥ ∇g
    t = np.linspace(0, 2 * np.pi, 200_001)
    dist = np.hypot(a * np.cos(t) - pt[0], b * np.sin(t) - pt[1])
    assert min(np.linalg.norm(f - pt) for f in feet) == pytest.approx(dist.min(), abs=1e-6)
    assert max(np.linalg.norm(f - pt) for f in feet) == pytest.approx(dist.max(), abs=1e-6)
    assert len(C.closest_point_ellipse(a, b, np.array([5.0, 4.0]))) == 2


# ── Норми порядку p ──────────────────────────────────────────────────────────────


@settings(max_examples=50, deadline=None)
@given(pos, pos)
def test_limits_p(x, c):
    """(III, 10; 11–12): ‖X‖_p → max|Xᵢ| при p → ∞; (III, 10; 16): при Σcᵢ = 1, p → 0 —
    середнє геометричне Π|Xᵢ|^{cᵢ}."""
    assert C.weighted_norm(x, 200.0, c) == pytest.approx(x.max(), rel=0.05)
    w = c / c.sum()
    assert C.weighted_norm(x, 1e-6, w) == pytest.approx(C.weighted_norm(x, 0, w), rel=1e-4)


@settings(max_examples=50, deadline=None)
@given(pos, pos)
def test_cor2_power_means_increase(x, c):
    """Наслідок 2: при Σcᵢ = 1 середнє порядку p неспадне за p; наслідок 2₂ — СГ ≤ СА."""
    w = c / c.sum()
    ps = np.array([0.0, 0.3, 1.0, 2.0, 5.0, np.inf])
    m = C.power_mean_curve(x, w, ps)
    assert np.all(np.diff(m) >= -1e-9)
    assert m[0] <= m[2] + 1e-12


# ── Теореми 35, 36 ───────────────────────────────────────────────────────────────


@settings(max_examples=80, deadline=None)
@given(vec, vec, pos, st.floats(1.0, 8.0))
def test_theorem35_minkowski(x, y, c, p):
    """(III, 10; 18): ‖X + Y‖_p ≤ ‖X‖_p + ‖Y‖_p при p ≥ 1; рівність при Y = sX, s ≥ 0."""
    assert C.minkowski_gap(x, y, p, c) >= -1e-9
    assert C.minkowski_gap(x, 2.5 * x, p, c) == pytest.approx(0, abs=1e-9)


def test_theorem35_fails_below_one():
    """Виноска с. 361: при p = 1/2, X = (1, 0), Y = (0, 1) — ‖X + Y‖ = 4 > 2."""
    assert C.minkowski_gap(np.array([1.0, 0.0]), np.array([0.0, 1.0]), 0.5) == pytest.approx(-2.0)


@settings(max_examples=80, deadline=None)
@given(vec, vec, pos, st.floats(0.3, 6.0), st.floats(0.3, 6.0))
def test_theorem36_holder(x, y, c, p, q):
    """(III, 10; 28): ‖XY‖_r ≤ ‖X‖_p‖Y‖_q при 1/r = 1/p + 1/q — для будь-яких p, q > 0."""
    assert C.holder_gap(x, y, p, q, c) >= -1e-9 * (
        1 + C.weighted_norm(x, p, c) * C.weighted_norm(y, q, c)
    )


def test_holder_equality_case():
    """Наслідок 1: рівність у |Σ cᵢXᵢYᵢ| ≤ ‖X‖_p‖Y‖_{p'} при |Yᵢ| = k|Xᵢ|^{p−1} (виноска с. 366)."""
    x = np.array([1.0, -2.0, 0.5, 3.0])
    c = np.array([1.0, 2.0, 0.5, 1.0])
    p = 3.0
    pp = p / (p - 1)
    y = C.holder_extremal(x, p, c)
    lhs = abs(np.sum(c * x * y))
    assert lhs == pytest.approx(C.weighted_norm(x, p, c) * C.weighted_norm(y, pp, c))


def test_cauchy_schwarz_complex():
    """Наслідок 1₂: |Σ cᵢXᵢȲᵢ| ≤ ‖X‖₂‖Y‖₂, рівність ⇔ пропорційність (з комплексним коефіцієнтом)."""
    rng = np.random.default_rng(0)
    x = rng.normal(size=4) + 1j * rng.normal(size=4)
    y = rng.normal(size=4) + 1j * rng.normal(size=4)
    c = np.array([1.0, 0.5, 2.0, 1.5])
    lhs = abs(np.sum(c * x * np.conj(y)))
    assert lhs < C.weighted_norm(x, 2, c) * C.weighted_norm(y, 2, c)
    y2 = (0.3 - 1.2j) * x
    assert abs(np.sum(c * x * np.conj(y2))) == pytest.approx(
        C.weighted_norm(x, 2, c) * C.weighted_norm(y2, 2, c)
    )


# ── Задачі ───────────────────────────────────────────────────────────────────────


def test_problem1_box_in_ellipsoid():
    """Задача 1: max 8xyz на x²/a² + y²/b² + z²/c² = 1 — x = a/√3, …, V = 8abc/(3√3)."""
    a, b, c = 3.0, 2.0, 1.0

    def grad_f(x):
        return 8 * np.array([x[1] * x[2], x[0] * x[2], x[0] * x[1]])

    def g(x):
        return np.array([x[0] ** 2 / a**2 + x[1] ** 2 / b**2 + x[2] ** 2 / c**2 - 1])

    x, _ = C.lagrange_newton(grad_f, g, np.array([1.5, 1.0, 0.6]))
    assert np.allclose(x, np.array([a, b, c]) / np.sqrt(3), atol=1e-8)
    assert 8 * np.prod(x) == pytest.approx(8 * a * b * c / (3 * np.sqrt(3)))


def test_problem2_maxent_softmax():
    """Задача 2: max −Σ pᵢ ln pᵢ при Σ pᵢ = 1, Σ pᵢEᵢ = U ⇒ pᵢ ∝ e^{−βEᵢ} (softmax)."""
    e = np.array([0.0, 1.0, 2.0, 3.5])
    beta = 0.8
    p_star = np.exp(-beta * e) / np.exp(-beta * e).sum()
    u = float(p_star @ e)

    def grad_f(p):
        return -(np.log(p) + 1)

    def g(p):
        return np.array([p.sum() - 1, p @ e - u])

    p, lam = C.lagrange_newton(grad_f, g, np.full(4, 0.25), np.array([np.log(4) - 1, 0.0]))
    assert np.allclose(p, p_star, atol=1e-8)
    assert lam[1] == pytest.approx(
        beta, abs=1e-6
    )  # ln p = −1 − λ₁ − λ₂E ⇒ множник при енергії — обернена температура β


def test_problem3_rayleigh():
    """Задача 3: max xᵀAx на ‖x‖ = 1 — власний вектор, множник λ = власне число (2Ax = λ·2x)."""
    rng = np.random.default_rng(4)
    m = rng.normal(size=(4, 4))
    a = m @ m.T
    w, v = np.linalg.eigh(a)
    x0 = v[:, -1] + 0.05
    lam0 = np.array([x0 @ a @ x0 / (x0 @ x0)])  # відношення Релея як початковий множник
    x, lam = C.lagrange_newton(lambda x: 2 * a @ x, lambda x: np.array([x @ x - 1]), x0, lam0)
    assert lam[0] == pytest.approx(w[-1], rel=1e-8)
    assert abs(abs(x @ v[:, -1]) - 1) < 1e-8
