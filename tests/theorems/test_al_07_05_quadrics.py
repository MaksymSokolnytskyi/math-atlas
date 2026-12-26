"""Вінберг §7.5 — квадрики: лема 1, центри, пропозиції 1–6, теореми 1–2, класифікації (30)–(35)."""

from __future__ import annotations

import numpy as np
import pytest
from hypothesis import given, settings
from hypothesis import strategies as st

from mathkit.core import quadrics as Qd

SEEDS = st.integers(0, 10_000)


def _rand_quad(rng, n, rank=None):
    m = rng.normal(size=(n, n))
    A = m + m.T
    if rank is not None:
        w, u = np.linalg.eigh(A)
        w[np.argsort(np.abs(w))[: n - rank]] = 0
        A = u @ np.diag(w) @ u.T
    return Qd.AffQuad.make(A, rng.normal(size=n), rng.normal())


@settings(max_examples=40, deadline=None)
@given(SEEDS)
def test_lemma1_shift(seed):
    """Лема 1 (18): Q(o′ + x) = q(x) + (2q̇(a, x) + l(x)) + Q(a)."""
    rng = np.random.default_rng(seed)
    n = int(rng.integers(1, 5))
    Q = _rand_quad(rng, n)
    a, x = rng.normal(size=(2, n))
    Qs = Qd.shift(Q, a)
    assert np.isclose(Qs(x), Q(a + x))
    assert np.allclose(Qs.A, Q.A)  # q не залежить від початку
    assert np.isclose(Qs.c, Q(a)) and np.allclose(Qs.b, Q.grad(a))  # (20): c = Q(o), b = ∂Q(o)


@settings(max_examples=30, deadline=None)
@given(SEEDS)
def test_def2_centers(seed):
    """(21) ⇔ (22): центри — розв'язки dQ = 0; невироджена q — єдиний центр."""
    rng = np.random.default_rng(seed)
    n = int(rng.integers(2, 5))
    Q = _rand_quad(rng, n)
    o, basis = Qd.centers(Q)
    assert basis.shape[1] == 0 and Qd.is_center_of_function(Q, o)
    assert not Qd.is_center_of_function(Q, o + rng.normal(size=n))


def test_def2_no_center_paraboloid_and_plane_of_centers():
    """Параболоїд x² = y — центрів немає; x² − 1 у ℝ² — центри утворюють пряму x = 0."""
    assert Qd.centers(Qd.AffQuad.make([[1, 0], [0, 0]], [0, -1], 0)) is None
    _o, basis = Qd.centers(Qd.AffQuad.make([[1, 0], [0, 0]], [0, 0], -1))
    assert basis.shape[1] == 1 and np.allclose(np.abs(basis[:, 0]), [0, 1])


@settings(max_examples=40, deadline=None)
@given(SEEDS)
def test_prop1_line_meets_quadric_in_at_most_two_points(seed):
    """Пропозиція 1: пряма або лежить на квадриці, або має ≤ 2 спільні точки."""
    rng = np.random.default_rng(seed)
    n = int(rng.integers(2, 5))
    Q = _rand_quad(rng, n)
    p, v = rng.normal(size=(2, n))
    res = Qd.line_intersection(Q, p, v)
    assert res == "line" or len(res) <= 2
    if res != "line":
        for t in res:
            assert abs(Q(p + t * v)) < 1e-7


def test_prop1_rulings_lie_on_hyperboloid():
    """Однопорожнинний гіперболоїд і гіперболічний параболоїд містять цілі прямі."""
    hyp = Qd.AffQuad.make(np.diag([1, 1, -1]), None, -1)
    for th in np.linspace(0, 2 * np.pi, 7):
        for sg in (1, -1):
            p, v = Qd.ruling_lines_hyperboloid(th, sg)
            assert Qd.line_intersection(hyp, p, v) == "line"
    hp = Qd.AffQuad.make(np.diag([1, -1, 0]), [0, 0, -1], 0)  # x² − y² = z
    for s in (-1.0, 0.5, 2.0):  # (x − y)(x + y) = z: дві сім'ї прямих
        assert Qd.line_intersection(hp, [s, s, 0], [1, -1, 4 * s]) == "line"
        assert Qd.line_intersection(hp, [s, -s, 0], [1, 1, 4 * s]) == "line"
    assert Qd.line_intersection(hp, [0, 0, 1], [0, 0, 1]) != "line"  # вертикаль — 1 точка


def test_prop2_cone_vertex():
    """Пропозиція 2: x² + y² − z² = 0 — 0 вершина, і кожна пряма через 0 і точку конуса лежить на ньому."""
    cone = Qd.AffQuad.make(np.diag([1, 1, -1]))
    assert Qd.is_vertex(cone, np.zeros(3))
    rng = np.random.default_rng(0)
    for th in rng.uniform(0, 2 * np.pi, 5):
        p = np.array([np.cos(th), np.sin(th), 1.0])
        assert Qd.line_intersection(cone, np.zeros(3), p) == "line"


def test_prop3_quadric_has_non_vertex():
    """Пропозиція 3: на конусі точки ≠ 0 — не вершини; на сфері вершин немає."""
    cone = Qd.AffQuad.make(np.diag([1, 1, -1]))
    assert not Qd.is_vertex(cone, [1.0, 0.0, 1.0])
    sph = Qd.AffQuad.make(np.eye(3), None, -1)
    pts = Qd.sample_points(sph, 20)
    assert not any(Qd.is_vertex(sph, p) for p in pts)


@pytest.mark.parametrize(
    ("A", "b", "c"),
    [
        (np.diag([1, 2]), None, -1),
        (np.diag([1, -1]), None, -1),
        (np.diag([1, -1]), None, 0),
        (np.diag([1, 0]), [0, -1], 0),
        (np.diag([1, 1, -1]), None, -1),
        (np.diag([1, -1, 0]), [0, 0, -1], 0),
    ],
)
def test_thm1_equation_determined_up_to_scalar(A, b, c):
    """Теорема 1 над ℝ: афінно-квадратичні функції, що обертаються в нуль на квадриці, — одновимірний
    простір (пропорційні Q)."""
    Q = Qd.AffQuad.make(A, b, c)
    pts = Qd.sample_points(Q, 60, seed=1)
    assert Qd.vanishing_quadratics(pts) == 1


def test_remark1_counterexample_over_f3():
    """Зауваження 1: над 𝔽₃ x₁² + x₁x₂ + 1 = 0 і x₂² + x₁x₂ + 1 = 0 — та сама коніка {(1,1), (2,2)},
    але рівняння не пропорційні."""
    c1 = {(2, 0): 1, (1, 1): 1, (0, 0): 1}
    c2 = {(0, 2): 1, (1, 1): 1, (0, 0): 1}
    p1, p2 = Qd.points_mod_p(c1, 3), Qd.points_mod_p(c2, 3)
    assert p1 == p2 == {(1, 1), (2, 2)}
    v1, v2 = np.array([1, 1, 0, 1]), np.array([0, 1, 1, 1])  # (x₁², x₁x₂, x₂², 1)
    assert all(np.any((lam * v1 - v2) % 3 != 0) for lam in (1, 2))


def test_cor1_center_of_quadric_is_center_of_function():
    """Наслідок 1: центр еліпса (x−1)² + 2(y+2)² = 1 як множини — центр функції."""
    Q = Qd.AffQuad.make(np.diag([1, 2]), [-2, 8], 1 + 8 - 1)
    o, _ = Qd.centers(Q)
    assert np.allclose(o, [1, -2]) and Qd.is_center_of_function(Q, o)
    pts = Qd.sample_points(Q, 30, seed=3)
    for p in pts:
        assert abs(Q(2 * o - p)) < 1e-8  # X симетрична відносно o


@settings(max_examples=30, deadline=None)
@given(SEEDS)
def test_prop4_kernel_invariance(seed):
    """Пропозиція 4: Q(x + a) = Q(x) ∀x ⇔ a ∈ Ker Q = Ker q ∩ Ker l; не залежить від початку."""
    rng = np.random.default_rng(seed)
    n = int(rng.integers(3, 5))
    A = np.zeros((n, n))
    A[:2, :2] = np.diag(rng.uniform(0.5, 2, size=2))
    b = np.zeros(n)
    b[2] = rng.choice([0.0, 1.0])
    Q = Qd.AffQuad.make(A, b, -1)
    K = Qd.kernel(Q)
    assert K.shape[1] == n - 2 - int(b[2] != 0)
    x = rng.normal(size=n)
    for a in K.T:
        assert np.isclose(Q(x + 3 * a), Q(x))
    a = rng.normal(size=n)
    Ks = Qd.kernel(Qd.shift(Q, a))
    assert Ks.shape == K.shape and np.allclose(Ks @ Ks.T, K @ K.T)


def test_prop5_nondegenerate_at_most_one_center():
    """Пропозиція 5: два центри ⇒ циліндрична (Ker Q ≠ 0)."""
    Q = Qd.AffQuad.make(np.diag([1, 0]), None, -1)  # x² = 1 — пара паралельних прямих
    _o, basis = Qd.centers(Q)
    assert basis.shape[1] == 1 and Qd.kernel(Q).shape[1] == 1


@pytest.mark.parametrize(
    ("A", "b", "c", "name", "form"),
    [
        (np.diag([1, 2]), None, -1, "ellipse", "x1^2+x2^2 = 1"),
        (np.diag([1, -1]), None, -1, "hyperbola", "x1^2-x2^2 = 1"),
        (np.diag([1, -1]), None, 0, "pair of intersecting lines", "x1^2-x2^2 = 0"),
        (np.diag([1, 0]), [0, -1], 0, "parabola", "x1^2 = x2"),
        (np.diag([1, 1, 1]), None, -1, "ellipsoid", "x1^2+x2^2+x3^2 = 1"),
        (np.diag([1, 1, -1]), None, -1, "one-sheet hyperboloid", "x1^2+x2^2-x3^2 = 1"),
        (np.diag([1, -1, -1]), None, -1, "two-sheet hyperboloid", "x1^2-x2^2-x3^2 = 1"),
        (np.diag([-1, -1, 1]), None, 0, "quadratic cone", "x1^2+x2^2-x3^2 = 0"),
        (np.diag([1, 3, 0]), [0, 0, -1], 0, "elliptic paraboloid", "x1^2+x2^2 = x3"),
        (np.diag([1, -1, 0]), [0, 0, 1], 0, "hyperbolic paraboloid", "x1^2-x2^2 = x3"),
        (np.diag([1, 1, 0]), None, -1, "ellipse cylinder", "x1^2+x2^2 = 1"),
        (np.diag([1, 0, 0]), [0, 1, 0], 0, "parabola cylinder", "x1^2 = x2"),
    ],
)
def test_table1_affine_classification(A, b, c, name, form):
    """(30)–(32), таблиця 1, і циліндричні квадрики X = X₀ + U."""
    t = Qd.classify(Qd.AffQuad.make(A, b, c))
    assert t.name == name and t.normal_form() == form


@settings(max_examples=40, deadline=None)
@given(SEEDS)
def test_classification_is_affine_invariant(seed):
    """Тип не змінюється при афінній заміні координат (інтерпретація на с. 316)."""
    rng = np.random.default_rng(seed)
    n = int(rng.integers(2, 5))
    Q = _rand_quad(rng, n, rank=int(rng.integers(1, n + 1)))
    M = rng.normal(size=(n, n)) + 2 * np.eye(n)
    t = rng.normal(size=n)
    assert Qd.classify(Q) == Qd.classify(Q.transform(M, t))
    assert Qd.classify(Q) == Qd.classify(Q.scale(-2.5))


def test_classify_not_quadrics():
    """Означення 3: x² + y² + 1 = 0 (∅), x² = 0 (площина), x² + y² = 0 (точка) — не квадрики."""
    assert Qd.classify(Qd.AffQuad.make(np.eye(2), None, 1)) is None
    assert Qd.classify(Qd.AffQuad.make(np.diag([1, 0]))) is None
    assert Qd.classify(Qd.AffQuad.make(np.eye(2))) is None


@settings(max_examples=30, deadline=None)
@given(SEEDS)
def test_euclidean_form_is_motion_invariant(seed):
    """(33)–(35): λ не змінюються при русі (обертання + перенос)."""
    rng = np.random.default_rng(seed)
    n = 3
    kind = rng.integers(0, 3)
    lam = rng.uniform(0.5, 2, size=3) * rng.choice([-1, 1], size=3)
    if kind == 0:
        Q = Qd.AffQuad.make(np.diag(lam), None, -1)
    elif kind == 1:
        lam[0], lam[1] = abs(lam[0]), -abs(lam[1])
        Q = Qd.AffQuad.make(np.diag(lam))
    else:
        Q = Qd.AffQuad.make(np.diag([lam[0], lam[1], 0]), [0, 0, -1], 0)
    R, _ = np.linalg.qr(rng.normal(size=(n, n)))
    Qm = Q.transform(R, rng.normal(size=n))
    k1, l1 = Qd.euclidean_form(Q)
    k2, l2 = Qd.euclidean_form(Qm)
    assert k1 == k2 and np.allclose(l1, l2)


def test_prop6_paraboloid_vertex():
    """Пропозиція 6: вершина параболоїда єдина; в ній нормаль ∥ особливому напряму."""
    Q0 = Qd.AffQuad.make(np.diag([1.0, 2.0, 0.0]), [0, 0, -1], 0)
    rng = np.random.default_rng(5)
    R, _ = np.linalg.qr(rng.normal(size=(3, 3)))
    t = np.array([1.0, -2.0, 0.5])
    Q = Q0.transform(R.T, -R.T @ t)  # X(Q) = R·X(Q0) + t
    v, e = Qd.paraboloid_vertex(Q)
    assert np.allclose(v, t, atol=1e-8)
    assert abs(Q(v)) < 1e-9
    g = Q.grad(v)
    assert np.allclose(np.cross(g, e), 0, atol=1e-8)


def test_special_direction_meets_once_task2():
    """С. 321: пряма особливого напряму перетинає параболоїд рівно в одній точці; задача 2:
    для неособливого напряму є пряма, що не перетинає параболоїд."""
    Q = Qd.AffQuad.make(np.diag([1.0, 0.0]), [0, -1], 0)  # y = x²
    rng = np.random.default_rng(0)
    for p in rng.normal(size=(10, 2)) * 3:
        assert Qd.special_direction_hits(Q, p, [0, 1]) == 1
    v = np.array([1.0, 0.7])
    assert Qd.line_intersection(Q, [0.0, -5.0], v) == []


@settings(max_examples=25, deadline=None)
@given(SEEDS)
def test_thm2_transitivity_central(seed):
    """Теорема 2: φ ∈ O(V, q) переводить x у x′ на q = 1 (еліпсоїд, гіперболоїди)."""
    rng = np.random.default_rng(seed)
    sig = [np.diag([1.0, 1.0, 1.0]), np.diag([1.0, 1.0, -1.0]), np.diag([1.0, -1.0, -1.0])]
    G = sig[int(rng.integers(0, 3))]
    Q = Qd.AffQuad.make(G, None, -1)
    # Далекі точки гіперболоїда (|x| ~ 10³) мають q(x) = 1 лише з похибкою ε|x|², тож беремо близькі.
    pts = Qd.sample_points(Q, 60, seed=seed)
    x, xp = pts[np.linalg.norm(pts, axis=1) <= 20][:2]
    phi = Qd.orthogonal_map(G, x, xp)
    assert np.allclose(phi @ x, xp, atol=1e-8)
    assert np.allclose(phi.T @ G @ phi, G, atol=1e-8)


@settings(max_examples=25, deadline=None)
@given(SEEDS)
def test_thm2_transitivity_cone(seed):
    """Теорема 2 для конуса: на доповненні до вершини O(V, q) транзитивна."""
    rng = np.random.default_rng(seed)
    G = np.diag([1.0, 1.0, -1.0, -1.0]) if rng.integers(0, 2) else np.diag([1.0, 1.0, -1.0])
    n = G.shape[0]
    Q = Qd.AffQuad.make(G)

    def iso(rng):
        k = int((np.diag(G) > 0).sum())
        a = rng.normal(size=k)
        b = rng.normal(size=n - k)
        r = rng.uniform(0.5, 2)
        return np.concatenate([r * a / np.linalg.norm(a), r * b / np.linalg.norm(b)])

    x, xp = iso(rng), iso(rng)
    assert abs(Q(x)) < 1e-9 and abs(Q(xp)) < 1e-9
    phi = Qd.cone_map(G, x, xp)
    assert np.allclose(phi @ x, xp, atol=1e-8)
    assert np.allclose(phi.T @ G @ phi, G, atol=1e-8)


@settings(max_examples=25, deadline=None)
@given(SEEDS)
def test_thm2_paraboloid_shifts(seed):
    """f_a зберігає параболоїд u(y) = t і переводить вершину в будь-яку точку."""
    rng = np.random.default_rng(seed)
    lams = rng.uniform(0.5, 2, size=2) * rng.choice([-1, 1], size=2)
    y = rng.normal(size=2)
    t = float(np.sum(lams * y * y))
    a = rng.normal(size=2)
    y2, t2 = Qd.paraboloid_shift(lams, a, y, t)
    assert np.isclose(np.sum(lams * y2 * y2), t2)
    y0, t0 = Qd.paraboloid_shift(lams, y, np.zeros(2), 0.0)
    assert np.allclose(y0, y) and np.isclose(t0, t)


def test_task1_paraboloid_interior_orbit():
    """Задача 1: f_a діють транзитивно і в області u < xₙ: (0, −1) ↦ (y, u(y) − 1)."""
    lams = np.array([1.0, 2.0])
    for y in np.random.default_rng(0).normal(size=(5, 2)):
        y2, t2 = Qd.paraboloid_shift(lams, y, np.zeros(2), 1.0)
        assert np.isclose(t2 - np.sum(lams * y2 * y2), 1.0)


def test_tangent_hyperplane_and_smoothness():
    """С. 319: у невершинній точці d_pQ ≠ 0 і d_pQ(x − p) = 0 — дотична гіперплощина."""
    sph = Qd.AffQuad.make(np.eye(3), None, -1)
    p = np.array([0.0, 0.6, 0.8])
    nvec, d = Qd.tangent_hyperplane(sph, p)
    assert np.allclose(nvec / np.linalg.norm(nvec), p) and np.isclose(d, 2.0)


def test_problem1_conic_hyperbola():
    """Задача 1 нотатки: x² + 4xy + y² − 2x + 4y = 0 — гіпербола з центром (−5/3, 4/3),
    у прямокутних координатах −(9/13)x′² + (3/13)y′² = 1."""
    Q = Qd.AffQuad.make([[1, 2], [2, 1]], [-2, 4], 0)
    assert Qd.classify(Q).name == "hyperbola"
    assert np.allclose(Qd.centers(Q)[0], [-5 / 3, 4 / 3])
    kind, lam = Qd.euclidean_form(Q)
    assert kind == "I" and np.allclose(lam, [-9 / 13, 3 / 13])


def test_problem2_two_sheet_hyperboloid():
    """Задача 2 нотатки: x² + y² − z² − 2x + 4z = 0 ⇔ (z − 2)² − (x − 1)² − y² = 3."""
    Q = Qd.AffQuad.make(np.diag([1, 1, -1]), [-2, 0, 4], 0)
    assert Qd.classify(Q).name == "two-sheet hyperboloid"
    assert np.allclose(Qd.centers(Q)[0], [1, 0, 2])
    assert np.isclose(Q([1, 0, 2]), 3.0)


def test_problem3_saddle_z_equals_xy():
    """Задача 3 нотатки: z = xy — гіперболічний параболоїд; прямі x = a, z = ay і y = b, z = bx."""
    Q = Qd.AffQuad.make([[0, 0.5, 0], [0.5, 0, 0], [0, 0, 0]], [0, 0, -1], 0)
    assert Qd.classify(Q).name == "hyperbolic paraboloid"
    for a in (-1.0, 0.3, 2.0):
        assert Qd.line_intersection(Q, [a, 0, 0], [0, 1, a]) == "line"
        assert Qd.line_intersection(Q, [0, a, 0], [1, 0, a]) == "line"


def test_problem4_parabola_vertex_axis():
    """Задача 4 нотатки: x² − 2xy + y² − 4x − 4y = 0 — парабола з вершиною 0, віссю x = y,
    у прямокутних координатах (√2/4)s² = w."""
    Q = Qd.AffQuad.make([[1, -1], [-1, 1]], [-4, -4], 0)
    assert Qd.classify(Q).name == "parabola"
    v, e = Qd.paraboloid_vertex(Q)
    assert np.allclose(v, 0, atol=1e-12) and np.isclose(abs(e @ [1, 1]) / np.sqrt(2), 1)
    kind, lam = Qd.euclidean_form(Q)
    assert kind == "III" and np.allclose(lam, [np.sqrt(2) / 4])


def test_exercise1_empty_sets_not_proportional():
    """Вправа 1: x² + y² + 1 і x² + 2y² + 1 мають однаковий (порожній) нуль-множину, але
    непропорційні — умова «X — квадрика» в теоремі 1 потрібна."""
    q1 = Qd.AffQuad.make(np.diag([1, 1]), None, 1)
    q2 = Qd.AffQuad.make(np.diag([1, 2]), None, 1)
    assert Qd.classify(q1) is None and Qd.classify(q2) is None
    xs = np.random.default_rng(0).normal(size=(200, 2)) * 3
    assert all(q1(x) > 0 and q2(x) > 0 for x in xs)


def test_exercise2_parabolas_affine_not_euclidean():
    """Вправа 2: y = x² і y = 2x² афінно еквівалентні, але не рухом (λ = 1 ≠ 2)."""
    p1 = Qd.AffQuad.make(np.diag([1.0, 0.0]), [0, -1], 0)
    p2 = Qd.AffQuad.make(np.diag([2.0, 0.0]), [0, -1], 0)
    assert Qd.classify(p1) == Qd.classify(p2)
    p2_affine = p2.transform(np.diag([1 / np.sqrt(2), 1.0]), np.zeros(2))
    assert np.allclose(p2_affine.A, p1.A) and np.allclose(p2_affine.b, p1.b)
    assert not np.allclose(Qd.euclidean_form(p1)[1], Qd.euclidean_form(p2)[1])


def test_exercise3_lines_through_saddle_point():
    """Вправа 3: через 0 на x² − y² = z проходять рівно дві прямі: x = ±y, z = 0."""
    Q = Qd.AffQuad.make(np.diag([1, -1, 0]), [0, 0, -1], 0)
    on = []
    for th in np.linspace(0, np.pi, 721)[:-1]:
        for phi in np.linspace(-np.pi / 2, np.pi / 2, 61):
            v = np.array([np.cos(th) * np.cos(phi), np.sin(th) * np.cos(phi), np.sin(phi)])
            if Qd.line_intersection(Q, np.zeros(3), v) == "line":
                on.append(v)
    dirs = {tuple(np.round(np.abs(v), 6)) for v in on}
    assert dirs == {(round(np.sqrt(0.5), 6), round(np.sqrt(0.5), 6), 0.0)}
