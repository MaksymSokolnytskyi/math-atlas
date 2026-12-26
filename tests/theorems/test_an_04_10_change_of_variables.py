"""Шварц, гл. IV §10 (с. 742–759) як тести: заміна змінних у кратних інтегралах (теорема 102,
(IV, 10; 1)), контрприклад без бієктивності (12) і формула з кратністю (23₂), наслідки 3–6
(образ міри лінійного відображення, межа відношення мір), полярні (17) і сферичні (19)–(20)
координати, образ критичних точок (теорема 102₂), незалежність об'єму від ортонормованої
системи (теорема 103), визначник Грама (25)–(26), тотожність Лагранжа (27)–(28), основа × висота
(теорема 104), нерівність Адамара (28₂), площа проєкції (теорема 105); контрприклади на умови."""

from __future__ import annotations

import math

import numpy as np
import pytest
from hypothesis import given, settings
from hypothesis import strategies as st

from mathkit.core import change_of_variables as C

SEEDS = st.integers(0, 10_000)


# ── Теорема 102 і наслідки ─────────────────────────────────────────────────────────────────


def test_thm102_polar_gaussian_moment():
    """(IV, 10; 1) для полярних координат і f(x, y) = (x² + 2y²)e^{−x²−y²}: обидві частини = 3π/2."""

    def f(x):
        return (x[0] ** 2 + 2 * x[1] ** 2) * math.exp(-(x[0] ** 2) - x[1] ** 2)

    lhs = C.integral_box(f, [(-8, 8), (-8, 8)])
    rhs = C.change_of_variables(f, C.polar, [(0, 8), (0, 2 * math.pi)], jac=lambda m: m[0])
    assert math.isclose(lhs, 1.5 * math.pi, rel_tol=1e-6)
    assert math.isclose(rhs, lhs, rel_tol=1e-6)


@settings(max_examples=15, deadline=None)
@given(SEEDS)
def test_thm102_random_diffeo(seed):
    """(IV, 10; 1) для дифеоморфізму ξ(t) = At + ε(sin t₂, sin t₁) (|ε| малий — ξ' оборотна)
    і гладкої f з компактним (практично) носієм."""
    rng = np.random.default_rng(seed)
    Q1, Q2 = C.random_orthonormal_frame(2, rng), C.random_orthonormal_frame(2, rng)
    A = Q1 @ np.diag(rng.uniform(0.7, 1.5, size=2)) @ Q2  # σ_min(A) ≥ 0.7
    eps = 0.3 * rng.uniform(-1, 1)  # |ε| < σ_min ⇒ ξ' оборотна, ξ — дифеоморфізм ℝ²

    def xi(t):
        return A @ t + eps * np.array([math.sin(t[1]), math.sin(t[0])])

    def f(x):
        return math.exp(-(x[0] ** 2 + x[1] ** 2) * 2)

    lhs = C.integral_box(f, [(-5, 5), (-5, 5)])
    rhs = C.change_of_variables(f, xi, [(-9, 9), (-9, 9)])
    assert math.isclose(lhs, math.pi / 2, rel_tol=1e-5)
    assert math.isclose(rhs, lhs, rel_tol=1e-3)


def test_remark_bijectivity_needed():
    """(IV, 10; 12): t ↦ t² не гомеоморфізм ]−1, 1[ на [0, 1[ — 2 ≠ 1; (13): орієнтована
    формула (теорема 93) дає 0 = 0."""
    lhs, rhs = C.square_counterexample()
    assert math.isclose(lhs, 2.0) and rhs == 1.0
    assert abs(C.oriented_square()) < 1e-12


def test_cor2_23_area_formula_with_multiplicity():
    """(IV, 10; 23₂): ∫ f ν dx = ∫ f(ξ)|ξ'| dt; для t ↦ t² на ]−1, 1[ ν = 2 на ]0, 1[."""
    rhs, lhs = C.area_formula_1d(lambda x: math.cos(x), lambda t: t * t, lambda t: 2 * t, -1, 1)
    assert math.isclose(rhs, 2 * math.sin(1), rel_tol=1e-6)
    assert math.isclose(lhs, rhs, rel_tol=1e-3)
    assert C.multiplicity_1d(lambda t: t * t, 0.25, np.linspace(-1, 1, 2001)) == 2


@settings(max_examples=20, deadline=None)
@given(SEEDS)
def test_cor5_linear_image(seed):
    """Наслідок 5: mes ξ(A) = |Δ| mes A (Монте-Карло для одиничного круга)."""
    rng = np.random.default_rng(seed)
    M = rng.normal(size=(2, 2)) + 1.5 * np.eye(2)

    def disk(x):
        return x @ x <= 1

    box = C.bounding_box(M, [(-1, 1), (-1, 1)])
    est = C.mc_measure(C.linear_image_indicator(M, disk), box, 40_000, rng)
    exact = abs(np.linalg.det(M)) * math.pi
    se = float(np.prod(box[:, 1] - box[:, 0])) / math.sqrt(40_000)
    assert abs(est - exact) < 5 * se


def test_cor5_degenerate_and_homothety():
    """Δ = 0: образ — у прямій, міра 0; гомотетія k: mes kA = |k|ⁿ mes A."""
    M = np.array([[1.0, 2.0], [2.0, 4.0]])
    pts = np.random.default_rng(0).uniform(-1, 1, size=(2000, 2)) @ M.T
    assert C.image_cover_measure(pts, 0.01) < C.image_cover_measure(pts, 0.1)
    assert C.image_cover_measure(pts, 0.002) < 0.1
    for k in (0.5, -2.0, 3.0):
        assert math.isclose(C.parallelepiped_volume(k * np.eye(3)), abs(k) ** 3)


@settings(max_examples=30, deadline=None)
@given(SEEDS, st.integers(1, 5))
def test_cor5_2_parallelepiped(seed, n):
    """Наслідок 5₂: об'єм паралелепіпеда = |det|; для n = 2 — перевірка Монте-Карло."""
    rng = np.random.default_rng(seed)
    X = rng.normal(size=(n, n))
    assert math.isclose(C.parallelepiped_volume(X), C.n_area(X), rel_tol=1e-7, abs_tol=1e-9)
    if n == 2:
        X = X + 2 * np.eye(2)
        box = C.bounding_box(X.T, [(0, 1), (0, 1)])
        est = C.mc_measure(C.in_parallelepiped(X), box, 30_000, rng)
        se = float(np.prod(box[:, 1] - box[:, 0])) / math.sqrt(30_000)
        assert abs(est - C.parallelepiped_volume(X)) < 5 * se


@settings(max_examples=10, deadline=None)
@given(SEEDS)
def test_cor6_ratio_tends_to_jacobian(seed):
    """Наслідок 6 і (IV, 10; 15): |mes ξ(A)/mes A − |det ξ'(a)|| ≤ sup_A ||det ξ'| − |det ξ'(a)||
    → 0 при стягуванні A до a."""
    rng = np.random.default_rng(seed)
    a = rng.uniform(0.5, 2, size=2)

    def jac(m):
        return m[0]  # полярні координати: det = r

    prev = math.inf
    for r in (0.4, 0.1, 0.02):
        ratio = C.ratio_to_jacobian(C.polar, a, r, jac=jac)
        err = abs(ratio - abs(jac(a)))
        assert err <= C.ratio_error_bound(jac, a, r) + 1e-9
        assert err <= prev + 1e-12
        prev = err
    # для полярних det лінійний за r — середнє по кубу дорівнює значенню в центрі
    assert prev < 1e-8


def test_polar_closure_boundary_null():
    """(IV, 10; 17): заміна Ω на Ω̄ не змінює інтеграла — межа має міру нуль; ∫∫ e^{−r²} = π."""
    assert math.isclose(C.gaussian_integral_polar(), math.pi, rel_tol=1e-9)


@settings(max_examples=30, deadline=None)
@given(st.floats(0.1, 3), st.floats(0.05, 3.09), st.floats(0, 6.28))
def test_eq19_20_spherical_geometric_jacobian(r, theta, phi):
    """(19): ∂P/∂r = i, ∂P/∂θ = r j, ∂P/∂φ = r sin θ k, (i, j, k) ортонормований ⇒
    det P' = ±r² sin θ (20). Порівнюємо з чисельною матрицею Якобі."""
    m = np.array([r, theta, phi])
    frame = C.spherical_frame(theta, phi)
    assert np.allclose(frame @ frame.T, np.eye(3), atol=1e-12)
    J = C.spherical_partials(r, theta, phi)
    assert np.allclose(J, C.jacobian(C.spherical, m), atol=1e-5)
    assert math.isclose(abs(np.linalg.det(J)), r * r * math.sin(theta), rel_tol=1e-9)


def test_eq20_ball_volume_spherical():
    """(IV, 10; 20) для f = 1 на кулі: ∫∫∫ r² sin θ dr dθ dφ = 4π/3; у ℝⁿ — ω_n (і рекурсія)."""
    v = C.integral_box(
        lambda m: m[0] ** 2 * math.sin(m[1]), [(0, 1), (0, math.pi), (0, 2 * math.pi)]
    )
    assert math.isclose(v, 4 * math.pi / 3, rel_tol=1e-9)
    for n in range(1, 9):
        assert math.isclose(C.ball_volume(n), C.ball_volume_recursive(n), rel_tol=1e-12)
    v4 = C.integral_box(
        C.hyperspherical_jacobian, [(0, 1), (0, math.pi), (0, math.pi), (0, 2 * math.pi)]
    )
    assert math.isclose(v4, C.ball_volume(4), rel_tol=1e-8)


@settings(max_examples=20, deadline=None)
@given(st.floats(0.2, 2), st.floats(0.1, 3.0), st.floats(0.1, 3.0), st.floats(0, 6.2))
def test_hyperspherical_jacobian_r4(r, t1, t2, phi):
    """Якобіан сферичних координат у ℝ⁴: r³ sin²θ₁ sin θ₂."""
    m = np.array([r, t1, t2, phi])
    assert math.isclose(
        abs(C.jac_det(C.hyperspherical, m)), C.hyperspherical_jacobian(m), rel_tol=1e-4
    )


def test_thm102_2_critical_image_null():
    """Теорема 102₂: збірка ξ(x, y) = (x, y³ + xy), det ξ' = 3y² + x; критична множина —
    парабола x = −3y², її образ — крива з вістрям; покриття квадратиками → 0."""
    ys = np.linspace(-1.5, 1.5, 20001)
    img = C.cusp_critical_image(ys)
    crit = np.column_stack([-3 * ys**2, ys])
    assert np.allclose([C.cusp_jacobian(p) for p in crit], 0)
    assert np.allclose([C.cusp_map(p) for p in crit[::500]], img[::500])
    m1, m2, m3 = (C.image_cover_measure(img, e) for e in (0.1, 0.01, 0.001))
    assert m1 > m2 > m3 and m3 < 0.05
    # кратність ν: 3 прообрази всередині вістря, 1 — зовні (наслідок 2, (23₂))
    assert C.cusp_preimage_count(-3.0, 0.0) == 3 and C.cusp_preimage_count(3.0, 0.0) == 1


def test_thm102_2_needs_c1_peano_remark():
    """Зауваження після наслідку 1: для лише неперервних відображень твердження хибне — крива
    Пеано (тут: ламані-наближення Гільберта) заповнює квадрат: покриття не прямує до 0."""

    def hilbert(order):
        pts = [(0.0, 0.0)]
        n = 2**order
        out = []
        for d in range(n * n):
            x = y = 0
            t = d
            s = 1
            while s < n:
                rx = 1 & (t // 2)
                ry = 1 & (t ^ rx)
                if ry == 0:
                    if rx == 1:
                        x, y = s - 1 - x, s - 1 - y
                    x, y = y, x
                x += s * rx
                y += s * ry
                t //= 4
                s *= 2
            out.append(((x + 0.5) / n, (y + 0.5) / n))
        return np.array(out if out else pts)

    pts = hilbert(6)
    assert C.image_cover_measure(pts, 1 / 64) > 0.99


# ── Об'єми: теореми 103–105 ────────────────────────────────────────────────────────────────


@settings(max_examples=30, deadline=None)
@given(SEEDS, st.integers(1, 5))
def test_thm103_volume_independent_of_frame(seed, N):
    """Теорема 103: перехід між ортонормованими системами (24) має |Δ| = 1 ⇒ dx = dy;
    наслідок — об'єм паралелепіпеда однаковий в обох системах."""
    rng = np.random.default_rng(seed)
    E, F = C.random_orthonormal_frame(N, rng), C.random_orthonormal_frame(N, rng)
    a, b = rng.normal(size=N), rng.normal(size=N)
    _shift, M = C.frame_change(a, E, b, F)
    assert math.isclose(abs(np.linalg.det(M)), 1.0, rel_tol=1e-10)
    X = rng.normal(size=(N, N))  # координати в системі E
    assert math.isclose(C.parallelepiped_volume(X @ M.T), C.parallelepiped_volume(X), rel_tol=1e-9)
    # нелінійна (неортонормована) система змінює «об'єм»: контрприклад на умову
    S = np.diag(np.arange(1, N + 1, dtype=float))
    if N > 1:
        assert not math.isclose(C.parallelepiped_volume(X @ S.T), C.parallelepiped_volume(X))


@settings(max_examples=30, deadline=None)
@given(SEEDS, st.integers(1, 4), st.integers(0, 3))
def test_eq25_26_gram_and_cauchy_binet(seed, n, extra):
    """(25)–(26): S² = det Грама — не залежить від системи координат; = Σ квадратів n-мінорів
    (узагальнення (28) — Коші — Біне); залежні вектори ⇒ 0."""
    rng = np.random.default_rng(seed)
    N = n + extra
    X = rng.normal(size=(n, N))
    s2 = C.n_area(X) ** 2
    assert math.isclose(s2, C.cauchy_binet_sum(X), rel_tol=1e-8)
    Q = C.random_orthonormal_frame(N, rng)
    assert math.isclose(C.n_area(X @ Q.T) ** 2, s2, rel_tol=1e-8)
    if n >= 2:
        Xd = X.copy()
        Xd[-1] = Xd[0] - 2 * Xd[min(1, n - 2)]
        assert C.n_area(Xd) < 1e-6


@settings(max_examples=40, deadline=None)
@given(SEEDS, st.integers(2, 6))
def test_eq27_28_lagrange_identity(seed, N):
    """(27)–(28): (X|X)(Y|Y) − (X|Y)² = Σ_{i<j}(XᵢYⱼ − XⱼYᵢ)²."""
    rng = np.random.default_rng(seed)
    X, Y = rng.normal(size=N), rng.normal(size=N)
    s2 = (X @ X) * (Y @ Y) - (X @ Y) ** 2
    assert math.isclose(s2, C.lagrange_sum(X, Y), rel_tol=1e-9)
    assert math.isclose(s2, C.n_area([X, Y]) ** 2, rel_tol=1e-8)
    # сума по всіх (i, j) — удвічі більша (підсумовування в (28) — по парах i < j)
    full = sum((X[i] * Y[j] - X[j] * Y[i]) ** 2 for i in range(N) for j in range(N))
    assert math.isclose(full, 2 * s2, rel_tol=1e-9)


@settings(max_examples=40, deadline=None)
@given(SEEDS, st.integers(1, 5), st.integers(0, 2))
def test_thm104_base_times_height(seed, n, extra):
    """Теорема 104: n-площа = (n−1)-площа основи × довжина висоти; залежні вектори — обидві
    частини нульові."""
    rng = np.random.default_rng(seed)
    X = rng.normal(size=(n, n + extra))
    base, h = C.base_and_height(X)
    assert math.isclose(C.n_area(X), base * h, rel_tol=1e-7)
    if n >= 2:
        X[-1] = 0.5 * X[0]
        base, h = C.base_and_height(X)
        assert C.n_area(X) < 1e-5 and base * h < 1e-5


@settings(max_examples=40, deadline=None)
@given(SEEDS, st.integers(1, 6))
def test_cor104_hadamard(seed, n):
    """Наслідок 1–2 (28₂): |Δ| ≤ ∏‖рядків‖; рівність ⇔ рядки попарно ортогональні;
    для комплексних — з |Xᵢⱼ|² (зауваження)."""
    rng = np.random.default_rng(seed)
    M = rng.normal(size=(n, n))
    assert abs(np.linalg.det(M)) <= C.hadamard_bound(M) * (1 + 1e-12)
    Q = C.random_orthonormal_frame(n, rng) * rng.uniform(0.5, 2, size=(n, 1))
    assert math.isclose(abs(np.linalg.det(Q)), C.hadamard_bound(Q), rel_tol=1e-9)
    if n >= 2:
        assert abs(np.linalg.det(M)) < C.hadamard_bound(M)  # загальне положення — строго
    Z = rng.normal(size=(n, n)) + 1j * rng.normal(size=(n, n))
    assert abs(np.linalg.det(Z)) <= C.hadamard_bound(Z) * (1 + 1e-12)


@settings(max_examples=30, deadline=None)
@given(SEEDS, st.integers(2, 5))
def test_thm105_projection_area(seed, N):
    """Теорема 105: (N−1)-площа проєкції паралелепіпеда з гіперплощини F на G = площа × cos θ."""
    rng = np.random.default_rng(seed)
    nF, nG = rng.normal(size=N), rng.normal(size=N)
    # базис F: ортогональне доповнення nF
    Q, _ = np.linalg.qr(np.column_stack([nF, rng.normal(size=(N, N - 1))]))
    basisF = Q[:, 1:].T
    X = rng.normal(size=(N - 1, N - 1)) @ basisF  # (N−1) векторів у F
    PX = C.project_onto_hyperplane(X, nG)
    assert math.isclose(
        C.n_area(PX), C.n_area(X) * C.projection_area_factor(nF, nG), rel_tol=1e-7, abs_tol=1e-10
    )


def test_thm105_parallel_and_perpendicular():
    """Крайні випадки: F ∥ G — площа зберігається (cos 0 = 1); F ⊥ G — проєкція вироджена (0)."""
    X = np.array([[1.0, 0, 0], [0, 2.0, 0]])  # у площині z = 0
    assert math.isclose(C.n_area(C.project_onto_hyperplane(X, [0, 0, 1])), 2.0)
    assert C.n_area(C.project_onto_hyperplane(X, [1, 0, 0])) < 1e-12


# ── Вправи й задачі ─────────────────────────────────────────────────────────────────────────


def test_problem1_hemisphere_polar():
    """Задача 1: ∫∫_{x²+y²≤1} √(1 − x² − y²) dx dy = 2π/3 (об'єм півкулі)."""
    v = C.integral_box(
        lambda m: math.sqrt(max(1 - m[0] ** 2, 0.0)) * m[0], [(0, 1), (0, 2 * math.pi)]
    )
    assert math.isclose(v, 2 * math.pi / 3, rel_tol=1e-8)


def test_problem2_ellipsoid_volume():
    """Задача 2: об'єм еліпсоїда x²/a² + y²/b² + z²/c² ≤ 1 — (4/3)πabc (наслідок 5)."""
    a, b, c = 1.0, 2.0, 0.5
    rng = np.random.default_rng(3)
    est = C.mc_measure(
        lambda p: (p[0] / a) ** 2 + (p[1] / b) ** 2 + (p[2] / c) ** 2 <= 1,
        [(-a, a), (-b, b), (-c, c)],
        60_000,
        rng,
    )
    assert abs(est - C.ellipsoid_volume(a, b, c)) < 0.05
    assert math.isclose(C.ellipsoid_volume(a, b, c), 4 / 3 * math.pi)


def test_problem3_ball_volume_peak():
    """Задача 3: ω_n максимальний при n = 5 і → 0; площа сфери n ω_n максимальна при n = 7."""
    vols = [C.ball_volume(n) for n in range(1, 30)]
    assert int(np.argmax(vols)) + 1 == 5
    areas = [C.sphere_area(n) for n in range(1, 30)]
    assert int(np.argmax(areas)) + 1 == 7
    assert C.ball_volume(30) < 1e-4
    # частка об'єму в оболонці 0.9 ≤ r ≤ 1 → 1 з ростом n
    assert 1 - 0.9**100 > 0.9999


def test_problem4_triangle_area_3d():
    """Задача 4: трикутник A(1, 0, 0), B(0, 2, 0), C(0, 0, 3): площа = 7/2; проєкції на
    координатні площини 1, 3/2, 3 — сума квадратів = (7/2)² (Лагранж)."""
    A, B, Cc = np.array([1.0, 0, 0]), np.array([0, 2.0, 0]), np.array([0, 0, 3.0])
    S = C.triangle_area(A, B, Cc)
    assert math.isclose(S, 3.5)
    projs = [C.triangle_area(*(np.delete(P, k) for P in (A, B, Cc))) for k in range(3)]
    assert np.allclose(sorted(projs), [1.0, 1.5, 3.0])
    assert math.isclose(sum(p * p for p in projs), S * S)


def test_exercise_hadamard_equality_orthogonal():
    """Вправа: матриця Адамара порядку 4 (±1, ортогональні рядки) — |det| = 4² = 16 досягає
    оцінки (28₂)."""
    H = np.array([[1, 1, 1, 1], [1, -1, 1, -1], [1, 1, -1, -1], [1, -1, -1, 1]], dtype=float)
    assert math.isclose(abs(np.linalg.det(H)), 16.0) and math.isclose(C.hadamard_bound(H), 16.0)


@pytest.mark.parametrize("n", [2, 3])
def test_exercise_jacobian_linear_is_constant(n):
    """Для лінійного ξ якобіан сталий і дорівнює Δ (доведення наслідку 5)."""
    rng = np.random.default_rng(n)
    M = rng.normal(size=(n, n))
    for _ in range(3):
        assert math.isclose(
            C.jac_det(lambda t: M @ t, rng.normal(size=n)), np.linalg.det(M), rel_tol=1e-5
        )


def test_exercise1_quadratic_form_gaussian():
    """Вправа: ∫∫ e^{−(x² + xy + y²)} dx dy = 2π/√3 (лінійна заміна, наслідок 5 / теорема 102)."""
    v = C.integral_box(
        lambda p: math.exp(-(p[0] ** 2 + p[0] * p[1] + p[1] ** 2)), [(-9, 9), (-9, 9)]
    )
    assert math.isclose(v, 2 * math.pi / math.sqrt(3), rel_tol=1e-7)


def test_exercise3_square_of_complex_number():
    """Вправа 3: ξ(z) = z² на крузі: det ξ' = 4|z|², ∫ν dx = 2π = ∫|det ξ'| dt ((23₂) з f = 1)."""

    def xi(t):
        return np.array([t[0] ** 2 - t[1] ** 2, 2 * t[0] * t[1]])

    rng = np.random.default_rng(0)
    for t in rng.uniform(-1, 1, size=(10, 2)):
        assert math.isclose(C.jac_det(xi, t), 4 * float(t @ t), rel_tol=1e-5)
        assert np.allclose(xi(-t), xi(t))  # другий прообраз
    rhs = C.integral_box(lambda m: 4 * m[0] ** 2 * m[0], [(0, 1), (0, 2 * math.pi)])
    assert math.isclose(rhs, 2 * math.pi, rel_tol=1e-9)


def test_hadamard_equality_needs_nonzero_vectors():
    """Рівність в (28₂) ⇔ ортогональність — лише для ненульових ребер: 0, (1,0,0), (1,1,0)."""
    X = np.array([[0.0, 0, 0], [1, 0, 0], [1, 1, 0]])
    assert C.n_area(X) == C.hadamard_bound(X) == 0.0
    assert X[1] @ X[2] != 0


def test_problem5_hyperbolic_region():
    """Задача 5: область xy ∈ [1, 2], y/x ∈ [1, 3] у першому квадранті має площу ½ ln 3."""

    def xi(t):
        return np.array([math.sqrt(t[0] / t[1]), math.sqrt(t[0] * t[1])])

    exact = 0.5 * math.log(3)
    assert math.isclose(C.jac_det(xi, [1.5, 2.0]), 1 / 4, rel_tol=1e-6)
    assert math.isclose(
        C.change_of_variables(lambda x: 1.0, xi, [(1, 2), (1, 3)]), exact, rel_tol=1e-6
    )

    # незалежно: інтеграл довжин вертикальних зрізів у самих координатах (x, y)
    xs = np.linspace(1 / math.sqrt(3), math.sqrt(2), 200_001)
    height = np.minimum(2 / xs, 3 * xs) - np.maximum(1 / xs, xs)
    assert math.isclose(np.trapezoid(np.clip(height, 0, None), xs), exact, rel_tol=1e-6)
