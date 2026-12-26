"""Вінберг, гл. 7 §6 (с. 323–337) як тести: афінні карти й однорідні координати (36)–(37),
задачі 1–2, теореми 1–2 про площини, лема 1 (PGL), формули (39)–(40), лема 2, задача 3,
теорема 3 (репери), двійне відношення (41)–(42), задачі 4–5; проєктивні квадрики (43)–(45),
приклад 1, таблиця 2, задача 6, нормальний вигляд (47), теореми 4–5, задачі 7–8;
контрприклади на умови."""

from __future__ import annotations

import itertools
import math

import numpy as np
import pytest
from hypothesis import assume, given, settings
from hypothesis import strategies as st

from mathkit.core import projective as P
from mathkit.core import quadrics as Qd

SEEDS = st.integers(0, 10_000)


# ── Карти й координати ──────────────────────────────────────────────────────────────────────


@settings(max_examples=30, deadline=None)
@given(SEEDS, st.integers(1, 4))
def test_homogeneous_coords_and_charts(seed, n):
    """Однорідні координати — з точністю до λ ≠ 0; неоднорідні на Sᵢ (37) — однозначні."""
    rng = np.random.default_rng(seed)
    x = rng.normal(size=n + 1)
    lam = rng.uniform(0.5, 3) * rng.choice([-1, 1])
    assert P.same_point(x, lam * x)
    for i in range(n + 1):
        y = P.to_chart(x, i)
        assert np.allclose(P.to_chart(lam * x, i), y)
        assert P.same_point(P.from_chart(y, i), x)
    z = x.copy()
    z[0] = 0.0
    assert P.to_chart(z, 0) is None  # нескінченно віддалена відносно S₀


@settings(max_examples=30, deadline=None)
@given(SEEDS, st.integers(1, 5))
def test_task1_atlas_needs_n_plus_1_charts(seed, n):
    """Задача 1: n карт {αₖ = 1} не покривають PⁿK — є точка, нескінченно віддалена від усіх;
    n + 1 стандартних карт S₀, …, Sₙ покривають."""
    rng = np.random.default_rng(seed)
    alphas = rng.normal(size=(n, n + 1))
    x = P.uncovered_point(alphas)
    assert x is not None and np.allclose(alphas @ x, 0, atol=1e-9)
    for _ in range(20):
        p = rng.normal(size=n + 1)
        assert P.covered_by_charts(p, range(n + 1))


@settings(max_examples=30, deadline=None)
@given(SEEDS, st.integers(1, 4))
def test_task2_chart_transition(seed, n):
    """Задача 2: з S₀ на S₁ — (1/y₁, y₂/y₁, …, yₙ/y₁)."""
    rng = np.random.default_rng(seed)
    y = rng.normal(size=n)
    z = P.chart_transition(y, 0, 1)
    assert np.allclose(z, np.concatenate([[1 / y[0]], y[1:] / y[0]]))
    y0 = y.copy()
    y0[0] = 0.0
    assert P.chart_transition(y0, 0, 1) is None


@settings(max_examples=30, deadline=None)
@given(SEEDS, st.integers(2, 5), st.integers(0, 3))
def test_thm1_points_span_plane(seed, n, k):
    """Теорема 1: k + 1 точок лежать у площині розмірності ≤ k; у загальному положенні — = k
    і єдиній: будь-яка (k + 1)-та точка цієї площини не збільшує розмірність."""
    k = min(k, n)
    rng = np.random.default_rng(seed)
    pts = rng.normal(size=(k + 1, n + 1))
    assert P.span_dim(pts) == k
    extra = rng.normal(size=k + 1) @ pts
    assert P.span_dim(np.vstack([pts, extra])) == k
    if k >= 1:
        dep = pts.copy()
        dep[-1] = dep[0] + dep[1] if k >= 2 else 2 * dep[0]
        assert P.span_dim(dep) < k


@settings(max_examples=40, deadline=None)
@given(SEEDS, st.integers(2, 6), st.integers(0, 6), st.integers(0, 6))
def test_thm2_intersection_dimension(seed, n, d1, d2):
    """Теорема 2 (38): dim Π₁ + dim Π₂ ≥ n ⇒ Π₁ ∩ Π₂ ≠ ∅, dim(Π₁∩Π₂) ≥ dim Π₁ + dim Π₂ − n."""
    d1, d2 = min(d1, n), min(d2, n)
    rng = np.random.default_rng(seed)
    U1 = rng.normal(size=(n + 1, d1 + 1))
    U2 = rng.normal(size=(n + 1, d2 + 1))
    dim = P.plane_intersection_dim(U1, U2)
    assert dim >= d1 + d2 - n
    if d1 + d2 >= n:
        assert dim >= 0
    else:
        assert dim == -1  # у загальному положенні — порожній перетин (умова теореми суттєва)


def test_thm2_two_lines_in_plane_meet():
    """Будь-які дві прямі проєктивної площини перетинаються — навіть «паралельні» на карті S₀."""
    l1 = np.array([[1, 0, 0], [0, 1, 1]]).T.astype(float)  # на S₀: пряма y = x
    l2 = np.array([[1, 0, 1], [0, 1, 1]]).T.astype(float)  # y = x + 1
    assert P.plane_intersection_dim(l1, l2) == 0
    # спільна точка — (0 : 1 : 1), нескінченно віддалена відносно S₀
    ns = Qd._null(np.hstack([l1, -l2]))
    pt = l1 @ ns[:2, 0]
    assert P.same_point(pt, [0, 1, 1]) and P.to_chart(pt, 0) is None


# ── Проєктивні перетворення ────────────────────────────────────────────────────────────────


@settings(max_examples=30, deadline=None)
@given(SEEDS, st.integers(1, 4))
def test_lemma1_kernel_is_scalars(seed, n):
    """Лема 1: 𝒜̂ = id ⇔ 𝒜 = λℰ. Контрприклад «майже»: diag(1, 2, …) фіксує базисні точки,
    але не e₀ + e₁."""
    rng = np.random.default_rng(seed)
    lam = rng.uniform(0.5, 3)
    assert P.fixes_every_point(lam * np.eye(n + 1)) and P.is_scalar(lam * np.eye(n + 1))
    D = np.diag(np.arange(1, n + 2, dtype=float))
    assert all(P.same_point(D @ e, e) for e in np.eye(n + 1))
    assert not P.fixes_every_point(D) and not P.is_scalar(D)


@settings(max_examples=30, deadline=None)
@given(SEEDS, st.integers(1, 4))
def test_eq39_chart_formula(seed, n):
    """(39): неоднорідні координати образу = дробово-лінійна функція з тими самими знаменниками."""
    rng = np.random.default_rng(seed)
    A = rng.normal(size=(n + 1, n + 1))
    x = rng.normal(size=n)
    y = P.chart_formula(A, x)
    assert np.allclose(y, P.to_chart(P.apply(A, P.from_chart(x)), 0))


@settings(max_examples=40, deadline=None)
@given(SEEDS)
def test_eq40_mobius_with_infinity(seed):
    """(40): y = (ax + b)/(cx + d) — дія [[a, b], [c, d]] на P¹ у карті u = (x, 1);
    −d/c ↦ ∞, ∞ ↦ a/c."""
    rng = np.random.default_rng(seed)
    a, b, c, d = rng.normal(size=4)
    M = np.array([[a, b], [c, d]])
    x = float(rng.normal())
    v = M @ np.array([x, 1.0])
    assert math.isclose(P.mobius(a, b, c, d, x), v[0] / v[1], rel_tol=1e-9, abs_tol=1e-9)
    assert P.mobius(a, b, c, d, -d / c) == math.inf
    assert math.isclose(P.mobius(a, b, c, d, math.inf), a / c)
    assert P.mobius(a, b, 0.0, d, math.inf) == math.inf  # афінне: ∞ ↦ ∞


@settings(max_examples=30, deadline=None)
@given(SEEDS, st.integers(1, 4))
def test_lemma2_affine_extends_uniquely(seed, n):
    """Лема 2: афінне перетворення карти S₀ продовжується до лінійного, і єдиним чином: лінійне
    відображення визначене образами базису {e₀, …, eₙ}, а вони задані f."""
    rng = np.random.default_rng(seed)
    M = rng.normal(size=(n, n)) + 2 * np.eye(n)
    t = rng.normal(size=n)
    A = P.extend_affine(M, t)
    for _ in range(5):
        y = rng.normal(size=n)
        img = A @ P.from_chart(y)
        assert math.isclose(img[0], 1.0) and np.allclose(img[1:], M @ y + t)
    # єдиність: розв'язуємо A·[e₀, e₀+e₁, …] = образи — матриця визначена однозначно
    pts = np.array([P.from_chart(y) for y in [np.zeros(n), *np.eye(n)]]).T
    imgs = np.array([P.from_chart(M @ y + t) for y in [np.zeros(n), *np.eye(n)]]).T
    assert np.allclose(imgs @ np.linalg.inv(pts), A)


@settings(max_examples=20, deadline=None)
@given(SEEDS, st.integers(1, 3))
def test_task3_complex_has_affine_chart(seed, n):
    """Задача 3: над ℂ у 𝒜ᵀ є власний вектор α (α𝒜 = λα) — гіперплощина α = 0 інваріантна, і
    на карті S = {α = 1} 𝒜̂ афінне: x ↦ 𝒜x/λ лишається в S і зберігає середини відрізків."""
    rng = np.random.default_rng(seed)
    A = rng.normal(size=(n + 1, n + 1)) + 1j * rng.normal(size=(n + 1, n + 1))
    lams, vecs = np.linalg.eig(A.T)
    alpha, lam = vecs[:, 0], lams[0]
    assert np.allclose(alpha @ A, lam * alpha)

    def img(x):
        return A @ x / lam

    e0 = np.conj(alpha) / np.vdot(alpha, alpha).conjugate()
    e0 = e0 / (alpha @ e0)
    pts = [e0 + v - (alpha @ v) * e0 for v in rng.normal(size=(3, n + 1))]
    for x in pts:
        assert abs(alpha @ x - 1) < 1e-9 and abs(alpha @ img(x) - 1) < 1e-9
    mid = (pts[0] + pts[1]) / 2
    assert np.allclose(img(mid), (img(pts[0]) + img(pts[1])) / 2)


def test_task3_fails_over_reals():
    """Над ℝ задача 3 хибна: поворот на 90° прямої ℝP¹ (матриця [[0, −1], [1, 0]]) не має
    інваріантних точок, тож жодна карта (= доповнення точки) не інваріантна."""
    R = np.array([[0.0, -1.0], [1.0, 0.0]])
    assert np.all(np.abs(np.linalg.eigvals(R.T).imag) > 0.5)
    for th in np.linspace(0, np.pi, 50):
        p = np.array([math.cos(th), math.sin(th)])
        assert not P.same_point(R @ p, p)


@settings(max_examples=30, deadline=None)
@given(SEEDS, st.integers(1, 4))
def test_thm3_frames(seed, n):
    """Теорема 3: дві системи n + 2 точок загального положення — ∃! 𝒜̂ з 𝒜̂pᵢ = qᵢ.
    Єдиність: 𝒜 визначена з точністю до множника (перенормування представників нічого не змінює)."""
    rng = np.random.default_rng(seed)
    ps = rng.normal(size=(n + 2, n + 1))
    qs = rng.normal(size=(n + 2, n + 1))
    assert P.general_position(ps) and P.general_position(qs)
    A = P.frame_map(ps, qs)
    for p, q in zip(ps, qs, strict=True):
        assert P.same_point(A @ p, q)
    scales = rng.uniform(0.5, 2, size=(2, n + 2)) * rng.choice([-1, 1], size=(2, n + 2))
    A2 = P.frame_map(ps * scales[0][:, None], qs * scales[1][:, None])
    assert P.is_scalar(np.linalg.solve(A, A2))


def test_thm3_needs_general_position():
    """Контрприклад: у P² три точки на одній прямій — 4 точки не загального положення;
    перетворення, що фіксують їх, утворюють більше ніж скаляри: diag(1, 1, 2) фіксує
    (1:0:0), (0:1:0), (1:1:0) і (0:0:1)."""
    pts = np.array([[1, 0, 0], [0, 1, 0], [1, 1, 0], [0, 0, 1]], dtype=float)
    assert not P.general_position(pts)
    D = np.diag([1.0, 1.0, 2.0])
    assert all(P.same_point(D @ p, p) for p in pts) and not P.is_scalar(D)


def test_thm3_three_points_on_line():
    """Наслідок: 3 різні точки прямої переводяться в будь-які 3 — відстані й відношення трійки
    не інваріантні. Відношення (x₃ − x₁)/(x₂ − x₁): для 0, 1, 2 — 2, для образів 0, 1, 5 — 5."""
    ps = np.array([[0, 1], [1, 1], [2, 1]], dtype=float)
    qs = np.array([[0, 1], [1, 1], [5, 1]], dtype=float)
    A = P.frame_map(ps, qs)
    for p, q in zip(ps, qs, strict=True):
        assert P.same_point(A @ p, q)


# ── Двійне відношення ──────────────────────────────────────────────────────────────────────


@settings(max_examples=40, deadline=None)
@given(SEEDS)
def test_eq41_cross_ratio_invariance(seed):
    """(41) не залежить від нормування uᵢ і базису; дорівнює (42); зберігається 𝒜 ∈ GL₂."""
    rng = np.random.default_rng(seed)
    xs = rng.normal(size=4) * 3
    us = [np.array([x, 1.0]) for x in xs]
    d = P.cross_ratio(*us)
    assert math.isclose(d, P.cross_ratio_affine(*xs), rel_tol=1e-9)
    lam = rng.uniform(0.5, 2, size=4) * rng.choice([-1, 1], size=4)
    assert math.isclose(
        P.cross_ratio(*(lm * u for lm, u in zip(lam, us, strict=True))), d, rel_tol=1e-9
    )
    G = rng.normal(size=(2, 2)) + 2 * np.eye(2)
    assert math.isclose(P.cross_ratio(*(G @ u for u in us)), d, rel_tol=1e-7)


def test_remark3_cross_ratio_infinity_and_points_at_infinity():
    """Зауваження 3: p₂ = p₃ або p₁ = p₄ — значення ∞; нескінченно віддалена точка — через (41)."""
    assert P.cross_ratio_affine(0, 1, 1, 3) == math.inf
    assert P.cross_ratio_affine(2, 1, 0, 2) == math.inf
    assert math.isclose(P.cross_ratio_affine(0, 1, 2, math.inf), 2.0)


@settings(max_examples=40, deadline=None)
@given(SEEDS)
def test_task4_permutations_and_j_invariant(seed):
    """Задача 4: 24 перестановки дають ≤ 6 значень {δ, 1/δ, 1 − δ, 1/(1 − δ), δ/(δ − 1),
    (δ − 1)/δ}, і (δ² − δ + 1)³/(δ²(δ − 1)²) — інваріант."""
    rng = np.random.default_rng(seed)
    xs = list(rng.normal(size=4) * 3)
    d = P.cross_ratio_affine(*xs)
    expected = {d, 1 / d, 1 - d, 1 / (1 - d), d / (d - 1), (d - 1) / d}
    vals = {
        P.cross_ratio_affine(*(xs[i] for i in perm)) for perm in itertools.permutations(range(4))
    }
    for v in vals:
        assert any(math.isclose(v, e, rel_tol=1e-7) for e in expected)
        assert math.isclose(P.j_invariant(v), P.j_invariant(d), rel_tol=1e-6)


def test_problem1_vanishing_point():
    """Задача 1 (наша версія задачі 5 Вінберга): три рівновіддалені точки алеї 0, 1, 2 і її нескінченно віддалена
    точка мають (0, 1; 2, ∞) = 2. Якщо на малюнку образи — 0, 1, 1.8, то точка сходження v
    визначається з (0, 1; 1.8, v) = 2: v = 9. Якщо художник поставив її в 5 — перспектива
    спотворена: (0, 1; 1.8, 5) ≠ 2."""
    assert math.isclose(P.cross_ratio_affine(0, 1, 2, math.inf), 2.0)
    assert math.isclose(P.cross_ratio_affine(0, 1, 1.8, 9.0), 2.0)
    assert not math.isclose(P.cross_ratio_affine(0, 1, 1.8, 5.0), 2.0)
    # перевірка через теорему 3: перспектива 0, 1, ∞ ↦ 0, 1, 9 переводить 2 у 1.8
    A = P.frame_map(
        np.array([[0, 1], [1, 1], [1, 0]], float), np.array([[0, 1], [1, 1], [9, 1]], float)
    )
    img = A @ np.array([2.0, 1.0])
    assert math.isclose(img[0] / img[1], 1.8)


# ── Проєктивні квадрики ────────────────────────────────────────────────────────────────────


@settings(max_examples=30, deadline=None)
@given(SEEDS, st.integers(1, 4))
def test_eq43_45_homogenize(seed, n):
    """(43)–(45): Q̄(1, x) = Q(x) (44); квадратична частина q — це Q̄(0, x) (45)."""
    rng = np.random.default_rng(seed)
    A = rng.normal(size=(n, n))
    Q = Qd.AffQuad.make(A + A.T, rng.normal(size=n), float(rng.normal()))
    G = P.homogenize(Q)
    for _ in range(5):
        x = rng.normal(size=n)
        X = P.from_chart(x)
        assert math.isclose(float(X @ G @ X), Q(x), rel_tol=1e-9, abs_tol=1e-9)
        Z = np.concatenate([[0.0], x])
        assert math.isclose(float(Z @ G @ Z), Q.q(x), rel_tol=1e-9, abs_tol=1e-9)
    Q2, e0, B = P.dehomogenize(G)
    for _ in range(5):
        y = rng.normal(size=n)
        assert math.isclose(
            Q2(y), float((e0 + B @ y) @ G @ (e0 + B @ y)), rel_tol=1e-9, abs_tol=1e-9
        )


def test_example1_conic_on_three_charts():
    """Приклад 1: x₀² − x₁² − x₂² = 0 — еліпс на S₀, парабола на карті x₀ − x₂ = 1, гіпербола на S₂;
    нескінченно віддалені частини — ∅, точка (1 : 0 : 1), дві точки (1 : ±1 : 0)."""
    G = np.diag([1.0, -1.0, -1.0])
    assert P.chart_type(G, [1, 0, 0]) == "ellipse" and P.infinity_part(G, [1, 0, 0]) == "empty"
    assert P.chart_type(G, [1, 0, -1]) == "parabola" and P.infinity_part(G, [1, 0, -1]) == "point"
    assert P.chart_type(G, [0, 0, 1]) == "hyperbola"
    assert P.infinity_part(G, [0, 0, 1]) == "pair of points"
    assert P.on_quadric(G, [1, 0, 1]) and P.on_quadric(G, [1, 1, 0]) and P.on_quadric(G, [1, -1, 0])


@pytest.mark.parametrize(
    ("diag", "alpha", "name", "inf"),
    [
        ([1, 1, 1, -1], [0, 0, 0, 1], "ellipsoid", "empty"),
        ([1, 1, 1, -1], [0, 0, 1, 1], "elliptic paraboloid", "point"),
        ([1, 1, 1, -1], [1, 0, 0, 0], "two-sheet hyperboloid", "conic"),
        ([1, 1, -1, -1], [1, 0, 0, 0], "one-sheet hyperboloid", "conic"),
        ([1, 1, -1, -1], [1, 0, 1, 0], "hyperbolic paraboloid", "pair of lines"),
    ],
)
def test_table2_surfaces_in_rp3(diag, alpha, name, inf):
    """Таблиця 2 для ℝP³: овальна квадрика (k = 2) — еліпсоїд, еліптичний параболоїд або
    двопорожнинний гіперболоїд; лінійчата (k = 1) — однопорожнинний гіперболоїд або
    гіперболічний параболоїд — залежно від карти; нескінченно віддалені частини — ∅, точка, коніка,
    пара прямих."""
    G = np.diag(np.asarray(diag, dtype=float))
    assert P.chart_type(G, alpha) == name and P.infinity_part(G, alpha) == inf


@settings(max_examples=20, deadline=None)
@given(SEEDS, st.integers(2, 4))
def test_task6_paraboloid_tangent_to_infinity(seed, n):
    """Задача 6: гомогенізований параболоїд u(x′) = xₙ дотикається гіперплощини x₀ = 0 у точці
    особливого напряму (0 : … : 0 : 1): дотична гіперплощина там — x₀ = 0."""
    rng = np.random.default_rng(seed)
    lams = rng.uniform(0.5, 2, size=n - 1) * rng.choice([-1, 1], size=n - 1)
    A = np.diag(np.concatenate([lams, [0.0]]))
    b = np.zeros(n)
    b[-1] = -1.0
    G = P.homogenize(Qd.AffQuad.make(A, b, 0.0))
    pt = np.zeros(n + 1)
    pt[-1] = 1.0
    assert P.on_quadric(G, pt)
    normal = G @ pt
    assert P.same_point(normal, np.eye(n + 1)[0])


def test_degenerate_cone_or_cylinder():
    """Вироджена Q з ядром ⟨x₀⟩: PX(Q) — конус з вершиною x̂₀; на карті, що містить x̂₀, — конус,
    на карті, де x̂₀ нескінченно віддалена, — циліндр (с. 335)."""
    G = np.diag([1.0, 1.0, -1.0, 0.0])  # ядро ⟨e₃⟩
    assert P.chart_type(G, [0, 0, 0, 1]) == "quadratic cone"  # e₃ на карті x₃ = 1
    assert P.chart_type(G, [0, 0, 1, 0]) == "ellipse cylinder"  # e₃ нескінченно віддалена


@settings(max_examples=30, deadline=None)
@given(SEEDS, st.integers(1, 5))
def test_eq47_normal_form_and_classes(seed, n):
    """(47): k — інваріант (закон інерції) при проєктивних замінах; класів [(n − 1)/2] + 1."""
    rng = np.random.default_rng(seed)
    k = int(rng.integers(math.ceil((n - 1) / 2), n))
    G = P.normal_form_matrix(n, k)
    S = rng.normal(size=(n + 1, n + 1)) + 3 * np.eye(n + 1)
    assert P.signature_k(S.T @ G @ S) == k
    assert P.signature_k(-(S.T @ G @ S)) == k
    assert P.n_projective_classes(n) == len([j for j in range(n) if 2 * j >= n - 1])


@pytest.mark.parametrize(("n", "k"), [(2, 1), (3, 1), (3, 2), (4, 2), (4, 3), (5, 2), (5, 3)])
def test_thm4_max_planes(n, k):
    """Теорема 4: (n − k − 1)-площина лежить на квадриці (47) (доведення через y-заміну);
    k-площина Π₀: x_{k+1} = … = xₙ = 0 не перетинає квадрику, тож жодна площина розмірності n − k
    не лежить на ній (кожна перетинає Π₀ — теорема 2)."""
    G = P.normal_form_matrix(n, k)
    W = P.isotropic_plane(n, k)
    assert W.shape[1] - 1 == P.max_plane_dim(n, k)
    assert np.allclose(W.T @ G @ W, 0)
    assert np.all(np.linalg.eigvalsh(G[: k + 1, : k + 1]) > 0)  # Q > 0 на Π₀
    rng = np.random.default_rng(n * 10 + k)
    for _ in range(20):
        U = rng.normal(size=(n + 1, n - k + 1))  # площина розмірності n − k
        assert P.plane_intersection_dim(U, np.eye(n + 1)[:, : k + 1]) >= 0
        assert not np.allclose(U.T @ G @ U, 0)


def test_oval_has_no_lines():
    """Овальна квадрика (k = n − 1) не містить прямих: max_plane_dim = 0; лінійчата у ℝP³ — прямі."""
    assert P.max_plane_dim(3, 2) == 0 and P.max_plane_dim(3, 1) == 1
    assert P.max_plane_dim(2, 1) == 0


@settings(max_examples=20, deadline=None)
@given(SEEDS, st.integers(2, 4))
def test_thm5_transitivity(seed, n):
    """Теорема 5: G(PX) транзитивна на невиродженій квадриці PX."""
    rng = np.random.default_rng(seed)
    k = (n + 1) // 2 if (n + 1) // 2 < n else n - 1
    G = P.normal_form_matrix(n, k)

    def rand_point():
        # ізотропний вектор: (u, v) з |u| = |v| (u — додатна частина, v — від'ємна)
        u = rng.normal(size=k + 1)
        v = rng.normal(size=n - k)
        v = v / np.linalg.norm(v) * np.linalg.norm(u)
        return np.concatenate([u, v])

    x, xp = rand_point(), rand_point()
    assert P.on_quadric(G, x) and P.on_quadric(G, xp)
    A = P.transitive_map(G, x, xp)
    assert P.preserves_quadric(A, G) and P.same_point(A @ x, xp)


@settings(max_examples=20, deadline=None)
@given(SEEDS)
def test_task7_oval_conic_triply_transitive(seed):
    """Задача 7 для коніки x₀² = x₁² + x₂²: G(PX) переводить будь-яку впорядковану трійку різних
    точок у будь-яку іншу (параметризація коніки прямою ℝP¹ і теорема 3)."""
    rng = np.random.default_rng(seed)
    G = np.diag([1.0, -1.0, -1.0])
    ps = [P.conic_param(*rng.normal(size=2)) for _ in range(3)]
    qs = [P.conic_param(*rng.normal(size=2)) for _ in range(3)]
    # точки мають бути різними не лише формально: майже збіжні роблять задачу погано обумовленою
    for tr in (ps, qs):
        us = [p / np.linalg.norm(p) for p in tr]
        assume(min(np.linalg.norm(us[i] - us[j]) for i, j in ((0, 1), (0, 2), (1, 2))) > 0.02)
    for p in ps + qs:
        assert P.on_quadric(G, p)
    A = P.conic_triple_map(ps, qs)
    assert math.isclose(abs(np.linalg.det(A)), 1.0, rel_tol=1e-6)  # масштаб нормовано
    assert P.preserves_quadric(A, G)
    for p, q in zip(ps, qs, strict=True):
        assert P.same_point(A @ p, q, tol=1e-6)


@settings(max_examples=20, deadline=None)
@given(SEEDS, st.integers(2, 4))
def test_task8_interior_transitive(seed, n):
    """Задача 8: G(PX) транзитивна на внутрішності овальної квадрики x₀² > x₁² + … + xₙ²
    (модель Клейна простору Лобачевського)."""
    rng = np.random.default_rng(seed)
    G = np.diag([1.0] + [-1.0] * n)

    def inside():
        y = rng.normal(size=n)
        y = y / np.linalg.norm(y) * rng.uniform(0, 0.95)
        return P.from_chart(y)

    x, xp = inside(), inside()
    A = P.interior_map(G, x, xp)
    assert P.preserves_quadric(A, G) and P.same_point(A @ x, xp)
    with pytest.raises(ValueError):
        P.interior_map(G, x, np.concatenate([[0.5], np.eye(n)[0]]))


# ── Вправи й задачі ─────────────────────────────────────────────────────────────────────────


def test_exercise1_two_lines_meet_in_one_point():
    """Вправа 1: дві різні прямі P² перетинаються рівно в одній точці; дві різні точки —
    на одній прямій (теореми 1–2 при n = 2)."""
    rng = np.random.default_rng(1)
    for _ in range(20):
        l1, l2 = rng.normal(size=(3, 2)), rng.normal(size=(3, 2))
        assert P.plane_intersection_dim(l1, l2) == 0
        assert P.span_dim(rng.normal(size=(2, 3))) == 1


def test_exercise2_harmonic_conjugate_of_midpoint():
    """Вправа 2: (0, 2; 1, x) = −1 ⇔ x = ∞ — гармонічно спряжена до середини — нескінченно віддалена."""
    assert math.isclose(P.cross_ratio_affine(0, 2, 1, math.inf), -1.0)
    for x in (-5.0, 3.0, 10.0, 1e6):
        assert not math.isclose(P.cross_ratio_affine(0, 2, 1, x), -1.0)


def test_exercise3_fano_plane():
    """Вправа 3: |PⁿF_q| = (q^{n+1} − 1)/(q − 1); площина Фано P²F₂ — 7 точок, 7 прямих,
    по 3 точки на прямій і 3 прямі через точку."""
    pts = [v for v in itertools.product(range(2), repeat=3) if any(v)]
    assert len(pts) == (2**3 - 1) // (2 - 1) == 7
    # пряма ↔ ненульовий функціонал a: {x : a·x = 0 mod 2}
    incid = {
        a: [p for p in pts if sum(x * y for x, y in zip(a, p, strict=True)) % 2 == 0] for a in pts
    }
    assert len(incid) == 7 and all(len(v) == 3 for v in incid.values())
    for p in pts:
        assert sum(p in v for v in incid.values()) == 3
    for p, q in itertools.combinations(pts, 2):
        assert sum(p in v and q in v for v in incid.values()) == 1


def test_problem2_cyclic_mobius():
    """Задача 2: проєктивне перетворення прямої 0 ↦ 1, 1 ↦ ∞, ∞ ↦ 0 — y = 1/(1 − x); третя
    степінь — тотожність."""
    A = P.frame_map(
        np.array([[0, 1], [1, 1], [1, 0]], float), np.array([[1, 1], [1, 0], [0, 1]], float)
    )
    for x in (0.3, 2.0, -1.5):
        y = P.mobius(*A.ravel(), x)
        assert math.isclose(y, 1 / (1 - x), rel_tol=1e-9)
    assert P.is_scalar(np.linalg.matrix_power(A, 3))


def test_problem3_hyperbola_is_circle_on_another_chart():
    """Задача 3: гіпербола x₁² − x₂² = 1 на S₀ (x₁² − x₂² − x₀² = 0) на карті S₁ — коло
    x₀² + x₂² = 1; нескінченно віддалені точки (0 : 1 : ±1) — напрями асимптот."""
    G = np.diag([-1.0, 1.0, -1.0])
    assert P.chart_type(G, [1, 0, 0]) == "hyperbola"
    assert P.chart_type(G, [0, 1, 0]) == "ellipse"
    assert P.on_quadric(G, [0, 1, 1]) and P.on_quadric(G, [0, 1, -1])


def test_problem4_two_lines_through_point_of_ruled_quadric():
    """Задача 4: через p = (1 : 0 : 1 : 0) на x₀² + x₁² − x₂² − x₃² = 0 проходять рівно дві
    прямі квадрики: ⟨p, (0, 1, 0, 1)⟩ і ⟨p, (0, 1, 0, −1)⟩."""
    G = np.diag([1.0, 1.0, -1.0, -1.0])
    p = np.array([1.0, 0.0, 1.0, 0.0])
    for v in (np.array([0.0, 1.0, 0.0, 1.0]), np.array([0.0, 1.0, 0.0, -1.0])):
        W = np.column_stack([p, v])
        assert np.allclose(W.T @ G @ W, 0)
    # інших немає: v ⊥ p і q(v) = 0 ⇒ v₀ = v₂, v₁² = v₃²
    rng = np.random.default_rng(0)
    for _ in range(50):
        v = rng.normal(size=4)
        v[2] = v[0]
        if abs(abs(v[1]) - abs(v[3])) > 1e-3:
            assert not np.allclose(np.column_stack([p, v]).T @ G @ np.column_stack([p, v]), 0)
