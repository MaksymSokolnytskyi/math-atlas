"""Шварц, гл. III §3: похідна вздовж вектора, матриця Якобі, контрприклад (III, 3; 9), повна похідна
(теорема 8), градієнт, теореми 8₂–8₄, 9, 9₂ (білінійні), 10₂ і норма |||·|||₁."""

from __future__ import annotations

import numpy as np
import pytest
from hypothesis import given, settings
from hypothesis import strategies as st

from mathkit.core import derivatives as D

floats = st.floats(-3, 3, allow_nan=False)

# ── Похідна вздовж вектора і контрприклад (III, 3; 9) ────────────────────────────


@pytest.mark.parametrize("vx, vy", [(1.0, 0.0), (-2.0, 0.0), (1.0, 1.0), (0.3, -2.0), (0.0, 1.0)])
def test_schwartz_example_directional(vx, vy):
    """(III, 3; 10–11): уздовж (X, Y≠0) похідна 0, уздовж (X, 0) — X. Різницеві відношення
    (f(tv) − f(0))/t при t → 0 прямують до цього значення."""
    f = lambda p: D.schwartz_example(p[0], p[1])  # noqa: E731
    expected = D.schwartz_directional_at_origin(vx, vy)
    for t in [1e-3, -1e-3, 1e-4]:
        q = float(D.one_sided_directional(f, [0.0, 0.0], [vx, vy], t))
        assert q == pytest.approx(expected, abs=5 * abs(t))


def test_schwartz_example_discontinuous():
    """На параболі y = x² маємо f = 1/x³ → ∞ — функція розривна в нулі (с. 212)."""
    x = np.array([1e-1, 1e-2, 1e-3])
    assert np.allclose(D.schwartz_example(x, x**2), 1 / x**3)
    assert D.schwartz_example(1e-3, 1e-6) > 1e8


def test_schwartz_example_not_linear():
    """X ↦ D_X f(0) не лінійне (с. 213): D_{(1,0)} + D_{(0,1)} = 1 ≠ 0 = D_{(1,1)}."""
    d = D.schwartz_directional_at_origin
    assert d(1, 0) + d(0, 1) != d(1, 1)


@settings(max_examples=60, deadline=None)
@given(floats, floats, st.floats(-4, 4).filter(lambda s: abs(s) > 0.1))
def test_directional_homogeneous(vx, vy, lam):
    """(III, 3; 12): D_{λX} f(a) = λ D_X f(a) — навіть для «поганої» функції в точці a ≠ 0."""
    f = lambda p: np.sin(p[0]) * np.exp(p[1]) + p[0] * p[1] ** 2  # noqa: E731
    a = np.array([0.4, -0.7])
    lhs = D.directional(f, a, lam * np.array([vx, vy]), h=1e-5)
    rhs = lam * D.directional(f, a, np.array([vx, vy]), h=1e-5)
    assert lhs == pytest.approx(rhs, abs=1e-5 * (1 + abs(lam)) * (1 + abs(vx) + abs(vy)))


def test_partials_without_continuity():
    """xy/(x²+y²): ∂f/∂x(0) = ∂f/∂y(0) = 0, але на діагоналі f ≡ 1/2 — розривна (с. 224)."""
    f = lambda p: D.corner_example(p[0], p[1])  # noqa: E731
    assert np.allclose(D.jacobian(f, [0.0, 0.0]), 0)
    t = np.array([1e-2, 1e-5, 1e-8])
    assert np.allclose(D.corner_example(t, t), 0.5)


# ── Повна похідна: теорема 8, матриця Якобі ──────────────────────────────────────


def _smooth(p):
    x, y = p
    return np.array([x**2 * y, np.sin(x) + y**3, np.exp(x - y)])


def _smooth_jac(p):
    x, y = p
    return np.array([[2 * x * y, x**2], [np.cos(x), 3 * y**2], [np.exp(x - y), -np.exp(x - y)]])


@settings(max_examples=40, deadline=None)
@given(st.floats(-1.5, 1.5), st.floats(-1.5, 1.5), floats, floats)
def test_theorem8_directional_is_linear(x, y, vx, vy):
    """Теорема 8, (III, 3; 14): D_X f(a) = f'(a)·X — лінійне за X."""
    a, v = np.array([x, y]), np.array([vx, vy])
    assert np.allclose(D.directional(_smooth, a, v, 1e-5), _smooth_jac(a) @ v, atol=1e-6)


def test_jacobian_columns_are_partials():
    """(III, 3; 15₃), (III, 3; 16): стовпці матриці Якобі — частинні похідні ∂f/∂x_j."""
    a = np.array([0.3, -1.1])
    assert np.allclose(D.jacobian(_smooth, a), _smooth_jac(a), atol=1e-7)


def test_remainder_vanishes_iff_derivative():
    """(III, 3; 13): φ(h) → 0 для правильного L; для неправильного L — ні."""
    a = np.array([0.5, 0.2])
    jac = _smooth_jac(a)
    good = [D.worst_remainder(_smooth, a, jac, r) for r in [1e-1, 1e-2, 1e-3]]
    assert good[0] > good[1] > good[2] and good[2] < 1e-2
    bad = jac + np.array([[0, 0], [0, 0.1], [0, 0]])
    assert D.worst_remainder(_smooth, a, bad, 1e-4) > 0.09


def test_schwartz_example_no_total_derivative():
    """Єдиний кандидат L — (X, Y) ↦ X (з похідних уздовж векторів), але φ(h) не → 0."""
    f = lambda p: D.schwartz_example(p[0], p[1])  # noqa: E731
    lin = np.array([[1.0, 0.0]])
    for r in [1e-2, 1e-3]:
        h = np.array([r, r**2])  # на параболі
        assert D.remainder(f, [0.0, 0.0], lin, h) > 1 / r**3


def test_jacobian_determinant_area():
    """Якобіан — коефіцієнт зміни площі малого квадрата (с. 217)."""

    def polar(p):
        r, t = p
        return np.array([r * np.cos(t), r * np.sin(t)])

    a = np.array([2.0, 0.7])
    det = np.linalg.det(D.jacobian(polar, a))
    assert det == pytest.approx(2.0, rel=1e-6)  # якобіан полярних координат — r
    eps = 1e-4
    corners = [polar(a + eps * np.array(c)) for c in [(0, 0), (1, 0), (1, 1), (0, 1)]]
    xs, ys = np.array(corners).T
    area = 0.5 * abs(np.dot(xs, np.roll(ys, 1)) - np.dot(ys, np.roll(xs, 1)))
    assert area / eps**2 == pytest.approx(det, rel=1e-3)


# ── Градієнт ──────────────────────────────────────────────────────────────────────


@settings(max_examples=40, deadline=None)
@given(st.lists(floats, min_size=3, max_size=3), st.lists(floats, min_size=3, max_size=3))
def test_gradient_riesz(df, x):
    """(III, 3; 20): (X | grad f) = f'·X; в ортонормованому базисі grad = частинні (III, 3; 23)."""
    df, x = np.array(df), np.array(x)
    rng = np.random.default_rng(0)
    m = rng.normal(size=(3, 3))
    g = m @ m.T + 3 * np.eye(3)
    y = D.gradient(df, g)
    assert x @ g @ y == pytest.approx(df @ x, abs=1e-9)
    assert np.allclose(D.gradient(df), df)


def test_gradient_minkowski():
    """(III, 3; 24): для Мінковського ε = (−1, 1, 1, 1) часова координата градієнта — −∂f/∂x₀."""
    eta = np.diag([-1.0, 1, 1, 1])
    df = np.array([2.0, 0.5, -1.0, 3.0])
    assert np.allclose(D.gradient(df, eta), [-2.0, 0.5, -1.0, 3.0])


def test_tangent_plane():
    """(III, 3; 19₆): для z = x² + 3xy у (1, 2): c = 7, p = 2x + 3y = 8, q = 3x = 3."""
    c, p, q = D.tangent_plane(lambda x, y: x**2 + 3 * x * y, 1.0, 2.0)
    assert (c, p, q) == pytest.approx((7.0, 8.0, 3.0), abs=1e-6)


# ── Теореми 8₂–8₄, 9 ───────────────────────────────────────────────────────────────


def test_affine_derivative_constant():
    """Теорема 8₂: похідна афінного x ↦ Ax + b — стала A в кожній точці."""
    rng = np.random.default_rng(1)
    a_mat, b = rng.normal(size=(2, 3)), rng.normal(size=2)
    f = lambda x: a_mat @ x + b  # noqa: E731
    for _ in range(5):
        assert np.allclose(D.jacobian(f, rng.normal(size=3)), a_mat, atol=1e-7)


def test_sum_and_components():
    """Теорема 8₃: (f+g)' = f' + g'; теорема 8₄: похідна в добуток — набір похідних компонент."""
    a = np.array([0.1, 0.9])
    g = lambda p: np.array([p[0] * p[1], np.cos(p[1]), p[0]])  # noqa: E731
    jf, jg = D.jacobian(_smooth, a), D.jacobian(g, a)
    assert np.allclose(D.jacobian(lambda p: _smooth(p) + g(p), a), jf + jg, atol=1e-7)
    comps = [D.jacobian(lambda p, i=i: _smooth(p)[i : i + 1], a) for i in range(3)]
    assert np.allclose(np.vstack(comps), jf, atol=1e-7)


def test_theorem9_partial_derivative_maps():
    """Теорема 9, (III, 3; 29): E = E₁ × E₂ (ℝ² × ℝ¹); f'(a)(X₁, X₂) = ∂₁f·X₁ + ∂₂f·X₂."""

    def f(p):
        x1, x2 = p[:2], p[2:]
        return np.array([x1 @ x1 * x2[0], np.sin(x1[0] * x2[0]) + x1[1]])

    a = np.array([0.3, -0.4, 1.2])
    jac = D.jacobian(f, a)
    d1 = D.jacobian(lambda x1: f(np.r_[x1, a[2:]]), a[:2])
    d2 = D.jacobian(lambda x2: f(np.r_[a[:2], x2]), a[2:])
    x1, x2 = np.array([1.0, 2.0]), np.array([-0.5])
    assert np.allclose(jac @ np.r_[x1, x2], d1 @ x1 + d2 @ x2, atol=1e-6)


# ── Білінійні відображення: теорема 9₂ ────────────────────────────────────────────


@settings(max_examples=40, deadline=None)
@given(st.integers(0, 10_000))
def test_bilinear_increment(seed):
    """(III, 3; 38–39): ΔB − B(dx₁, a₂) − B(a₁, dx₂) = B(dx₁, dx₂), ‖·‖ ≤ ‖B‖‖dx₁‖‖dx₂‖."""
    rng = np.random.default_rng(seed)
    b = rng.normal(size=(2, 3, 4))
    a1, a2, dx1, dx2 = (
        rng.normal(size=3),
        rng.normal(size=4),
        rng.normal(size=3),
        rng.normal(size=4),
    )
    err = D.bilinear_increment_error(b, a1, a2, dx1, dx2)
    assert np.allclose(err, D.bilinear(b, dx1, dx2))
    norm_b = np.sqrt((b**2).sum())  # ‖B‖ ≤ норми Фробеніуса тензора
    assert np.linalg.norm(err) <= norm_b * np.linalg.norm(dx1) * np.linalg.norm(dx2) + 1e-12


def test_bilinear_derivative_matches_numeric():
    """(III, 3; 35): B'(a₁, a₂)(X₁, X₂) = B(X₁, a₂) + B(a₁, X₂) — збігається з матрицею Якобі."""
    rng = np.random.default_rng(3)
    b = rng.normal(size=(2, 3, 2))
    a1, a2 = rng.normal(size=3), rng.normal(size=2)
    f = lambda p: D.bilinear(b, p[:3], p[3:])  # noqa: E731
    assert np.allclose(D.bilinear_derivative(b, a1, a2), D.jacobian(f, np.r_[a1, a2]), atol=1e-7)


def test_matrix_product_rule():
    """Множення матриць білінійне ⇒ d(AB) = dA·B + A·dB (окремий випадок (III, 3; 36))."""
    rng = np.random.default_rng(4)
    a, b, da, db = (rng.normal(size=(3, 3)) for _ in range(4))
    eps = 1e-6
    numeric = ((a + eps * da) @ (b + eps * db) - a @ b) / eps
    assert np.allclose(numeric, da @ b + a @ db, atol=1e-5)


def test_bilinear_derivative_norm():
    """(III, 3; 40₂–40₄): ‖B'(x)‖ ≤ 2‖B‖‖x‖; з нормою ‖x₁‖ + ‖x₂‖ — навіть ≤ ‖B‖ max(‖x₁‖, ‖x₂‖)."""
    b = np.zeros((1, 2, 2))
    b[0] = np.eye(2)  # B(x, y) = (x | y), ‖B‖ = 1
    rng = np.random.default_rng(5)
    for _ in range(20):
        a1, a2 = rng.normal(size=2), rng.normal(size=2)
        op = np.linalg.norm(D.bilinear_derivative(b, a1, a2), 2)
        assert op <= 2 * np.linalg.norm(np.r_[a1, a2]) + 1e-12


# ── Комплексна і дійсна похідні (зауваження 1°) ───────────────────────────────────


def test_complex_vs_real_derivative():
    """z ↦ z² ℂ-диференційовна: дійсна матриця має вигляд [[a, −b], [b, a]] і дорівнює множенню
    на 2z. z ↦ z̄ ℝ-диференційовна, але матриця diag(1, −1) не ℂ-лінійна."""
    z = 0.7 - 0.4j
    m = D.real_jacobian_of_complex(lambda w: w * w, z)
    assert D.is_complex_linear(m)
    assert m[0, 0] + 1j * m[1, 0] == pytest.approx(2 * z, abs=1e-6)
    conj = D.real_jacobian_of_complex(np.conj, z)
    assert np.allclose(conj, np.diag([1.0, -1.0]), atol=1e-7)
    assert not D.is_complex_linear(conj)


# ── Контингенція (теорема 8A) ─────────────────────────────────────────────────────


def test_contingent_graph_is_line():
    """Теорема 8A: контингенція графіка диференційовної функції — пряма Y = f'(a)X (два
    протилежні напрями); для |x| у нулі — два промені, що не утворюють прямої."""
    x = np.linspace(-1, 1, 20001)
    smooth = D.contingent_directions(np.c_[x, np.sin(x)], np.array([0.0, 0.0]))
    assert np.allclose(np.sort(np.abs(smooth)), [np.pi / 4, 3 * np.pi / 4], atol=0.09)
    kink = D.contingent_directions(np.c_[x, np.abs(x)], np.array([0.0, 0.0]))
    assert np.allclose(np.sort(kink), [np.pi / 4, 3 * np.pi / 4], atol=0.09)
    # обидва промені вгору — протилежного (−X, −Y) немає: це конус, а не підпростір
    assert all(np.sin(a) > 0 for a in kink)


# ── Простір (F^Ω)_{b;1}: теорема 10₂ ───────────────────────────────────────────────


def test_c1_norm_stronger():
    """fₙ = sin(n²x)/n → 0 рівномірно, а |||fₙ|||₁ = n → ∞: збіжність у (F^Ω)_{b;1} сильніша;
    і ‖f'‖ ≤ |||f|||₁ (норма f ↦ f' ≤ 1, теорема 10₂)."""
    x = np.linspace(0, 2 * np.pi, 200001)
    for n in [2, 5, 10]:
        f, df = np.sin(n**2 * x) / n, n * np.cos(n**2 * x)
        assert np.max(np.abs(f)) == pytest.approx(1 / n, rel=1e-3)
        assert D.c1_norm(f, df) == pytest.approx(n, rel=1e-6)
        assert np.max(np.abs(df)) <= D.c1_norm(f, df)
