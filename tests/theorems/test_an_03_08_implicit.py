"""Шварц, гл. III §8: теорема 25 (існування й неперервність неявної функції через стиснення),
теорема 26 (похідна −Q⁻¹P), теорема 27 (обернення u ↦ u⁻¹), теорема 28, частковий випадок
E = F = G = 𝕂 (вертикальна дотична, особливі точки, гілки), теорема 29 (обернена функція),
контрприклади до відкритих відображень, теорема 31 і формули (III, 8; 48)."""

from __future__ import annotations

from itertools import pairwise

import numpy as np
import pytest
from hypothesis import given, settings
from hypothesis import strategies as st

from mathkit.core import derivatives as D
from mathkit.core import implicit as I

# ── Теорема 25 ────────────────────────────────────────────────────────────────────


def _circle(x, y):
    return np.array([x**2 + y[0] ** 2 - 1.0])


def test_theorem25_contraction_converges():
    """Φ(λ, Y) = Y − Q⁻¹f₁ стискає з k ≤ 1/2 поблизу (a, b) (III, 8; 10–13): кроки спадають
    принаймні вдвічі, і розв'язок — верхня півкола."""
    b = 0.8  # (a, b) = (0.6, 0.8)
    q = np.array([[2 * b]])
    for x in [0.55, 0.6, 0.65]:
        y, steps = I.contraction_solve(_circle, q, x, [b])
        assert y[0] == pytest.approx(np.sqrt(1 - x**2), abs=1e-12)
        ratios = [s1 / s0 for s0, s1 in pairwise(steps[:6]) if s0 > 1e-14]
        assert all(r <= 0.5 for r in ratios)


def test_theorem25_uniqueness_needs_neighbourhood_b():
    """Єдиність — лише в кулі B біля b: x² + y² = 1 має ще розв'язок −√(1−x²) поза B."""
    x = 0.6
    up = I.newton_solve(_circle, lambda x, y: np.array([[2 * y[0]]]), x, [0.8])
    down = I.newton_solve(_circle, lambda x, y: np.array([[2 * y[0]]]), x, [-0.8])
    assert up[0] == pytest.approx(0.8) and down[0] == pytest.approx(-0.8)


def test_theorem25_fails_when_q_singular():
    """∂f/∂y(a, b) = 0 у (1, 0): при x > 1 розв'язків немає, при x < 1 — два близьких до 0."""
    for x in [1.001, 1.01]:
        assert 1 - x**2 < 0
    x = 0.999
    roots = [np.sqrt(1 - x**2), -np.sqrt(1 - x**2)]
    assert abs(roots[0] - roots[1]) < 0.1  # обидва в будь-якій малій кулі біля b = 0 для x → 1


# ── Теорема 26 і правило (III, 8; 23–24) ─────────────────────────────────────────


@settings(max_examples=30, deadline=None)
@given(st.floats(-0.7, 0.7))
def test_theorem26_derivative_formula(x):
    """g'(a) = −Q⁻¹P (III, 8; 16): для кола g'(x) = −x/y."""
    y = np.sqrt(1 - x**2)
    g_prime = I.implicit_derivative(np.array([[2 * x]]), np.array([[2 * y]]))[0, 0]
    h = 1e-6
    num = (np.sqrt(1 - (x + h) ** 2) - np.sqrt(1 - (x - h) ** 2)) / (2 * h)
    assert g_prime == pytest.approx(num, abs=1e-7)


def test_theorem26_system_41():
    """(III, 8; 41): матриця ∂G/∂x = −(∂F/∂y)⁻¹(∂F/∂x) для системи з двох рівнянь."""

    def big_f(x, y):
        return np.array([y[0] ** 3 + y[1] - x[0] * x[1], y[0] + y[1] ** 3 - x[0] - x[1] ** 2])

    def dfdy(x, y):
        return np.array([[3 * y[0] ** 2, 1.0], [1.0, 3 * y[1] ** 2]])

    def dfdx(x, y):
        return np.array([[-x[1], -x[0]], [-1.0, -2 * x[1]]])

    x0 = np.array([1.0, 1.2])
    y0 = I.newton_solve(big_f, dfdy, x0, [0.8, 0.9])
    jac = I.implicit_derivative(dfdx(x0, y0), dfdy(x0, y0))

    def g(x):
        return I.newton_solve(big_f, dfdy, x, y0)

    assert np.allclose(jac, D.jacobian(g, x0, h=1e-6), atol=1e-6)


# ── Теорема 27 ────────────────────────────────────────────────────────────────────


@settings(max_examples=30, deadline=None)
@given(st.integers(0, 10_000))
def test_theorem27_inverse_derivative(seed):
    """(III, 8; 25): d(u⁻¹) = −u⁻¹ du u⁻¹; (III, 8; 27): похибка ≤ ‖u⁻¹‖²‖du‖²/(‖u⁻¹‖⁻¹ − ‖du‖)."""
    rng = np.random.default_rng(seed)
    u = np.eye(3) * 2 + 0.3 * rng.normal(size=(3, 3))
    du = 1e-3 * rng.normal(size=(3, 3))
    exact = np.linalg.inv(u + du) - np.linalg.inv(u)
    lin = I.inverse_derivative(u, du)
    err = np.linalg.norm(exact - lin, 2)
    assert err <= I.second_order_bound(u, du) + 1e-15
    assert err < 0.05 * np.linalg.norm(lin, 2)  # другий порядок малості проти першого


def test_neumann_series_26():
    """(III, 8; 26): ряд Неймана збігається до (u₀ + du)⁻¹ при ‖du‖ < ‖u₀⁻¹‖⁻¹."""
    u0 = np.array([[2.0, 0.3], [0.1, 1.5]])
    du = np.array([[0.2, -0.1], [0.05, 0.3]])
    assert np.linalg.norm(du, 2) < 1 / np.linalg.norm(np.linalg.inv(u0), 2)
    errs = [
        np.linalg.norm(I.neumann_inverse(u0, du, k) - np.linalg.inv(u0 + du)) for k in (2, 5, 20)
    ]
    assert errs[0] > errs[1] > errs[2] and errs[2] < 1e-10


def test_matrix_inverse_t_derivatives():
    """(III, 8; 34) і формула для d²(M⁻¹)/dt² (с. 316) для M(t) = [[1+t², t], [sin t, 2]]."""

    def m(t):
        return np.array([[1 + t**2, t], [np.sin(t), 2.0]])

    t, h = 0.4, 1e-4
    dm = np.array([[2 * t, 1.0], [np.cos(t), 0.0]])
    d2m = np.array([[2.0, 0.0], [-np.sin(t), 0.0]])
    num1 = (np.linalg.inv(m(t + h)) - np.linalg.inv(m(t - h))) / (2 * h)
    assert np.allclose(num1, I.inverse_derivative(m(t), dm), atol=1e-7)
    num2 = (np.linalg.inv(m(t + h)) - 2 * np.linalg.inv(m(t)) + np.linalg.inv(m(t - h))) / h**2
    assert np.allclose(num2, I.inverse_matrix_second(m(t), dm, d2m), atol=1e-5)


def test_one_sided_inverse_not_unique():
    """Обернений справа може бути не єдиним: для u = [1 0] (ℝ² → ℝ) будь-який (1, c)ᵀ."""
    u = np.array([[1.0, 0.0]])
    for c in (0.0, 2.0, -5.0):
        assert np.allclose(u @ np.array([[1.0], [c]]), [[1.0]])


# ── Скалярний випадок: вертикальна дотична, особливі точки, гілки ────────────────


def test_vertical_tangent():
    """∂f/∂y = 0, ∂f/∂x ≠ 0 у (1, 0) кола: x = h(y) = √(1−y²), h'(0) = 0."""
    y, hstep = 0.0, 1e-6
    hp = (np.sqrt(1 - (y + hstep) ** 2) - np.sqrt(1 - (y - hstep) ** 2)) / (2 * hstep)
    assert abs(hp) < 1e-9


def test_double_point_lemniscate():
    """(x² + y²)² = x² − y²: у нулі r = −2, s = 0, t = 2 ⇒ гілки з нахилами ±1 (III, 8; 38₃)."""
    assert np.allclose(I.branch_slopes(-2.0, 0.0, 2.0), [-1.0, 1.0])
    # ∂G/∂m(0, m₀) = s + m₀t ≠ 0 у коренях (III, 8; 38₄)
    assert all(abs(0.0 + m * 2.0) > 0 for m in (-1.0, 1.0))
    # точки лемніскати біля нуля справді мають |y/x| → 1
    phi = np.array([np.pi / 4 - 1e-3, np.pi / 4 - 1e-5])
    rho = np.sqrt(np.cos(2 * phi))
    assert np.allclose(np.tan(phi), (rho * np.sin(phi)) / (rho * np.cos(phi)))
    assert abs(np.tan(phi[-1]) - 1) < 1e-4


def test_isolated_point_and_folium():
    """x² + y² = 0 — ізольована точка (тричлен 2 + 2m² без коренів); декартів лист x³ + y³ = 3xy:
    r = 0, s = −3, t = 0 ⇒ гілка з нахилом 0 (друга — вертикальна)."""
    assert len(I.branch_slopes(2.0, 0.0, 2.0)) == 0
    assert np.allclose(I.branch_slopes(0.0, -3.0, 0.0), [0.0])


# ── Теорема 29 і відкриті відображення ───────────────────────────────────────────


def test_theorem29_inverse_function_polar():
    """(III, 8; 43): (f⁻¹)'(b) = (f'(a))⁻¹ для f(ρ, φ) = (ρ cos φ, ρ sin φ) у (2, 0.7)."""

    def f(p):
        return np.array([p[0] * np.cos(p[1]), p[0] * np.sin(p[1])])

    def finv(q):
        return np.array([np.hypot(q[0], q[1]), np.arctan2(q[1], q[0])])

    a = np.array([2.0, 0.7])
    jf = D.jacobian(f, a)
    jinv = D.jacobian(finv, f(a))
    assert np.allclose(jinv, np.linalg.inv(jf), atol=1e-6)


def test_open_map_counterexamples():
    """С. 313: x³ — гомеоморфізм з f'(0) = 0, а ∛y не диференційовна в 0; z² на ℂ∖{0} — локальний
    гомеоморфізм, але не ін'єктивний; проєкція (x, y) ↦ x відкрита, але не локальний гомеоморфізм."""
    h = np.array([1e-3, 1e-6, 1e-9])
    assert np.all(np.diff(np.cbrt(h) / h) > 0)  # різницеве відношення ∛y → ∞
    z = np.exp(1j * np.linspace(0, 2 * np.pi, 9))[:-1]
    assert np.allclose(z**2, (-z) ** 2)
    jac_proj = np.array([[1.0, 0.0]])
    assert np.linalg.matrix_rank(jac_proj) == 1  # сюр'єктивна (теорема 30), але не оборотна


def test_theorem30_surjective_restriction():
    """Доведення теореми 30: сюр'єктивне f'(a): ℝ³ → ℝ² оборотне на підпросторі E₀ = span(X₁, X₂)."""
    fp = np.array([[1.0, 2.0, 0.5], [0.0, 1.0, 3.0]])
    xs = np.linalg.lstsq(fp, np.eye(2), rcond=None)[0]  # X_i з f'(a)X_i = f_i
    assert np.allclose(fp @ xs, np.eye(2))
    assert abs(np.linalg.det(fp @ xs)) > 0


# ── Теорема 31: другі похідні неявної функції ────────────────────────────────────


def test_theorem31_second_partials_sphere():
    """(III, 8; 48) для x² + y² + z² = 1, z > 0: порівняння з z = √(1 − x² − y²)."""
    x, y = 0.3, -0.2
    z = np.sqrt(1 - x * x - y * y)
    d = {
        "x": 2 * x,
        "y": 2 * y,
        "z": 2 * z,
        "xx": 2.0,
        "yy": 2.0,
        "zz": 2.0,
        "xy": 0.0,
        "xz": 0.0,
        "yz": 0.0,
    }
    p, q, r, s, t = I.implicit_second_partials(d)
    zf = lambda u: np.sqrt(1 - u[0] ** 2 - u[1] ** 2)  # noqa: E731
    hess = D.hessian(zf, [x, y], h=1e-4)
    assert p == pytest.approx(-x / z) and q == pytest.approx(-y / z)
    assert np.allclose([[r, s], [s, t]], hess, atol=1e-6)


def test_theorem31_taylor_method_53():
    """(III, 8; 53): r, s, t з рівнянь Тейлор-методу збігаються з (III, 8; 48) — загальна f."""
    rng = np.random.default_rng(3)
    d = dict(
        zip(["x", "y", "z", "xx", "xy", "yy", "xz", "yz", "zz"], rng.normal(size=9), strict=True)
    )
    d["z"] = 1.5
    p, q, r, s, t = I.implicit_second_partials(d)
    assert d["z"] * r + d["xx"] + d["zz"] * p**2 + 2 * d["xz"] * p == pytest.approx(0, abs=1e-12)
    assert d["z"] * s + d["zz"] * p * q + d["yz"] * p + d["xz"] * q + d["xy"] == pytest.approx(
        0, abs=1e-12
    )
    assert d["z"] * t + d["yy"] + d["zz"] * q**2 + 2 * d["yz"] * q == pytest.approx(0, abs=1e-12)


# ── Контрприклад на неперервність ∂f/∂y і задачі ─────────────────────────────────


def test_counterexample_discontinuous_partial():
    """g(y) = y + 2y² sin(1/y): g'(0) = 1 оборотна, але g' розривна, і рівняння g(y) = x має
    кілька розв'язків у як завгодно малій кулі біля 0 — єдиність у теоремі 25 гине."""

    def g(y):
        return np.where(y == 0, 0.0, y + 2 * y**2 * np.sin(1 / np.where(y == 0, 1, y)))

    for beta in (1e-1, 1e-2):
        ys = np.linspace(beta / 10, beta, 200_001)
        vals = g(ys)
        assert np.any(np.diff(vals) < 0)  # g не монотонна на ]0, β] ⇒ не ін'єктивна


def _folium(x, y):
    return np.array([x**3 + y[0] ** 3 - 3 * x * y[0]])


def test_problem1_folium():
    """Задача 1: y' = −1, y'' = −32/3 у (3/2, 3/2) на декартовому листі."""

    def dfy(x, y):
        return np.array([[3 * y[0] ** 2 - 3 * x]])

    def g(x):
        return I.newton_solve(_folium, dfy, x, [1.5])[0]

    h = 1e-4
    d1 = (g(1.5 + h) - g(1.5 - h)) / (2 * h)
    d2 = (g(1.5 + h) - 2 * g(1.5) + g(1.5 - h)) / h**2
    assert d1 == pytest.approx(-1.0, abs=1e-6)
    assert d2 == pytest.approx(-32 / 3, abs=1e-3)
    fx, fy, fxx, fxy, fyy = 9 / 4, 9 / 4, 9.0, -3.0, 9.0
    formula = -(fxx * fy**2 - 2 * fxy * fx * fy + fyy * fx**2) / fy**3
    assert formula == pytest.approx(-32 / 3)


def test_problem2_exp_map():
    """Задача 2: f(x, y) = eˣ(cos y, sin y) — якобіан e²ˣ ≠ 0, але f(x, y) = f(x, y + 2π);
    (f⁻¹)'(f(0, π/4)) = поворот на −π/4 (III, 8; 43)."""

    def f(p):
        return np.exp(p[0]) * np.array([np.cos(p[1]), np.sin(p[1])])

    def finv(w):
        return np.array([np.log(np.hypot(*w)), np.arctan2(w[1], w[0])])

    a = np.array([0.0, np.pi / 4])
    assert np.allclose(f(a), f(a + np.array([0.0, 2 * np.pi])))
    c = s = np.sqrt(0.5)
    assert np.allclose(D.jacobian(finv, f(a)), [[c, s], [-s, c]], atol=1e-6)


def test_problem3_ridge_hypergradient():
    """Задача 3: w*(λ) = (XᵀX + λI)⁻¹Xᵀy, dw*/dλ = −(XᵀX + λI)⁻¹w* (теорема 26)."""
    rng = np.random.default_rng(0)
    x, y = rng.normal(size=(20, 4)), rng.normal(size=20)

    def w_star(lam):
        return np.linalg.solve(x.T @ x + lam * np.eye(4), x.T @ y)

    lam, h = 0.7, 1e-6
    implicit = -np.linalg.solve(x.T @ x + lam * np.eye(4), w_star(lam))
    assert np.allclose(implicit, (w_star(lam + h) - w_star(lam - h)) / (2 * h), atol=1e-6)
