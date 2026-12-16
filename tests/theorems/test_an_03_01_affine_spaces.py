"""Шварц, гл. III §1: афінні простори, гіперплощини, опуклість, евклідові й ермітові простори,
Ріс, ортонормовані базиси, закон інерції."""

from __future__ import annotations

import numpy as np
import pytest
from hypothesis import given, settings
from hypothesis import strategies as st

from mathkit.core import affine as A
from mathkit.core.operators import poly_sup01

seeds = st.integers(0, 10**6)


# ── Афінна структура: Шаль, барицентри, афінні відображення ─────────────────────


@settings(max_examples=100, deadline=None)
@given(seeds)
def test_chasles_and_origin_independence(seed):
    rng = np.random.default_rng(seed)
    a, b, c = rng.normal(size=(3, 3))
    assert np.allclose((b - a) + (c - b) + (a - c), 0)  # (III, 1; 1)
    pts, w = rng.normal(size=(5, 3)), rng.uniform(0.1, 2, 5)
    o1, o2 = rng.normal(size=(2, 3)) * 10
    assert np.allclose(A.barycenter_from(o1, pts, w), A.barycenter_from(o2, pts, w))
    g = A.barycenter(pts, w)
    assert np.allclose((w[:, None] * (pts - g)).sum(0), 0)  # Σ αᵢ GAᵢ = 0


def test_barycenter_zero_mass():
    with pytest.raises(ValueError):
        A.barycenter([[0, 0], [1, 1]], [1, -1])


@settings(max_examples=60, deadline=None)
@given(seeds)
def test_barycenter_associativity(seed):
    """Барицентр не зміниться, якщо частину точок замінити їх барицентром з сумарною масою."""
    rng = np.random.default_rng(seed)
    pts, w = rng.normal(size=(6, 2)), rng.uniform(0.1, 2, 6)
    g1 = A.barycenter(pts[:3], w[:3])
    merged = A.barycenter(np.vstack([g1, pts[3:]]), np.r_[w[:3].sum(), w[3:]])
    assert np.allclose(merged, A.barycenter(pts, w))


@settings(max_examples=60, deadline=None)
@given(seeds)
def test_affine_map_parts(seed):
    rng = np.random.default_rng(seed)
    m, c = rng.normal(size=(2, 3)), rng.normal(size=2)
    c_hat, m_hat = A.affine_parts(lambda x: c + m @ x, 3)
    assert np.allclose(c_hat, c) and np.allclose(m_hat, m)  # (III, 1; 4)
    assert A.is_affine(lambda x: c + m @ x, 3, rng)
    assert not A.is_affine(lambda x: c + m @ x + 0.1 * x[0] ** 2, 3, rng)


def test_translation_iff_identity_linear_part():
    rng = np.random.default_rng(0)
    h = np.array([2.0, -1.0])
    _, m = A.affine_parts(lambda x: x + h, 2)
    assert np.allclose(m, np.eye(2))
    # обернене: лінійна частина = E ⇒ u(x) − x стала
    u = lambda x: x + h  # noqa: E731
    diffs = [u(x) - x for x in rng.normal(size=(10, 2))]
    assert np.allclose(diffs, h)


def test_affine_function_not_linear():
    """«Лінійна» функція y = ax + b насправді афінна (с. 179): f(0) ≠ 0, f(2x) ≠ 2f(x)."""
    f = lambda x: 3 * x + 1  # noqa: E731
    assert f(0) != 0 and f(2) != 2 * f(1)
    c, m = A.affine_parts(lambda x: np.array([f(x[0])]), 1)
    assert c[0] == 1 and m[0, 0] == 3


# ── Афінні многовиди: розмірність, p + q = i + s ─────────────────────────────────


def test_dimension_formula():
    # дві прямі в ℝ³, що перетинаються: p = q = 1, i = 0, s = 2
    l1 = [[0, 0, 0], [1, 0, 0]]
    l2 = [[0, 0, 0], [0, 1, 1]]
    assert 1 + 1 == 0 + A.affine_dim(l1 + l2)
    # дві площини в ℝ³ через спільну пряму: 2 + 2 = 1 + 3
    p1 = [[0, 0, 0], [1, 0, 0], [0, 1, 0]]
    p2 = [[0, 0, 0], [1, 0, 0], [0, 0, 1]]
    assert 2 + 2 == 1 + A.affine_dim(p1 + p2)
    # мимобіжні прямі: формула не діє (перетин порожній), s = 3 ≠ 1 + 1 − (−1)… лише для i ≥ 0
    skew = [[0, 0, 0], [1, 0, 0], [0, 1, 1], [0, 2, 1]]
    assert A.affine_dim(skew) == 3


@settings(max_examples=80, deadline=None)
@given(st.floats(-5, 5), seeds)
def test_hyperplane(c, seed):
    rng = np.random.default_rng(seed)
    w = rng.normal(size=4)
    point, direction = A.hyperplane(c, w)
    assert c + w @ point == pytest.approx(0, abs=1e-9)
    assert direction.shape == (3, 4) and np.allclose(direction @ w, 0)
    x = point + rng.normal(size=3) @ direction
    assert c + w @ x == pytest.approx(0, abs=1e-9)
    # усі рівняння тієї самої гіперплощини пропорційні: k·f дає ту саму множину
    p2, _d2 = A.hyperplane(2.5 * c, 2.5 * w)
    assert np.allclose(p2, point)


def test_hyperplane_constant_function():
    with pytest.raises(ValueError):
        A.hyperplane(1.0, [0, 0])


# ── Теорема 2, 3°: ядро розривної форми щільне ─────────────────────────────────


@pytest.mark.parametrize("p", [[1.0], [2.0, -1.0], [1.0, 0.0, 0.0, 5.0]])
def test_dense_kernel(p):
    p = np.array(p)
    for k in (1, 5, 10, 20):
        xk = A.project_to_kernel(p, k)
        assert np.polyval(xk, 3.0) == pytest.approx(0, abs=1e-6 * max(1, abs(np.polyval(p, 3.0))))
        a = A.dense_kernel_step(k)
        assert poly_sup01(a) == pytest.approx(3.0**-k) and np.polyval(a, 3.0) == pytest.approx(1)
    diff = A.project_to_kernel(p, 20) - np.pad(p, (21 - len(p), 0))
    assert poly_sup01(diff) < 1e-7 * max(1, abs(np.polyval(p, 3.0)))


# ── Опуклість ──────────────────────────────────────────────────────────────────


@settings(max_examples=60, deadline=None)
@given(seeds)
def test_convex_barycenters_in_hull(seed):
    """Барицентри з масами ≥ 0 лежать в опуклій оболонці — перевірка через опорні функції."""
    rng = np.random.default_rng(seed)
    pts = rng.normal(size=(5, 2))
    g = A.barycenter(pts, rng.uniform(0, 1, 5) + 1e-3)
    for d in rng.normal(size=(30, 2)):
        assert d @ g <= (pts @ d).max() + 1e-12


# ── Евклідові й ермітові простори ───────────────────────────────────────────────


def _spd(rng, n):
    m = rng.normal(size=(n, n))
    return m @ m.T + 0.5 * np.eye(n)


@settings(max_examples=100, deadline=None)
@given(seeds)
def test_cauchy_schwarz_minkowski(seed):
    rng = np.random.default_rng(seed)
    g = _spd(rng, 3)
    x, y = rng.normal(size=(2, 3))
    nx, ny = np.sqrt(A.form(g, x, x).real), np.sqrt(A.form(g, y, y).real)
    assert abs(A.form(g, x, y)) <= nx * ny + 1e-9
    assert np.sqrt(A.form(g, x + y, x + y).real) <= nx + ny + 1e-9
    assert A.discriminant_cs(g, x, y) <= 1e-9
    assert A.discriminant_cs(g, x, -2.5 * x) == pytest.approx(0, abs=1e-8)  # пропорційні


def test_cauchy_schwarz_semidefinite():
    """Теорема 2₂ потребує лише B(X,X) ≥ 0; але без додатної визначеності рівність можлива
    для непропорційних векторів."""
    g = np.diag([1.0, 0.0])
    x, y = np.array([1.0, 0.0]), np.array([1.0, 5.0])
    assert abs(A.form(g, x, y)) == pytest.approx(1.0)  # = √1·√1, хоча x ∦ y


@settings(max_examples=100, deadline=None)
@given(seeds)
def test_hermitian_cs(seed):
    rng = np.random.default_rng(seed)
    m = rng.normal(size=(3, 3)) + 1j * rng.normal(size=(3, 3))
    h = m @ m.conj().T + np.eye(3)
    x, y = rng.normal(size=(2, 3)) + 1j * rng.normal(size=(2, 3))
    assert A.form(h, y, x) == pytest.approx(np.conj(A.form(h, x, y)))  # ермітовість
    assert A.form(h, x, 2j * y) == pytest.approx(-2j * A.form(h, x, y))  # напівлінійність по Y
    assert abs(A.form(h, x, y)) <= np.sqrt(A.form(h, x, x).real * A.form(h, y, y).real) + 1e-9


@settings(max_examples=60, deadline=None)
@given(seeds, st.booleans())
def test_gram_schmidt(seed, cplx):
    rng = np.random.default_rng(seed)
    n = 4
    if cplx:
        m = rng.normal(size=(n, n)) + 1j * rng.normal(size=(n, n))
        g = m @ m.conj().T + np.eye(n)
        v = rng.normal(size=(n, n)) + 1j * rng.normal(size=(n, n))
    else:
        g = _spd(rng, n)
        v = rng.normal(size=(n, n))
    e = A.gram_schmidt(v, g)
    assert e.shape == (n, n)
    assert np.allclose(A.gram(e, g), np.eye(n), atol=1e-8)  # (III, 1; 23)


def test_gram_schmidt_skips_dependent():
    e = A.gram_schmidt([[1.0, 0, 0], [2.0, 0, 0], [1.0, 1, 0]])
    assert e.shape == (2, 3)


@settings(max_examples=100, deadline=None)
@given(seeds, st.booleans())
def test_riesz(seed, cplx):
    rng = np.random.default_rng(seed)
    if cplx:
        m = rng.normal(size=(3, 3)) + 1j * rng.normal(size=(3, 3))
        g = m @ m.conj().T + np.eye(3)
        alpha = rng.normal(size=3) + 1j * rng.normal(size=3)
        xs = rng.normal(size=(5, 3)) + 1j * rng.normal(size=(5, 3))
    else:
        g, alpha, xs = _spd(rng, 3), rng.normal(size=3), rng.normal(size=(5, 3))
    y = A.riesz_vector(alpha, g)
    for x in xs:
        assert A.form(g, x, y) == pytest.approx(alpha @ x)  # ⟨α, X⟩ = (X|Y)
    if cplx:  # γ напівлінійне: 2i·α ↦ −2i·Y
        assert np.allclose(A.riesz_vector(2j * alpha, g), -2j * y)


# ── Узагальнені простори і закон інерції ───────────────────────────────────────


@pytest.mark.parametrize(
    "g",
    [
        np.diag([1.0, 1, 1, -1]),
        np.array([[0.0, 1], [1, 0]]),  # усі базисні вектори ізотропні
        np.array([[0, 1j], [-1j, 0]]),  # ермітова, (X|X) = 0 на базисі
        np.array([[2.0, 1, 0], [1, -1, 3], [0, 3, 0]]),
    ],
)
def test_pseudo_orthonormal_and_inertia(g):
    basis, eps = A.pseudo_orthonormal(g)
    assert np.allclose(A.gram(basis, g), np.diag(eps), atol=1e-8)  # (III, 1; 25)
    p, q = A.inertia(g)
    assert ((eps > 0).sum(), (eps < 0).sum()) == (p, q)


def test_degenerate_rejected():
    with pytest.raises(ValueError):
        A.pseudo_orthonormal(np.diag([1.0, 0.0]))


@settings(max_examples=60, deadline=None)
@given(seeds)
def test_inertia_invariant(seed):
    """Закон інерції: (p, q) не змінюється при заміні базису g ↦ Pᵀ g P."""
    rng = np.random.default_rng(seed)
    g = np.diag([1.0, 1.0, -1.0, -1.0, -1.0])
    p = rng.normal(size=(5, 5))
    if abs(np.linalg.det(p)) < 1e-3:
        return
    assert A.inertia(p.T @ g @ p) == (2, 3)


@settings(max_examples=100, deadline=None)
@given(st.floats(-0.99, 0.99), st.floats(-5, 5), st.floats(-5, 5))
def test_lorentz_boost_preserves_interval(v, x, t):
    m = np.diag([1.0, -1.0])
    b = A.boost(v)
    assert np.allclose(b.T @ m @ b, m)
    w = b @ np.array([x, t])
    assert w[0] ** 2 - w[1] ** 2 == pytest.approx(
        x * x - t * t, abs=1e-6 * (1 + x * x + t * t) / (1 - v * v)
    )


def test_problem_legendre():
    """Задача 1: Грам — Шмідт для 1, x, x² з (f|g) = ∫₋₁¹ fg — нормовані многочлени Лежандра."""
    g = np.array([[(1 - (-1) ** (i + j + 1)) / (i + j + 1) for j in range(3)] for i in range(3)])
    e = A.gram_schmidt(np.eye(3), g)  # рядки — коефіцієнти при 1, x, x²
    legendre = np.array([[1, 0, 0], [0, 1, 0], [-0.5, 0, 1.5]])
    for k in range(3):
        expected = np.sqrt((2 * k + 1) / 2) * legendre[k]
        assert np.allclose(e[k], expected)
