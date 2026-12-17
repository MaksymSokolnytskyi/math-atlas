"""Вінберг, гл. 7 §1 (с. 277–283): афінні простори, площини, теореми 1–4, барицентричні
координати, теореми Чеви й Менелая, скінченні афінні геометрії."""

from __future__ import annotations

from itertools import combinations

import numpy as np
import pytest
from hypothesis import given, settings
from hypothesis import strategies as st

from mathkit.core import affine as A

seeds = st.integers(0, 10**6)


def _flat(rng, n, k, scale=3.0):
    """Випадкова k-вимірна площина в ℝⁿ."""
    return rng.normal(size=n) * scale, np.linalg.qr(rng.normal(size=(n, k)))[0][:, :k]


# ── Означення 1: аксіоми, векторизація ────────────────────────────────────────────────


@settings(max_examples=60, deadline=None)
@given(seeds)
def test_def1_affine_hyperplane_model(seed):
    """S = {x ∈ ℝ³ : x₁+x₂+x₃ = 1} з V = {Σ = 0} — афінний простір без виділеного нуля:
    p + x ∈ S, аксіоми 1–3 і pq + qr = pr."""
    rng = np.random.default_rng(seed)

    def point():
        v = rng.normal(size=3)
        return v - (v.sum() - 1) / 3

    def vec():
        v = rng.normal(size=3)
        return v - v.sum() / 3

    p, q, r = point(), point(), point()
    x, y = vec(), vec()
    assert np.isclose((p + x).sum(), 1)  # операція S × V → S коректна
    assert np.allclose(p + (x + y), (p + x) + y)  # аксіома 1
    pq = q - p
    assert np.isclose(pq.sum(), 0) and np.allclose(p + pq, q)  # аксіома 3: pq ∈ V
    assert np.allclose((q - p) + (r - q), r - p)  # pq + qr = pr
    assert not np.isclose((p + q).sum(), 1)  # сума точок виходить з S — її немає


@settings(max_examples=60, deadline=None)
@given(seeds)
def test_vectorization_coordinates(seed):
    """Репер (o; e₁, …, eₙ): координати p + x — суми, координати pq — різниці."""
    rng = np.random.default_rng(seed)
    o = rng.normal(size=3)
    e = rng.normal(size=(3, 3)) + 2 * np.eye(3)

    def coords(pt):
        return np.linalg.solve(e, pt - o)

    p, q, x = rng.normal(size=(3, 3))
    assert np.allclose(coords(p + x), coords(p) + np.linalg.solve(e, x))
    assert np.allclose(np.linalg.solve(e, q - p), coords(q) - coords(p))


# ── Теорема 1 ────────────────────────────────────────────────────────────────────────


@settings(max_examples=80, deadline=None)
@given(seeds, st.integers(1, 4), st.integers(0, 4))
def test_thm1_flat_through_points(seed, k, deficit):
    """Через k+1 точку проходить площина розмірності ≤ k; містить усі точки; якщо dim = k —
    вона єдина (не залежить від вибору p₀)."""
    rng = np.random.default_rng(seed)
    n = 5
    r = max(0, k - deficit)  # точки в площині розмірності r ≤ k
    base = _flat(rng, n, r)
    pts = np.array([base[0] + base[1] @ rng.normal(size=r) for _ in range(k + 1)])
    f = A.flat_through(pts)
    assert A.flat_dim(f) <= k
    assert all(A.on_flat(f, p) for p in pts)
    g = A.flat_through(pts[::-1])  # інший p₀
    assert A.flat_dim(g) == A.flat_dim(f)
    assert all(A.on_flat(g, p) for p in [f[0] + f[1] @ rng.normal(size=A.flat_dim(f))])
    assert A.affinely_independent(pts) == (A.flat_dim(f) == k)


def test_thm1_independence_not_order_dependent():
    pts = np.array([[0, 0, 0], [1, 0, 0], [2, 0, 0], [0, 1, 0.0]])
    for perm in [(0, 1, 2, 3), (3, 2, 1, 0), (2, 0, 3, 1)]:
        assert not A.affinely_independent(pts[list(perm)])  # три точки на прямій
    assert A.affinely_independent(pts[[0, 1, 3]])


# ── Теорема 2: площини = множини розв'язків систем ───────────────────────────────────


@settings(max_examples=80, deadline=None)
@given(seeds, st.integers(0, 4))
def test_thm2_round_trip(seed, k):
    rng = np.random.default_rng(seed)
    n = 4
    f = _flat(rng, n, k)
    a, b = A.system_from_flat(f)
    assert a.shape[0] == n - k  # рівно n − dim U рівнянь
    for _ in range(5):
        x = f[0] + f[1] @ rng.normal(size=k)
        assert np.allclose(a @ x, b)
    g = A.flat_from_system(a, b)
    assert A.flat_dim(g) == k and A.on_flat(f, g[0])
    off = f[0] + rng.normal(size=n)
    assert A.on_flat(f, off) == np.allclose(a @ off, b)


def test_thm2_inconsistent_system_is_empty():
    assert A.flat_from_system([[1, 1], [1, 1]], [0, 1]) is None
    p0, u = A.flat_from_system([[1, 1, 1]], [1])
    assert u.shape == (3, 2) and np.isclose(p0.sum(), 1)


# ── Теорема 3, паралельність, мимобіжність ────────────────────────────────────────────


@settings(max_examples=100, deadline=None)
@given(seeds, st.integers(0, 3), st.integers(0, 3), st.booleans())
def test_thm3_intersection_criterion(seed, k1, k2, force):
    rng = np.random.default_rng(seed)
    n = 5
    f1, f2 = _flat(rng, n, k1), _flat(rng, n, k2)
    if force and k1 + k2 > 0:  # зсуваємо p₂ так, щоб p₁p₂ ∈ U₁ + U₂
        f2 = (f1[0] + np.hstack([f1[1], f2[1]]) @ rng.normal(size=k1 + k2), f2[1])
    meet = A.flat_intersection(f1, f2)
    assert (meet is not None) == A.flats_intersect(f1, f2)
    if meet is not None:
        p0, common = meet
        assert A.on_flat(f1, p0) and A.on_flat(f2, p0)
        expected = k1 + k2 - A.subspace_sum_dim(f1[1], f2[1])  # Грассман
        assert common.shape[1] == expected


def test_thm3_lines_in_space():
    x_axis = (np.zeros(3), np.array([[1.0, 0, 0]]).T)
    lifted_y = (np.array([0, 0, 1.0]), np.array([[0, 1.0, 0]]).T)
    shifted_x = (np.array([0, 1.0, 0]), np.array([[2.0, 0, 0]]).T)
    y_axis = (np.array([0, 5.0, 0]), np.array([[0, 1.0, 0]]).T)
    assert A.relative_position(x_axis, lifted_y) == "skew"
    assert A.relative_position(x_axis, shifted_x) == "parallel"
    assert A.relative_position(x_axis, y_axis) == "intersect"
    plane = (np.array([0, 0, 1.0]), np.eye(3)[:, :2])
    assert A.relative_position(x_axis, plane) == "parallel"  # U₁ ⊂ U₂


def test_problem1_skew_planes_need_dim5():
    """Задача 1: мимобіжні двовимірні площини існують у ℝ⁵ і не існують у ℝ⁴."""
    e = np.eye(5)
    p1 = (np.zeros(5), e[:, :2])
    p2 = (e[:, 4], e[:, 2:4])
    assert A.relative_position(p1, p2) == "skew"
    rng = np.random.default_rng(0)
    for _ in range(200):  # у ℝ⁴: U₁ ∩ U₂ = 0 ⇒ U₁ + U₂ = ℝ⁴ ⇒ перетинаються
        f1, f2 = _flat(rng, 4, 2), _flat(rng, 4, 2)
        if A.subspace_sum_dim(f1[1], f2[1]) == 4:
            assert A.flats_intersect(f1, f2)


@settings(max_examples=80, deadline=None)
@given(seeds, st.integers(0, 2), st.integers(0, 2), st.booleans())
def test_problem2_dim_aff_union(seed, k1, k2, force):
    """Задача 2: dim aff(P₁ ∪ P₂) = dim(U₁+U₂) [+1, якщо P₁ ∩ P₂ = ∅] — звіряємо з
    розмірністю афінної оболонки точок обох площин."""
    rng = np.random.default_rng(seed)
    n = 6
    f1, f2 = _flat(rng, n, k1), _flat(rng, n, k2)
    if force:
        f2 = (f1[0] + f1[1] @ rng.normal(size=k1), f2[1])
    pts = [f1[0]] + [f1[0] + c for c in f1[1].T] + [f2[0]] + [f2[0] + c for c in f2[1].T]
    assert A.dim_aff_union(f1, f2) == A.affine_dim(pts)


# ── Барицентричні комбінації ─────────────────────────────────────────────────────────


@settings(max_examples=100, deadline=None)
@given(seeds, st.integers(2, 6))
def test_barycentric_origin_independent(seed, k):
    rng = np.random.default_rng(seed)
    pts = rng.normal(size=(k, 3))
    w = rng.normal(size=k)
    w[-1] = 1 - w[:-1].sum()
    o1, o2 = rng.normal(size=(2, 3)) * 10
    assert np.allclose(A.barycentric_combination(pts, w, o1), A.barycentric_combination(pts, w, o2))


def test_barycentric_needs_sum_one():
    """Без Σλᵢ = 1 «o + Σλᵢ opᵢ» залежить від o: при λ = (1, 1) різниця — o' − o."""
    pts = np.array([[1.0, 0], [0, 1.0]])
    w = np.array([1.0, 1.0])
    o1, o2 = np.zeros(2), np.array([3.0, -1.0])
    r1 = o1 + (w[:, None] * (pts - o1)).sum(0)
    r2 = o2 + (w[:, None] * (pts - o2)).sum(0)
    assert np.allclose(r1 - r2, o2 - o1)
    with pytest.raises(ValueError):
        A.barycentric_combination(pts, w)


def test_problem3_centroid():
    """Задача 3: центр двох точок — середина; центр трикутника — перетин медіан."""
    p, q, r = np.array([0.0, 0]), np.array([4.0, 0]), np.array([1.0, 3])
    assert np.allclose(A.centroid([p, q]), (p + q) / 2)
    g = A.centroid([p, q, r])
    meet = A._line_meet(p, (q + r) / 2, q, (r + p) / 2)
    assert np.allclose(g, meet)
    assert np.allclose(g, p + 2 / 3 * ((q + r) / 2 - p))  # ділить медіану 2 : 1


@settings(max_examples=80, deadline=None)
@given(seeds)
def test_formula3_division(seed):
    """(3): r = λp + μq (λ + μ = 1, λ ≠ 0) ⇒ pr = (μ/λ)·rq."""
    rng = np.random.default_rng(seed)
    p, q = rng.normal(size=(2, 3))
    lam = rng.uniform(-3, 3)
    if abs(lam) < 0.05:
        lam = 0.5
    mu = 1 - lam
    r = lam * p + mu * q
    assert np.allclose(r - p, mu / lam * (q - r))


@settings(max_examples=60, deadline=None)
@given(seeds, st.integers(1, 3))
def test_problem4_hull_is_barycentric_combinations(seed, k):
    """Задача 4: aff M = {барицентричні комбінації точок M}."""
    rng = np.random.default_rng(seed)
    pts = rng.normal(size=(k + 1, 4))
    f = A.flat_through(pts)
    w = rng.normal(size=k + 1)
    w[0] = 1 - w[1:].sum()
    assert A.on_flat(f, A.barycentric_combination(pts, w))
    x = f[0] + f[1] @ rng.normal(size=A.flat_dim(f))  # довільна точка оболонки
    coef, *_ = np.linalg.lstsq(np.vstack([pts.T, np.ones(k + 1)]), np.append(x, 1), rcond=None)
    assert np.isclose(coef.sum(), 1) and np.allclose(coef @ pts, x)


# ── Теорема 4 і зауваження 1 ─────────────────────────────────────────────────────────


def test_thm4_f3_plane_exhaustive():
    """Над 𝔽₃ (|K| > 2): непорожня S ⊂ 𝔽₃² — площина ⇔ містить пряму через будь-які дві точки
    (усі 2⁹ − 1 підмножин)."""
    pts = A.fq_points(3, 2)
    flats = A.fq_flats(3, 2)
    assert len(flats) == 9 + 12 + 1
    for mask in range(1, 2**9):
        sub = frozenset(p for i, p in enumerate(pts) if mask >> i & 1)
        assert (sub in flats) == A.is_line_closed(sub, 3)


def test_remark1_f2_every_subset_line_closed():
    """Над 𝔽₂ пряма — дві точки, тож умову теореми 4 виконує кожна непорожня множина, але
    площин серед 15 непорожніх підмножин 𝔽₂² лише 11 (4 точки, 6 прямих, площина)."""
    pts = A.fq_points(2, 2)
    flats = A.fq_flats(2, 2)
    subsets = [frozenset(c) for k in range(1, 5) for c in combinations(pts, k)]
    assert all(A.is_line_closed(s, 2) for s in subsets)
    assert sum(s in flats for s in subsets) == 11
    assert frozenset([(0, 0), (1, 0), (0, 1)]) not in flats


@settings(max_examples=60, deadline=None)
@given(seeds)
def test_thm4_key_identity(seed):
    """Крок доведення: p = (1/λ)p₁ + ((λ−1)/λ)p₂ = p₀ + u₁ + u₂ для p₁ = p₀ + λu₁,
    p₂ = p₀ + (λ/(λ−1))u₂, λ ∉ {0, 1}."""
    rng = np.random.default_rng(seed)
    p0, u1, u2 = rng.normal(size=(3, 3))
    lam = rng.choice([-2.0, -0.5, 0.3, 2.0, 5.0])
    p1, p2 = p0 + lam * u1, p0 + lam / (lam - 1) * u2
    assert np.isclose(1 / lam + (lam - 1) / lam, 1)
    assert np.allclose(p1 / lam + (lam - 1) / lam * p2, p0 + u1 + u2)


# ── Барицентричні координати, Чева, Менелай ───────────────────────────────────────────


@settings(max_examples=80, deadline=None)
@given(seeds, st.integers(1, 4))
def test_barycentric_coordinates_unique(seed, n):
    rng = np.random.default_rng(seed)
    simplex = rng.normal(size=(n + 1, n)) + np.vstack([np.zeros(n), 3 * np.eye(n)])
    x = rng.normal(size=n)
    c = A.barycentric_coords(simplex, x)
    assert np.isclose(c.sum(), 1)
    assert np.allclose(c @ simplex, x)
    assert np.allclose(A.barycentric_coords(simplex, simplex[n]), np.eye(n + 1)[n])


TRI = (np.array([0.0, 0]), np.array([5.0, 0.5]), np.array([1.5, 4.0]))


@settings(max_examples=100, deadline=None)
@given(st.floats(0.2, 5), st.floats(0.2, 5), st.floats(-0.3, 0.3))
def test_example1_ceva(lam, mu, eps):
    """Приклад 1 (теорема Чеви): чевіани перетинаються ⇔ λμν = 1."""
    nu = 1 / (lam * mu)
    assert A.cevians_concurrent(*TRI, lam, mu, nu)
    if abs(eps) > 0.02:
        assert not A.cevians_concurrent(*TRI, lam, mu, nu * (1 + eps))


@settings(max_examples=100, deadline=None)
@given(st.floats(0.2, 5), st.floats(0.2, 5), st.floats(-0.3, 0.3))
def test_problem6_menelaus(lam, mu, eps):
    """Задача 6 (теорема Менелая): u, v, w на одній прямій ⇔ λμν = −1 (одна точка — на
    продовженні сторони)."""
    nu = -1 / (lam * mu)
    if abs(nu + 1) < 0.05:
        return
    assert A.menelaus_collinear(*TRI, lam, mu, nu)
    if abs(eps) > 0.02:
        assert not A.menelaus_collinear(*TRI, lam, mu, nu * (1 + eps))


def test_example1_barycentric_lines():
    """Точки прямої pu мають z : y = λ (у барицентричних координатах відносно p, q, r)."""
    lam = 2.5
    p, q, r = TRI
    u = A.divide(q, r, lam, 1)
    c_u = A.barycentric_coords(np.array(TRI), u)
    assert np.allclose(c_u, [0, 1 / (1 + lam), lam / (1 + lam)])
    for t in [0.2, 0.7, 1.4]:
        c = A.barycentric_coords(np.array(TRI), p + t * (u - p))
        assert np.isclose(c[2] / c[1], lam)


@settings(max_examples=60, deadline=None)
@given(seeds, st.integers(1, 4))
def test_problem5_rank_of_barycentric_matrix(seed, k):
    """Задача 5: p₀, …, pₖ афінно незалежні ⇔ ранг матриці їхніх барицентричних координат
    (відносно репера-симплекса) дорівнює k + 1."""
    rng = np.random.default_rng(seed)
    n = 4
    simplex = np.vstack([np.zeros(n), np.eye(n)])
    pts = rng.normal(size=(k + 1, n))
    if rng.random() < 0.5 and k >= 2:
        pts[-1] = 0.3 * pts[0] + 0.7 * pts[1]  # залежна
    bary = np.array([A.barycentric_coords(simplex, p) for p in pts])
    assert (np.linalg.matrix_rank(bary, tol=1e-9) == k + 1) == A.affinely_independent(pts)


# ── Задачі ───────────────────────────────────────────────────────────────────────────


@pytest.mark.parametrize(("q", "n"), [(2, 2), (2, 3), (3, 2), (3, 3), (5, 2)])
def test_task_count_flats(q, n):
    """Задача 7: k-вимірних площин в 𝔽_qⁿ рівно q^(n−k)·[n k]_q (перебір)."""
    flats = A.fq_flats(q, n)
    for k in range(n + 1):
        size = q**k
        assert sum(len(f) == size for f in flats) == A.count_k_flats(n, k, q)


def test_task_set_game():
    """Задача 7: у SET 81 карта = 𝔽₃⁴, «сет» = пряма; прямих 1080, через кожну карту — 40,
    і будь-які дві карти доповнюються до сету єдиним чином."""
    assert A.count_k_flats(4, 1, 3) == 1080 == 81 * 80 // 6
    cards = A.fq_points(3, 4)
    a = cards[17]
    sets_through_a = {
        frozenset([a, b, tuple((-x - y) % 3 for x, y in zip(a, b, strict=True))])
        for b in cards
        if b != a
    }
    assert len(sets_through_a) == 40
    for s in sets_through_a:
        x, y, z = sorted(s)
        assert A.is_set_triple(x, y, z)
        u = tuple((j - i) % 3 for i, j in zip(x, y, strict=True))
        assert A.fq_line(x, u, 3) == s


def test_task_fem_p1_interpolation():
    """Задача 8: лінійна (P1) інтерполяція на трикутнику — f(x) ≈ Σ λᵢ(x) f(pᵢ); точна для
    афінних f; похибка для x² у центрі — з відповіді задачі."""
    tri = np.array([[0.0, 0], [2, 0], [0, 1]])
    x = np.array([0.5, 0.25])
    lam = A.barycentric_coords(tri, x)
    assert np.allclose(lam, [0.5, 0.25, 0.25])

    def affine_f(pt):
        return 3 - 2 * pt[0] + 5 * pt[1]

    assert np.isclose(lam @ [affine_f(p) for p in tri], affine_f(x))
    quad = lam @ [p[0] ** 2 for p in tri]
    assert np.isclose(quad, 1.0) and np.isclose(quad - x[0] ** 2, 0.75)


def test_task_plane_equations_r4():
    """Задача 9: площина через (1,0,0,0), (0,1,0,0), (1,1,1,1) у ℝ⁴ — система
    x₁ + x₂ − x₃ = 1, x₃ − x₄ = 0 (перевіряємо, що задає ту саму площину)."""
    pts = np.array([[1.0, 0, 0, 0], [0, 1, 0, 0], [1, 1, 1, 1]])
    f = A.flat_through(pts)
    a, b = A.system_from_flat(f)
    assert a.shape[0] == 2 and all(np.allclose(a @ p, b) for p in pts)
    ours = np.array([[1.0, 1, -1, 0], [0, 0, 1, -1]]), np.array([1.0, 0])
    g = A.flat_from_system(*ours)
    assert A.flat_dim(g) == 2
    assert all(A.on_flat(g, p) for p in pts) and all(A.on_flat(f, g[0] + c) for c in g[1].T)
    # рядки обох систем задають той самий анулятор
    assert np.linalg.matrix_rank(np.vstack([a, ours[0]]), tol=1e-9) == 2


def test_task_lines_in_space():
    """Задача 10: прямі ℓ₁ = (1,0,2) + t(1,1,0), ℓ₂ = (0,3,0) + s(2,0,1), ℓ₃ = (2,1,2) + s(1,0,0)."""
    l1 = (np.array([1.0, 0, 2]), np.array([[1.0, 1, 0]]).T)
    l2 = (np.array([0.0, 3, 0]), np.array([[2.0, 0, 1]]).T)
    l3 = (np.array([2.0, 1, 2]), np.array([[1.0, 0, 0]]).T)
    assert A.relative_position(l1, l2) == "intersect"
    p0, _ = A.flat_intersection(l1, l2)
    assert np.allclose(p0, [4, 3, 2])
    assert A.relative_position(l1, l3) == "intersect"
    assert np.allclose(A.flat_intersection(l1, l3)[0], [2, 1, 2])
    assert A.relative_position(l2, l3) == "skew"
    assert A.dim_aff_union(l2, l3) == 3
