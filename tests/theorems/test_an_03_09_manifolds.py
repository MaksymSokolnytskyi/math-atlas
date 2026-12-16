"""Шварц, гл. III §9: многовиди через графіки, параметризації (теорема 32) і рівняння
(теорема 33₂); випрямлення (наслідок 2₂); атласи сфери; переходи між картами (наслідок 1
теореми 33); дотичний простір (теорема 33₄ і наслідки); постійний ранг (теорема 33₅);
залежні функції; контрприклади: лемніската, конус."""

from __future__ import annotations

import numpy as np
import pytest
from hypothesis import given, settings
from hypothesis import strategies as st

from mathkit.core import derivatives as D
from mathkit.core import manifolds as M

vec3 = st.lists(st.floats(-3, 3), min_size=3, max_size=3).map(np.array)


# ── Атласи сфери ─────────────────────────────────────────────────────────────────


@settings(max_examples=40, deadline=None)
@given(vec3)
def test_stereographic_chart(u):
    """(III, 9; 10): Φ₊(u) ∈ S³, Φ₊ — ін'єкція з оберненою stereo, ранг Φ₊'(u) = 3."""
    x = M.stereo_inv(u)
    assert np.linalg.norm(x) == pytest.approx(1.0)
    assert np.allclose(M.stereo(x), u, atol=1e-8)
    assert M.numerical_rank(D.jacobian(M.stereo_inv, u)) == 3


@settings(max_examples=40, deadline=None)
@given(vec3.filter(lambda u: np.linalg.norm(u) > 0.1))
def test_stereo_transition_smooth(u):
    """Наслідок 1 теореми 33: Φ₋⁻¹ ∘ Φ₊ = u/‖u‖² — C^∞ на ℝ³ ∖ {0}, інволюція."""
    x = M.stereo_inv(u, +1)
    assert np.allclose(M.stereo(x, -1), M.stereo_transition(u), atol=1e-8)
    assert np.allclose(M.stereo_transition(M.stereo_transition(u)), u)


def test_two_charts_cover_sphere_one_does_not():
    """Атлас з двох стереографічних карт покриває сферу; одна карта — ні (полюс), бо
    сфера компактна, а ℝⁿ — ні."""
    north = np.array([0.0, 0.0, 1.0])
    assert np.allclose(M.stereo_inv(M.stereo(north, -1), -1), north)
    big = M.stereo_inv(np.array([1e6, 0.0]))
    assert np.linalg.norm(big - north) < 1e-5  # Φ₊(u) → полюс при u → ∞, але не досягає


@settings(max_examples=40, deadline=None)
@given(st.lists(st.floats(-1, 1), min_size=4, max_size=4).map(np.array))
def test_graph_atlas_2n(v):
    """(III, 9; 4): атлас з 2N графіків покриває S^{N−1}; у точці з найбільшою |x_j| підходить
    карта (j, sign x_j), і її ранг N − 1."""
    if np.linalg.norm(v) < 1e-3:
        return
    x = v / np.linalg.norm(v)
    j, s = M.chart_index(x)
    phi = M.graph_chart(j, s, 4)
    u = np.delete(x, j)
    assert float(u @ u) < 1
    assert np.allclose(phi(u), x)
    assert M.numerical_rank(D.jacobian(phi, u)) == 3


# ── Випрямлення і перехід між означеннями ────────────────────────────────────────


def test_straightening_32():
    """Наслідок 2₂: Φ̃(u', u'') = (u', u'' + G(u')) — C^∞-дифеоморфізм, Φ̃(ℝⁿ × {0}) = V."""

    def g(y):
        return np.array([np.sin(y[0]) * y[1], y[0] ** 2 - y[1]])

    fwd, inv = M.straighten(g, 2)
    rng = np.random.default_rng(1)
    for _ in range(20):
        u = rng.normal(size=4)
        assert np.allclose(inv(fwd(u)), u)
        assert abs(np.linalg.det(D.jacobian(fwd, u))) == pytest.approx(1.0)
        y = u[:2]
        x = fwd(np.r_[y, 0.0, 0.0])
        assert np.allclose(x[2:], g(y))  # підпростір u'' = 0 переходить у графік z = G(y)


# ── Дотичний простір ─────────────────────────────────────────────────────────────


def _torus(p):
    t, s = p
    return np.array([(2 + np.cos(s)) * np.cos(t), (2 + np.cos(s)) * np.sin(t), np.sin(s)])


def _torus_eq(x):
    return np.array([(np.hypot(x[0], x[1]) - 2) ** 2 + x[2] ** 2 - 1])


@settings(max_examples=30, deadline=None)
@given(st.floats(0, 6.2), st.floats(0, 6.2))
def test_tangent_param_equals_kernel(t, s):
    """Наслідки 1 і 4 теореми 33₄: Φ'(α)ℝ² = ker F'(a) для тора."""
    alpha = np.array([t, s])
    a = _torus(alpha)
    assert _torus_eq(a)[0] == pytest.approx(0, abs=1e-12)
    b1 = M.tangent_from_param(_torus, alpha)
    b2 = M.tangent_from_equations(_torus_eq, a, 2)
    assert M.same_subspace(b1, b2, tol=1e-5)


def test_gradient_normal_cor5():
    """Наслідок 5: grad F(a) ⊥ T(a; V) для гіперповерхні F = 0."""
    alpha = np.array([0.7, 2.1])
    a = _torus(alpha)
    grad = D.jacobian(_torus_eq, a)[0]
    b = M.tangent_from_param(_torus, alpha)
    assert np.allclose(grad @ b, 0, atol=1e-6)


def test_tangent_vector_change_of_chart_cor3():
    """(III, 9; 20): ξ₂ = (Φ₂⁻¹ ∘ Φ₁)'(α₁) ξ₁ — той самий дотичний вектор у двох картах."""
    u = np.array([0.4, -0.3])
    xi1 = np.array([1.0, 2.0])
    big_x = D.jacobian(lambda v: M.stereo_inv(v, 1), u) @ xi1
    u2 = M.stereo_transition(u)
    xi2 = D.jacobian(M.stereo_transition, u) @ xi1
    assert np.allclose(D.jacobian(lambda v: M.stereo_inv(v, -1), u2) @ xi2, big_x, atol=1e-6)


def test_theorem33_left_inverse():
    """Теорема 33: Θ = stereo (визначене в околі в ℝ³) — C^∞, Θ ∘ Φ = I, але Φ ∘ Θ ≠ I поза V."""
    u = np.array([0.3, 0.5])
    assert np.allclose(M.stereo(M.stereo_inv(u)), u)
    p = np.array([0.2, 0.1, 0.3])  # не на сфері
    q = M.stereo_inv(M.stereo(p))
    assert not np.allclose(q, p)
    assert np.linalg.norm(q) == pytest.approx(1.0)  # «проєкція» на V


# ── Постійний ранг і контрприклади ───────────────────────────────────────────────


def test_lemniscate_injective_rank1_not_homeomorphism():
    """(III, 9; 29): Φ ін'єктивна, ранг 1 всюди, але Φ(u) → Φ(0) при u → ±∞: не гомеоморфізм."""
    us = np.linspace(-20, 20, 4001)
    pts = M.lemniscate_param(us)
    x, y = pts[:, 0], pts[:, 1]
    assert np.allclose((x**2 + y**2) ** 2, x**2 - y**2, atol=1e-12)
    ranks = [
        M.numerical_rank(D.jacobian(lambda v: M.lemniscate_param(v[0]), [u])) for u in us[::200]
    ]
    assert all(r == 1 for r in ranks)
    far = M.lemniscate_param(np.array([1e4, -1e4]))
    assert np.allclose(far, 0, atol=1e-3)


def test_cone_rank_drops():
    """(III, 9; 30): ранг 1 при r = 0, 2 поруч — ранг напівнеперервний знизу, але не сталий."""
    phi0 = 0.8
    assert M.numerical_rank(D.jacobian(M.cone_param, [0.0, phi0])) == 1
    near = np.array([[1e-3, phi0], [-1e-3, phi0 + 0.1], [0.1, 0.0]])
    assert all(r >= 1 for r in M.rank_field(M.cone_param, near))
    assert all(r == 2 for r in M.rank_field(M.cone_param, near))


def test_dependent_functions_constant_rank():
    """Залежні функції (III, 9; 32–33): Φ = (u + v, (u + v)², sin(u + v)) має сталий ранг 1,
    і Φ₂ = Φ₁², Φ₃ = sin Φ₁ — N − l = 2 незалежні співвідношення."""

    def phi(p):
        s = p[0] + p[1]
        return np.array([s, s**2, np.sin(s)])

    pts = np.random.default_rng(0).normal(size=(20, 2))
    assert np.all(M.rank_field(phi, pts) == 1)
    for p in pts:
        x = phi(p)
        assert x[1] == pytest.approx(x[0] ** 2) and x[2] == pytest.approx(np.sin(x[0]))


def test_independent_functions_open_image():
    """Випадок 1: ранг N ⇒ образ околу — окіл (теорема 30). Для (u, v) ↦ (u + v², v − u³)
    у 0 якобіан 1, і кожна мала ціль досягається Ньютоном."""

    def phi(p):
        return np.array([p[0] + p[1] ** 2, p[1] - p[0] ** 3])

    for target in np.random.default_rng(2).uniform(-0.05, 0.05, size=(10, 2)):
        u = np.zeros(2)
        for _ in range(30):
            u = u - np.linalg.solve(D.jacobian(phi, u), phi(u) - target)
        assert np.allclose(phi(u), target, atol=1e-10)


# ── Задачі ───────────────────────────────────────────────────────────────────────


def test_problem1_orthogonal_group():
    """Задача 1: O(3) = {MᵀM = I} — многовид розмірності 3 у ℝ⁹; T(I; O(3)) = кососиметричні."""
    iu = np.triu_indices(3)

    def f(m):
        mm = m.reshape(3, 3)
        return (mm.T @ mm - np.eye(3))[iu]

    rng = np.random.default_rng(5)
    q, _ = np.linalg.qr(rng.normal(size=(3, 3)))
    for a in (np.eye(3), q):
        j = D.jacobian(f, a.ravel())
        assert M.numerical_rank(j) == 6  # 6 незалежних рівнянь ⇒ dim = 9 − 6 = 3
    basis = M.tangent_from_equations(f, np.eye(3).ravel(), 3)
    for col in basis.T:
        k = col.reshape(3, 3)
        assert np.allclose(k, -k.T, atol=1e-6)


def test_problem2_viviani():
    """Задача 2: сфера ∩ циліндр — нормальна система всюди, крім (2, 0, 0); дотична в (1, 1, √2)."""

    def f(p):
        x, y, z = p
        return np.array([x * x + y * y + z * z - 4, (x - 1) ** 2 + y * y - 1])

    a = np.array([1.0, 1.0, np.sqrt(2)])
    assert np.allclose(f(a), 0)
    assert M.numerical_rank(D.jacobian(f, a)) == 2
    assert M.numerical_rank(D.jacobian(f, np.array([2.0, 0.0, 0.0]))) == 1
    tangent = M.tangent_from_equations(f, a, 1)[:, 0]
    expected = np.array([-np.sqrt(2), 0.0, 1.0])  # ∝ grad F₁ × grad F₂
    assert abs(abs(tangent @ expected) / np.linalg.norm(expected) - 1) < 1e-6


def test_problem3_symmetric_functions():
    """Задача 3: (x + y, xy, x² + y²) — ранг 2 поза x = y, співвідношення Φ₃ = Φ₁² − 2Φ₂;
    на діагоналі ранг падає до 1 (ранг не сталий — теорема 33₅ там не діє)."""

    def phi(p):
        x, y = p
        return np.array([x + y, x * y, x * x + y * y])

    pts = np.random.default_rng(3).normal(size=(20, 2))
    assert np.all(M.rank_field(phi, pts) == 2)
    for p in pts:
        s1, s2, s3 = phi(p)
        assert s3 == pytest.approx(s1**2 - 2 * s2)
    assert M.numerical_rank(D.jacobian(phi, np.array([0.7, 0.7]))) == 1
