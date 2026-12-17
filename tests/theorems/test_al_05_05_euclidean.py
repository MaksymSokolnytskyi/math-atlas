"""al.05.05: евклідів простір — Коші — Буняковський, кут, матриця Грама (теорема 1), ортогональні
матриці, проєкції й процес ортогоналізації (приклад 5), відстань до підпростору (теореми 2–3),
об'єм паралелепіпеда (теореми 4–5), ізоморфізм (теорема 6); задачі 1–2 Вінберга, регресія, симплекс."""

import itertools
import math
from fractions import Fraction

import numpy as np
import pytest
from hypothesis import given, settings
from hypothesis import strategies as st

from mathkit.core import affine as A
from mathkit.core import determinants as D

vec = st.lists(st.integers(-6, 6), min_size=3, max_size=3).map(np.array)
poly = st.lists(st.integers(-5, 5), min_size=1, max_size=5)


def _spd(rng, n):
    m = rng.normal(size=(n, n))
    return m @ m.T + n * np.eye(n)


# ── Коші — Буняковський і кут ──────────────────────────────────────────────


@settings(max_examples=80)
@given(vec, vec, st.integers(0, 10_000))
def test_prop1_cauchy_bunyakovsky(x, y, seed):
    g = _spd(np.random.default_rng(seed), 3)
    gap = A.cauchy_bunyakovsky_gap(x, y, g)
    assert gap >= -1e-7 * (1 + abs(A.form(g, x, x)) * abs(A.form(g, y, y)))
    lam = 2.5
    assert abs(A.cauchy_bunyakovsky_gap(x, lam * x, g)) < 1e-6 * (1 + A.form(g, x, x).real ** 2)


@settings(max_examples=80)
@given(poly, poly)
def test_example4_integral_cb_exact(p, q):
    """(23)–(24) точно: (∫pq)² ≤ ∫p²·∫q²; (∫f)² ≤ ∫f², рівність ⇔ f стала."""
    assert A.poly_inner_01(p, q) ** 2 <= A.poly_inner_01(p, p) * A.poly_inner_01(q, q)
    lhs, rhs = A.poly_inner_01(p, [1]) ** 2, A.poly_inner_01(p, p)
    is_const = all(c == 0 for c in p[1:])
    assert (lhs == rhs) == is_const and lhs <= rhs


def test_angle_right_and_straight():
    assert A.angle([1, 0, 0], [0, 2, 0]) == pytest.approx(math.pi / 2)
    assert A.angle([1, 1, 0], [-2, -2, 0]) == pytest.approx(math.pi)


@settings(max_examples=60)
@given(vec, vec)
def test_triangle_inequality(x, y):
    """(32) з (22): |x + y|² = |x|² + 2(x, y) + |y|² ≤ (|x| + |y|)²."""
    assert np.linalg.norm(x + y) <= np.linalg.norm(x) + np.linalg.norm(y) + 1e-12


# ── теорема 1: det G ≥ 0 ─────────────────────────────────────────────────────


@settings(max_examples=60)
@given(st.integers(1, 4), st.integers(0, 10_000))
def test_thm1_gram_det(k, seed):
    rng = np.random.default_rng(seed)
    a = rng.normal(size=(k, 4))
    assert A.gram_det(a) > 0
    dep = np.vstack([a, rng.normal(size=k) @ a])
    assert abs(A.gram_det(dep)) < 1e-9 * (1 + np.abs(dep).max() ** (2 * (k + 1)))


def test_thm1_needs_positive_definite():
    """Контрприклад на умову: для форми Мінковського diag(1, −1) «Грам» може мати det < 0."""
    g = np.diag([1.0, -1.0])
    assert A.gram_det([[1, 0], [0, 1]], g) < 0


# ── ортогональні матриці ─────────────────────────────────────────────────────


@pytest.mark.parametrize("seed", range(5))
def test_def4_orthogonal_matrix(seed):
    c, _ = np.linalg.qr(np.random.default_rng(seed).normal(size=(4, 4)))
    assert A.is_orthogonal_matrix(c) and A.is_orthogonal_matrix(c.T)
    assert abs(np.linalg.det(c)) == pytest.approx(1.0)


def test_det_one_not_orthogonal():
    """det C = ±1 не тягне ортогональності («но не наоборот»)."""
    c = np.array([[2.0, 0.0], [0.0, 0.5]])
    assert np.linalg.det(c) == pytest.approx(1.0) and not A.is_orthogonal_matrix(c)


# ── проєкції й ортогоналізація ───────────────────────────────────────────────


@pytest.mark.parametrize("seed", range(6))
def test_projection_formulas(seed):
    rng = np.random.default_rng(seed)
    g = _spd(rng, 5)
    basis = rng.normal(size=(2, 5))
    x = rng.normal(size=5)
    y, z = A.projection(x, basis, g), A.orth_part(x, basis, g)
    assert np.allclose(y + z, x)
    for e in basis:
        assert abs(A.form(g, z, e)) < 1e-9
    ortho = A.gram_schmidt(basis, g)  # (28): ортонормований базис U
    y28 = sum(A.form(g, x, e).real * e for e in ortho)
    assert np.allclose(y, y28)


def test_example5_legendre_exact():
    """Приклад 5: f₂ = x − ½, f₃ = x² − x + 1/6, f₄ = x³ − 3/2x² + 3/5x − 1/20;
    (f_k, f_k) = 1, 1/12, 1/180, 1/2800."""
    f = A.poly_gram_schmidt_01(4)
    F = Fraction
    assert f[1] == [F(-1, 2), 1]
    assert f[2] == [F(1, 6), -1, 1]
    assert f[3] == [F(-1, 20), F(3, 5), F(-3, 2), 1]
    assert [A.poly_inner_01(p, p) for p in f] == [1, F(1, 12), F(1, 180), F(1, 2800)]
    for p, q in itertools.combinations(f, 2):
        assert A.poly_inner_01(p, q) == 0


def test_hilbert_det_is_product_of_norms():
    """det G(e₁, …, e_n) не змінюється при ортогоналізації (трикутна заміна з 1 на діагоналі):
    det H₄ = 1 · 1/12 · 1/180 · 1/2800 = 1/6048000."""
    d = D.det_gauss(A.hilbert_gram(4))
    f = A.poly_gram_schmidt_01(4)
    prod = math.prod(A.poly_inner_01(p, p) for p in f)
    assert d == prod == Fraction(1, 6048000)


# ── теореми 2–3: відстань до підпростору ─────────────────────────────────────


@pytest.mark.parametrize("seed", range(6))
def test_thm2_nearest_point(seed):
    rng = np.random.default_rng(seed)
    basis = rng.normal(size=(2, 4))
    x = rng.normal(size=4)
    d = A.distance_to_subspace(x, basis)
    y = A.projection(x, basis)
    for _ in range(200):
        y2 = rng.normal(size=2) @ basis
        assert np.linalg.norm(x - y2) >= d - 1e-12
        if np.linalg.norm(y2 - y) > 1e-6:
            assert np.linalg.norm(x - y2) > d
    assert np.linalg.norm(x - y) == pytest.approx(d)


@pytest.mark.parametrize("seed", range(6))
def test_thm3_gram_distance(seed):
    rng = np.random.default_rng(seed)
    g = _spd(rng, 5)
    basis = rng.normal(size=(3, 5))
    x = rng.normal(size=5)
    assert A.distance_gram_formula(x, basis, g) == pytest.approx(
        A.distance_to_subspace(x, basis, g)
    )


def test_example6_nearest_quadratic_to_cube():
    """Приклад 6: найближчий до x³ квадратний тричлен — 3/2x² − 3/5x + 1/20, відстань 1/(20√7)."""
    f4 = A.poly_gram_schmidt_01(4)[3]
    best = [-c for c in f4[:3]]
    assert best == [Fraction(1, 20), Fraction(-3, 5), Fraction(3, 2)]
    resid = [0, 0, 0, 1]
    resid = [r - b for r, b in zip(resid, [*best, 0], strict=True)]
    assert A.poly_inner_01(resid, resid) == Fraction(1, 2800)
    assert math.sqrt(1 / 2800) == pytest.approx(1 / (20 * math.sqrt(7)))


# ── теореми 4–5: об'єм ───────────────────────────────────────────────────────


@pytest.mark.parametrize("seed", range(6))
def test_thm4_thm5_volume(seed):
    rng = np.random.default_rng(seed)
    a = rng.normal(size=(4, 4))
    v = A.volume_inductive(a)
    assert v**2 == pytest.approx(A.gram_det(a))
    assert v == pytest.approx(abs(np.linalg.det(a))) == pytest.approx(D.gram_volume(a))
    for perm in itertools.permutations(range(4)):
        assert A.volume_inductive(a[list(perm)]) == pytest.approx(v)


def test_thm4_lower_dimensional_parallelepiped():
    """k-вимірний паралелепіпед у ℝⁿ: |det| не визначений, а √det G працює (площа в ℝ³)."""
    a = np.array([[1.0, 0, 0], [1.0, 2, 2]])
    assert (
        A.volume_inductive(a)
        == pytest.approx(math.sqrt(A.gram_det(a)))
        == pytest.approx(np.linalg.norm(np.cross(*a)))
    )


# ── теорема 6: ізоморфізм ────────────────────────────────────────────────────


@pytest.mark.parametrize("seed", range(4))
def test_thm6_isomorphic_to_standard(seed):
    """Ортонормований базис простору (ℝⁿ, g) ↦ стандартний базис: ізометрія на (ℝⁿ, ·)."""
    rng = np.random.default_rng(seed)
    g = _spd(rng, 4)
    e = A.gram_schmidt(np.eye(4), g)  # рядки — ортонормований базис для g
    assert np.allclose(A.gram(e, g), np.eye(4))
    f = np.linalg.inv(e.T)  # координати в базисі e: x = eᵀ·c ⇒ c = f x
    for _ in range(10):
        x, y = rng.normal(size=4), rng.normal(size=4)
        assert (f @ x) @ (f @ y) == pytest.approx(A.form(g, x, y).real)


# ── задачі ───────────────────────────────────────────────────────────────────


def test_task1_regular_tetrahedron_dihedral():
    """Задача 1 Вінберга: правильний тетраедр — двогранний кут arccos(1/3) ≈ 70,53°; для будь-якого
    тетраедра det G(n₁, …, n₄) = 0 і Σ Sᵢnᵢ = 0."""
    reg = np.array([[1, 1, 1], [1, -1, -1], [-1, 1, -1], [-1, -1, 1]], float)
    ang = A.dihedral_angles(reg)
    off = ang[~np.eye(4, dtype=bool)]
    assert np.allclose(off, math.acos(1 / 3))
    rng = np.random.default_rng(1)
    for _ in range(10):
        v = rng.normal(size=(4, 3))
        assert abs(A.normals_gram_det(v)) < 1e-9
        n, s = A.face_normals(v)
        assert np.allclose(s @ n, 0)


def test_task1_relation_for_right_corner():
    """«Прямий кут» тетраедра 0, e₁, e₂, e₃: три двогранні кути при вершині 0 прямі, і з det G = 0
    випливає cos²φ₁ + cos²φ₂ + cos²φ₃ = 1 для кутів при гіпотенузній грані."""
    v = np.array([[0, 0, 0], [1, 0, 0], [0, 1, 0], [0, 0, 1]], float)
    ang = A.dihedral_angles(v)
    cos_hyp = np.cos(ang[0, 1:])
    assert np.sum(cos_hyp**2) == pytest.approx(1.0)
    assert np.allclose(ang[1:, 1:][~np.eye(3, dtype=bool)], math.pi / 2)


@pytest.mark.parametrize("seed", range(5))
def test_task2_qr_unique(seed):
    rng = np.random.default_rng(seed)
    a = rng.normal(size=(4, 4))
    o, b = A.qr_gram_schmidt(a)
    assert A.is_orthogonal_matrix(o)
    assert np.allclose(b, np.triu(b)) and np.all(np.diag(b) > 0)
    assert np.allclose(o @ b, a)
    q, r = np.linalg.qr(a)
    s = np.sign(np.diag(r))
    assert np.allclose(q * s, o) and np.allclose((r.T * s).T, b)


def test_task3_least_squares_is_projection():
    """Задача 3: МНК — проєкція y на простір стовпців X; залишок ⊥ стовпцям, ‖залишок‖² за теоремою 3."""
    rng = np.random.default_rng(7)
    xs = np.linspace(0, 1, 12)
    X = np.vstack([np.ones_like(xs), xs, xs**2])
    y = np.sin(3 * xs) + 0.1 * rng.normal(size=12)
    coef, *_ = np.linalg.lstsq(X.T, y, rcond=None)
    assert np.allclose(A.projection(y, X), X.T @ coef)
    assert np.linalg.norm(y - X.T @ coef) == pytest.approx(A.distance_gram_formula(y, X))


@pytest.mark.parametrize("n", [1, 2, 3, 4, 5])
def test_task4_regular_simplex_volume(n):
    """Задача 4: правильний n-симплекс з ребром 1 має об'єм √(n+1)/(n!·2^(n/2)); паралелепіпед на
    ребрах з вершини — в n! разів більший; G = ½(E + J)."""
    gm = 0.5 * (np.eye(n) + np.ones((n, n)))
    edges = np.linalg.cholesky(gm)  # рядки — вектори з довжинами 1 і кутами 60°
    assert np.allclose(A.gram(edges), gm)
    vol = A.volume_inductive(edges) / math.factorial(n)
    assert vol == pytest.approx(math.sqrt(n + 1) / (math.factorial(n) * 2 ** (n / 2)))
