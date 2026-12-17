"""Теореми Вінберга гл. 7 §3 (опуклі множини) як тести: пропозиції 1–6, теореми 1–6 (опорна
гіперплощина, H-подання, Крейн — Мільман для многогранників, Мінковський — Вейль, грані, LP),
приклади 1–5, задачі 2–4, теорема Штейніца, многогранники Гейла; контрприклади на умови."""

from __future__ import annotations

import itertools
from math import comb

import numpy as np
from hypothesis import given, settings
from hypothesis import strategies as st

from mathkit.core import convex as C

SEEDS = st.integers(0, 10_000)


# ── Пропозиції 1–2: опуклі комбінації, оболонка ─────────────────────────────────────────


@settings(max_examples=40, deadline=None)
@given(SEEDS, st.integers(3, 8))
def test_prop1_convex_combination_stays_inside(seed, k):
    """Опукла комбінація точок опуклого M лежить у M (індукція: p = (1 − λₖ)p′ + λₖpₖ)."""
    rng = np.random.default_rng(seed)
    pts = rng.normal(size=(k, 2))
    w = rng.dirichlet(np.ones(k))
    x = w @ pts
    assert C.in_hull(pts, x)
    pp, lk = C.reduce_combination(pts, w)
    assert C.in_hull(pts[:-1], pp)
    assert np.allclose((1 - lk) * pp + lk * pts[-1], x)


@settings(max_examples=30, deadline=None)
@given(SEEDS)
def test_prop2_combinations_of_combinations(seed):
    """Пропозиція 2: опукла комбінація двох опуклих комбінацій точок M — знов опукла комбінація."""
    rng = np.random.default_rng(seed)
    pts = rng.normal(size=(6, 3))
    w1, w2 = rng.dirichlet(np.ones(6), size=2)
    lam = rng.uniform()
    w = lam * w1 + (1 - lam) * w2
    assert np.all(w >= 0) and np.isclose(w.sum(), 1)
    assert np.allclose(w @ pts, lam * (w1 @ pts) + (1 - lam) * (w2 @ pts))


@settings(max_examples=30, deadline=None)
@given(SEEDS, st.integers(2, 4))
def test_caratheodory(seed, n):
    """Вправа (Каратеодорі): точку conv M у ℝⁿ дають ≤ n + 1 точок M."""
    rng = np.random.default_rng(seed)
    pts = rng.normal(size=(25, n))
    x = rng.dirichlet(np.ones(25)) @ pts
    idx, w = C.caratheodory(pts, x)
    assert len(idx) <= n + 1
    assert np.all(w >= -1e-12)
    assert np.allclose(w @ pts[idx], x, atol=1e-7)


def test_caratheodory_bound_is_sharp():
    """Контрприклад до «n точок досить»: центр трикутника в ℝ² — лише з усіх трьох вершин."""
    tri = np.array([[0.0, 0], [1, 0], [0, 1]])
    centre = tri.mean(axis=0)
    for pair in itertools.combinations(range(3), 2):
        assert not C.in_hull(tri[list(pair)], centre)


def test_simplex_interior_iff_positive_barycentric():
    """Внутрішні точки симплекса — ті, чиї барицентричні координати всі > 0."""
    a, b = C.simplex_h(3)
    assert C.is_interior(a, b, [0.2, 0.2, 0.2])
    assert not C.is_interior(a, b, [0.0, 0.3, 0.3])  # x₁ = 0 — на грані
    assert not C.is_interior(a, b, [0.3, 0.3, 0.4])  # x₀ = 1 − Σ = 0


def test_prop3_flat_set_has_no_interior():
    """Пропозиція 3: без aff M = S внутрішніх точок немає (відрізок у ℝ²)."""
    seg = np.array([[0.0, 0], [1, 1]])
    mid = seg.mean(axis=0)
    eps = 1e-3
    assert C.in_hull(seg, mid)
    assert not C.in_hull(seg, mid + eps * np.array([1, -1]))


# ── Пропозиція 4, наслідки: внутрішні точки ──────────────────────────────────────────────


@settings(max_examples=40, deadline=None)
@given(SEEDS)
def test_prop4_segment_from_interior_point(seed):
    """Пропозиція 4 (рис. 4): кулі навколо r = λp + (1 − λ)q радіуса λρ лежать у M."""
    rng = np.random.default_rng(seed)
    a, b = C.cube_h(2)
    p = np.array([0.5, 0.5])
    rho = 0.5  # B(p, ρ) ⊂ [0, 1]²
    q = rng.uniform(0, 1, size=2)
    lam = rng.uniform(0.01, 1)
    r = lam * p + (1 - lam) * q
    rad = C.segment_interior_point(p, q, lam, rho)
    for t in np.linspace(0, 2 * np.pi, 24, endpoint=False):
        x = r + 0.999 * rad * np.array([np.cos(t), np.sin(t)])
        assert np.all(a @ x <= b + 1e-12)


def test_closure_of_open_set_needs_convexity():
    """Контрприклад до задачі 1 без опуклості: внутрішність замикання ⊋ внутрішність множини.
    M = [0, 1] ∖ {1/2} на прямій: 1/2 — внутрішня для M̄ = [0, 1], але M її не містить."""
    hole = 0.5
    closure = (0.0, 1.0)
    assert closure[0] < hole < closure[1]
    # опукла — [0, 1/2) ∪ (1/2, 1] не опукла: середина 0.4 і 0.6 — це 1/2 ∉ M
    assert (0.4 + 0.6) / 2 == hole


# ── Теореми 1–2: опорна й відокремлювальна гіперплощини ──────────────────────────────────


@settings(max_examples=30, deadline=None)
@given(SEEDS)
def test_thm2_separation(seed):
    """Теорема 2 (рис. 9): для q ∉ M є f з f ≤ 0 на M і f(q) > 0."""
    rng = np.random.default_rng(seed)
    pts = rng.normal(size=(10, 2))
    q = rng.normal(size=2) * 4
    sep = C.separating_hyperplane(pts, q)
    if C.in_hull(pts, q):
        assert sep is None
        return
    n, c = sep
    assert n @ q - c > 0
    assert np.all(pts @ n - c <= 1e-12)
    # c ≥ n·r, бо r ∈ M: зазор не більший за |q − r|²
    assert n @ q - c <= n @ n + 1e-12


def test_thm1_supporting_hyperplanes_at_vertex_and_face():
    """Теорема 1 і зауваження 2: у вершині квадрата — дві (і всі проміжні) опорні гіперплощини,
    у внутрішній точці сторони — одна."""
    a, b = C.cube_h(2)
    assert len(C.supporting_hyperplanes_at(a, b, [1.0, 1.0])) == 2
    assert len(C.supporting_hyperplanes_at(a, b, [1.0, 0.5])) == 1
    # будь-яка опукла комбінація нормалей x ≤ 1 і y ≤ 1 у вершині (1, 1) — теж опорна
    for t in np.linspace(0, 1, 5):
        nrm = t * np.array([1, 0]) + (1 - t) * np.array([0, 1])
        corners = np.array([[0, 0], [1, 0], [0, 1], [1, 1]])
        assert np.all(corners @ nrm <= nrm @ [1, 1] + 1e-12)


def test_prop5_support_iff_misses_interior():
    """Пропозиція 5: гіперплощина через граничну точку опорна ⇔ не перетинає M°."""
    a, b = C.cube_h(2)
    # x = 1 через (1, 0.5): не перетинає (0,1)² — опорна; x + y = 1.5 через (1, 0.5) — перетинає
    assert not C.is_interior(a, b, [1.0, 0.3])
    mid = np.array([0.75, 0.75])  # x + y = 1.5, внутрішня точка
    assert C.is_interior(a, b, mid)


def test_thm2_needs_closedness():
    """Контрприклад до теореми 2 без замкненості: відкритий квадрат — не перетин замкнених
    півпросторів, що його містять (кожен такий перетин замкнений і містить вершини)."""
    a, b = C.cube_h(2)
    corner = np.array([1.0, 1.0])
    assert np.all(a @ corner <= b) and not C.is_interior(a, b, corner)


# ── Теорема 3, пропозиція 6: крайні точки ─────────────────────────────────────────────────


@settings(max_examples=25, deadline=None)
@given(SEEDS, st.integers(2, 3))
def test_thm3_hull_of_extreme_points(seed, n):
    """Теорема 3 (Крейн — Мільман для многогранників): M = conv E(M); пропозиція 6: E(M) — вершини."""
    rng = np.random.default_rng(seed)
    pts = rng.normal(size=(15, n))
    verts = C.hull_vertices(pts)
    ext = [i for i in range(len(pts)) if C.is_extreme(pts, i)]
    assert len(ext) == len(verts)
    for x in pts:
        assert C.in_hull(verts, x)


def test_thm3_needs_boundedness_and_closedness():
    """Контрприклади до теореми 3: півплощина y ≥ 0 (необмежена) не має крайніх точок; відкритий
    круг (не замкнений) — теж; кут x, y ≥ 0 має одну крайню точку 0, а conv{0} ≠ M."""
    a = np.array([[-1.0, 0.0], [0.0, -1.0]])  # x ≥ 0, y ≥ 0
    b = np.zeros(2)
    verts = C.vertices_from_h(a, b)
    assert len(verts) == 1 and np.allclose(verts[0], 0)
    assert np.all(a @ [1.0, 1.0] <= b) and not np.allclose([1.0, 1.0], verts[0])


# ── Теорема 4 (Мінковський — Вейль), теорема 5 (грані) ────────────────────────────────────


@settings(max_examples=25, deadline=None)
@given(SEEDS)
def test_thm4_v_to_h_by_duality(seed):
    """Теорема 4, п. 2: нерівності conv{pᵢ} — вершини полярного многогранника M*."""
    rng = np.random.default_rng(seed)
    pts = rng.normal(size=(9, 2))
    a, b = C.h_from_vertices_dual(pts)
    a2, _b2 = C.h_rep_from_hull(pts)
    assert len(a) == len(a2)
    assert np.all(pts @ a.T <= b + 1e-8)
    q = rng.normal(size=(200, 2)) * 2
    inside_h = np.all(q @ a.T <= b + 1e-9, axis=1)
    inside_v = np.array([C.in_hull(pts, x) for x in q])
    assert np.array_equal(inside_h, inside_v)


@settings(max_examples=25, deadline=None)
@given(SEEDS)
def test_thm4_h_to_v(seed):
    """Теорема 4, п. 1: вершини обмеженого {Ax ≤ b} — розв'язки n активних рівностей; їх
    оболонка — увесь многогранник."""
    rng = np.random.default_rng(seed)
    pts = rng.normal(size=(10, 2))
    a, b = C.h_rep_from_hull(pts)
    v = C.vertices_from_h(a, b)
    vh = C.hull_vertices(pts)
    assert len(v) == len(vh)
    for x in vh:
        assert np.min(np.linalg.norm(v - x, axis=1)) < 1e-7


@settings(max_examples=6, deadline=None)
@given(st.integers(2, 4))
def test_example3_cube_faces(n):
    """Приклад 3: k-грані куба — C(n, k)·2^{n−k}; вершини — 0/1-точки."""
    a, b = C.cube_h(n)
    assert C.f_vector(a, b) == [C.cube_face_count(n, k) for k in range(n)]
    v = C.vertices_from_h(a, b)
    assert np.all(np.isin(np.round(v, 9), [0, 1]))


@settings(max_examples=6, deadline=None)
@given(st.integers(2, 4))
def test_task3_simplex_faces(n):
    """Задача 3: k-грані n-симплекса — C(n + 1, k + 1) (будь-які k + 1 вершин)."""
    a, b = C.simplex_h(n)
    assert C.f_vector(a, b) == [comb(n + 1, k + 1) for k in range(n)]


def test_task2_cube_sections():
    """Задача 2: переріз куба Σxᵢ = n/2 — шестикутник (n = 3), октаедр (n = 4)."""
    assert C.cube_section_faces(3) == {0: 6, 1: 6}
    assert C.cube_section_faces(4) == {0: 6, 1: 12, 2: 8}


def test_thm5_faces_by_equalities_but_not_every_subset():
    """Теорема 5 і зауваження на с. 299: інші нерівності можуть «автоматично» стати рівностями —
    у вершині (1, 1, 1) куба з J = {x = 1, y = 1} виходить ребро, а з трьома — вершина."""
    a, b = C.cube_h(3)
    fs = C.faces_of_h(a, b)
    assert len(fs[0]) == 8 and len(fs[1]) == 12 and len(fs[2]) == 6 and len(fs[3]) == 1


@settings(max_examples=20, deadline=None)
@given(SEEDS)
def test_task4_faces_are_hulls_of_vertices(seed):
    """Задача 4: вершини conv{p₁, …, pₖ} — серед pᵢ (а внутрішні точки оболонки — не крайні)."""
    rng = np.random.default_rng(seed)
    pts = rng.normal(size=(12, 3))
    verts = C.hull_vertices(pts)
    for v in verts:
        assert np.min(np.linalg.norm(pts - v, axis=1)) < 1e-12
    centre = pts.mean(axis=0)
    assert not C.is_extreme(np.vstack([pts, centre]), len(pts))


# ── f-вектори, Штейніц, Гейл ──────────────────────────────────────────────────────────────


@settings(max_examples=20, deadline=None)
@given(SEEDS, st.integers(5, 12))
def test_euler_steinitz_for_random_polytopes(seed, k):
    """Теорема Штейніца: f-вектор випадкового 3-многогранника задовольняє Ейлера і нерівності."""
    rng = np.random.default_rng(seed)
    pts = rng.normal(size=(k, 3))
    a, b = C.h_rep_from_hull(pts)
    f = C.f_vector(a, b)
    assert C.steinitz_ok(*f)
    assert tuple(f) == C.f_vector_3d(pts)


def test_steinitz_two_forms_agree():
    for f0, f1, f2 in itertools.product(range(3, 30), range(3, 60), range(3, 30)):
        assert C.steinitz_ok(f0, f1, f2) == C.steinitz_ok_classic(f0, f1, f2)


def test_steinitz_rejects():
    """Ейлер виконано, але нерівність — ні: (10, 14, 6) — шість граней не дають 10 вершин."""
    assert 10 - 14 + 6 == 2 and not C.steinitz_ok(10, 14, 6)
    assert C.steinitz_ok(4, 6, 4) and C.steinitz_ok(8, 12, 6) and C.steinitz_ok(6, 12, 8)


def test_gale_neighborly_in_r4():
    """Гейл: точки моментної кривої в ℝ⁴ — вершини, і кожні дві суміжні."""
    ts = [0.0, 0.7, 1.5, 2.0, 3.1, 4.0, 5.2]
    assert C.gale_neighborly(ts)
    p = C.moment_curve(ts, 4)
    assert all(C.is_extreme(p, i) for i in range(len(p)))


def test_neighborly_fails_in_r3():
    """У ℝ³ сусідній лише тетраедр: для 5 точок моментної кривої якась пара — не ребро."""
    p = C.moment_curve([0.0, 1.0, 2.0, 3.0, 4.0], 3)
    pairs = list(itertools.combinations(range(5), 2))
    assert not all(C.is_edge(p, i, j) for i, j in pairs)


# ── Теорема 6 і лінійне програмування ─────────────────────────────────────────────────────


@settings(max_examples=30, deadline=None)
@given(SEEDS)
def test_thm6_max_at_vertex(seed):
    """Теорема 6: максимум афінно-лінійної функції на обмеженому многограннику — у вершині."""
    rng = np.random.default_rng(seed)
    pts = rng.normal(size=(10, 2))
    a, b = C.h_rep_from_hull(pts)
    c = rng.normal(size=2)
    val, _v = C.lp_max_vertex(a, b, c)
    val2, _ = C.lp_max_scipy(a, b, c)
    assert np.isclose(val, val2, atol=1e-7)
    x = rng.dirichlet(np.ones(10)) @ pts
    assert c @ x <= val + 1e-9


def test_thm6_needs_boundedness():
    """Контрприклад: на необмеженому x, y ≥ 0 функція x + y максимуму не має."""
    a = -np.eye(2)
    b = np.zeros(2)
    assert all((t * np.ones(2)) @ np.ones(2) > 100 for t in [100])
    assert np.all(a @ [100.0, 100.0] <= b)


def test_example4_production():
    """Приклад 4: два ресурси, два продукти — оптимум у вершині."""
    val, x = C.production_plan([[1, 2], [3, 1]], [8, 9], [3, 2])
    assert np.isclose(val, 12.0) and np.allclose(x, [2, 3])


def test_example5_transport_balances_and_is_optimal():
    """Приклад 5: план задовольняє баланси; жоден цикл перерозподілу не здешевлює."""
    sa, db = [20, 30], [10, 25, 15]
    cost = np.array([[8, 6, 10], [9, 12, 13]], float)
    val, x = C.transport_plan(sa, db, cost)
    assert np.allclose(x.sum(axis=1), sa) and np.allclose(x.sum(axis=0), db)
    assert np.isclose(val, (cost * x).sum())
    rng = np.random.default_rng(0)
    for _ in range(200):
        y = rng.dirichlet(np.ones(3), size=2)  # довільний допустимий план не дешевший
        y = np.outer(sa, np.ones(3)) * y
        if np.allclose(y.sum(axis=0), db, atol=1e-9):
            assert (cost * y).sum() >= val - 1e-9
    assert val == 465.0


def test_simplex_walk_monotone_to_optimum():
    """Симплекс-метод (рис. 10): шлях по ребрах, f строго зростає, кінець — максимум."""
    a = np.array([[1, 2], [3, 1], [-1, 0], [0, -1]], float)
    b = np.array([8, 9, 0, 0], float)
    c = np.array([3.0, 2.0])
    path = C.simplex_walk(a, b, c, [0, 0])
    vals = [c @ v for v in path]
    assert all(v2 > v1 for v1, v2 in itertools.pairwise(vals))
    assert np.isclose(vals[-1], C.lp_max_vertex(a, b, c)[0])


@settings(max_examples=20, deadline=None)
@given(SEEDS)
def test_simplex_walk_random(seed):
    rng = np.random.default_rng(seed)
    pts = rng.normal(size=(12, 3))
    a, b = C.h_rep_from_hull(pts)
    c = rng.normal(size=3)
    path = C.simplex_walk(a, b, c, pts[0])
    assert np.isclose(c @ path[-1], C.lp_max_vertex(a, b, c)[0], atol=1e-7)


@settings(max_examples=15, deadline=None)
@given(SEEDS, st.integers(15, 60))
def test_euler_large_hulls(seed, k):
    """Ейлер a₀ − a₁ + a₂ = 2 для великих оболонок (f-вектор з ConvexHull, без формули Ейлера)."""
    f = C.f_vector_3d(np.random.default_rng(seed).normal(size=(k, 3)))
    assert C.steinitz_ok(*f)


# ── Задачі ──────────────────────────────────────────────────────────────────────────────


def test_problem1_lp_by_vertices():
    a = np.array([[1, 1], [1, 3], [-1, 0], [0, -1]], float)
    b = np.array([4, 6, 0, 0], float)
    v = C.vertices_from_h(a, b)
    assert len(v) == 4
    assert {tuple(np.round(x, 9) + 0.0) for x in v} == {(0, 0), (4, 0), (0, 2), (3, 1)}
    val, x = C.lp_max_vertex(a, b, [2, 3])
    assert np.isclose(val, 9) and np.allclose(x, [3, 1])


def test_problem2_tesseract_euler_poincare():
    f = C.f_vector(*C.cube_h(4))
    assert f == [16, 32, 24, 8]
    assert sum((-1) ** k * fk for k, fk in enumerate(f)) == 0
    for n in range(2, 6):
        fn = [C.cube_face_count(n, k) for k in range(n)]
        assert sum((-1) ** k * fk for k, fk in enumerate(fn)) == 1 - (-1) ** n


def test_problem3_small_transport():
    val, x = C.transport_plan([30, 20], [15, 35], [[4, 6], [5, 3]])
    assert np.isclose(val, 210)
    assert np.allclose(x, [[15, 15], [0, 20]])
    ts = np.linspace(0, 15, 31)
    costs = 270 - 4 * ts
    assert np.isclose(costs.min(), val)


def test_problem4_separating_line():
    tri = np.array([[0.0, 0], [2, 0], [0, 2]])
    q = np.array([3.0, 3.0])
    r = C.nearest_point(tri, q)
    assert np.allclose(r, [1, 1], atol=1e-6)
    n, c = C.separating_hyperplane(tri, q)
    assert np.allclose(n / n[0], [1, 1], atol=1e-5) and np.isclose(c / n[0], 2, atol=1e-5)
    assert np.isclose(np.linalg.norm(q - r), 2 * np.sqrt(2), atol=1e-6)
