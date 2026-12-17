"""Вінберг, гл. 7 §4 як тести: відстань до площини й між площинами (задача 1), рухи й відбиття
(означення 2, приклад 1), розклад на відбиття (задача 2), вісь руху (теорема 1, задача 3),
класифікація рухів площини й простору, композиція поворотів (приклад 2, пропозиція 1, задача 4),
групи симетрій правильних многогранників і прапори (означення 3, задача 5), O₁,₁ і «третя
ознака» на псевдоевклідовій площині (задачі 6–7); контрприклади на умови."""

from __future__ import annotations

import numpy as np
import pytest
from hypothesis import given, settings
from hypothesis import strategies as st
from scipy.stats import special_ortho_group

from mathkit.core import motions as M

SEEDS = st.integers(0, 10_000)


def _orthogonal(rng, n, proper=None):
    a = special_ortho_group.rvs(n, random_state=rng) if n > 1 else np.eye(1)
    if proper is False or (proper is None and rng.random() < 0.5):
        a = a @ np.diag([-1.0] + [1.0] * (n - 1))
    return a


@settings(max_examples=40, deadline=None)
@given(SEEDS)
def test_distance_to_plane_is_minimal(seed):
    """ρ(p, P) = |z|, і основа перпендикуляра — найближча точка площини."""
    rng = np.random.default_rng(seed)
    n, k = 4, int(rng.integers(1, 4))
    p0, basis, p = rng.normal(size=n), rng.normal(size=(n, k)), rng.normal(size=n)
    d = M.distance_to_plane(p, p0, basis)
    q = M.foot_of_perpendicular(p, p0, basis)
    assert np.isclose(np.linalg.norm(p - q), d)
    others = p0 + rng.normal(size=(200, k)) @ basis.T
    assert np.all(np.linalg.norm(others - p, axis=1) >= d - 1e-9)
    assert np.allclose(basis.T @ (p - q), 0, atol=1e-9)  # pq ⊥ U


@settings(max_examples=30, deadline=None)
@given(SEEDS)
def test_problem1_distance_between_planes(seed):
    """Задача 1: ρ(P₁, P₂) = |ort_{U₁+U₂} p₁p₂| = min |x₁ − x₂| (перевірка мінімізацією)."""
    rng = np.random.default_rng(seed)
    n = 4
    u1, u2 = rng.normal(size=(n, 1)), rng.normal(size=(n, 2))
    p1, p2 = rng.normal(size=n), rng.normal(size=n)
    d = M.distance_between_planes(p1, u1, p2, u2)
    # min_{s,t} |p1 + U1 s − p2 − U2 t| — найменші квадрати
    coef = np.linalg.lstsq(np.hstack([u1, -u2]), p2 - p1, rcond=None)[0]
    best = np.linalg.norm(p1 + u1 @ coef[:1] - p2 - u2 @ coef[1:])
    assert np.isclose(d, best, atol=1e-9)


def test_problem1_skew_lines_in_space():
    """Мимобіжні прямі x = (t, 0, 0) і (0, s, 1): відстань 1; паралельні — через U₁ + U₂ = U₁."""
    assert np.isclose(
        M.distance_between_planes([0, 0, 0], [[1], [0], [0]], [0, 0, 1], [[0], [1], [0]]), 1.0
    )
    assert np.isclose(
        M.distance_between_planes([0, 0, 0], [[1], [0], [0]], [0, 3, 4], [[2], [0], [0]]), 5.0
    )


@settings(max_examples=30, deadline=None)
@given(SEEDS)
def test_motion_preserves_distance(seed):
    rng = np.random.default_rng(seed)
    a, t = _orthogonal(rng, 3), rng.normal(size=3)
    x, y = rng.normal(size=(2, 3))
    assert np.isclose(np.linalg.norm(M.apply(a, t, x) - M.apply(a, t, y)), np.linalg.norm(x - y))


def test_affine_non_orthogonal_is_not_motion():
    """Контрприклад до означення 2: афінне перетворення з неортогональним диференціалом
    змінює відстані."""
    a = np.array([[2.0, 0.0], [0.0, 1.0]])
    assert not M.is_orthogonal(a)
    assert not np.isclose(np.linalg.norm(M.apply(a, [0, 0], [1, 0])), 1.0)


def test_example1_reflection():
    """Приклад 1: r_H(q + λe) = q − λe; dr_H — ортогональне відбиття; det = −1."""
    rng = np.random.default_rng(1)
    e = rng.normal(size=3)
    e /= np.linalg.norm(e)
    a, t = M.reflection(e, 0.7)
    q = rng.normal(size=3)
    q = q - (q @ e - 0.7) * e  # q ∈ H
    lam = 1.3
    assert np.allclose(M.apply(a, t, q + lam * e), q - lam * e)
    assert np.isclose(np.linalg.det(a), -1) and M.is_orthogonal(a)


def test_parallel_reflections_give_translation():
    """r_{H₁} r_{H₂} для паралельних H₁, H₂ — зсув на подвоєний спільний перпендикуляр (рис. 12)."""
    e = np.array([0.0, 0.0, 1.0])
    f = M.compose(M.reflection(e, 2.0), M.reflection(e, 0.5))
    assert np.allclose(f[0], np.eye(3)) and np.allclose(f[1], [0, 0, 3.0])


def test_intersecting_reflections_give_rotation():
    """Перетин по (n − 2)-площині: поворот на подвоєний кут між H₁ і H₂."""
    phi = 0.4
    e1, e2 = np.array([1.0, 0, 0]), np.array([np.cos(phi), np.sin(phi), 0])
    a, t = M.compose(M.reflection(e2), M.reflection(e1))
    kind, ang = M.rotation_axis_angle(a)
    assert kind == "rotation" and np.isclose(ang, 2 * phi) and np.allclose(t, 0)


@settings(max_examples=40, deadline=None)
@given(SEEDS)
def test_problem2_reflections_generate(seed):
    """Задача 2: кожен рух — добуток не більш ніж n + 1 відбиттів."""
    rng = np.random.default_rng(seed)
    n = int(rng.integers(1, 5))
    a, t = _orthogonal(rng, n), rng.normal(size=n)
    mirrors = M.as_reflections(a, t)
    assert len(mirrors) <= n + 1
    b, s = M.product_of_reflections(mirrors, n)
    assert np.allclose(b, a, atol=1e-8) and np.allclose(s, t, atol=1e-8)
    # парність кількості відбиттів = власний / невласний
    assert (len(mirrors) % 2 == 0) == (np.linalg.det(a) > 0)


@settings(max_examples=50, deadline=None)
@given(SEEDS)
def test_theorem1_axis(seed):
    """Теорема 1: P = p + U інваріантна, f|_P — зсув на b ∈ U, A не має нерухомих векторів у U^⊥."""
    rng = np.random.default_rng(seed)
    n = int(rng.integers(1, 5))
    a = _orthogonal(rng, n)
    # іноді робимо нерухомий підпростір нетривіальним
    if rng.random() < 0.5 and n >= 2:
        k = int(rng.integers(1, n))
        q = special_ortho_group.rvs(n, random_state=rng)
        block = np.eye(n)
        block[k:, k:] = _orthogonal(rng, n - k)
        a = q @ block @ q.T
    t = rng.normal(size=n)
    p, u, b = M.motion_axis(a, t)
    assert np.allclose(M.apply(a, t, p), p + b, atol=1e-8)
    if u.size:
        for col in u.T:
            assert np.allclose(M.apply(a, t, p + 0.7 * col), p + 0.7 * col + b, atol=1e-8)
        assert np.allclose(b, u @ (u.T @ b), atol=1e-9)
    # A − E невироджений на U^⊥
    perp = np.linalg.svd(u.T if u.size else np.zeros((0, n)), full_matrices=True)[2][
        u.shape[1] if u.size else 0 :
    ]
    if perp.size:
        assert np.linalg.matrix_rank((a - np.eye(n)) @ perp.T, tol=1e-8) == perp.shape[0]


@settings(max_examples=30, deadline=None)
@given(SEEDS)
def test_problem3_axis_is_min_displacement(seed):
    """Задача 3: |f(x) − x| ≥ |b|, і рівність на осі."""
    rng = np.random.default_rng(seed)
    a, t = _orthogonal(rng, 3), rng.normal(size=3)
    nb, observed = M.min_displacement(a, t, rng)
    assert observed >= nb - 1e-9
    p, _, _b = M.motion_axis(a, t)
    assert np.isclose(np.linalg.norm(M.apply(a, t, p) - p), nb)


def test_classification_plane_and_space():
    """Класифікація с. 305–306 для типових прикладів; dim U^⊥ парна для власних рухів."""
    r90 = M.rot2(np.pi / 2)
    assert M.classify(r90, [1.0, 0.0]) == "rotation"
    refl = np.diag([1.0, -1.0])
    assert M.classify(refl, [0.0, 0.0]) == "reflection"
    assert M.classify(refl, [2.0, 0.0]) == "glide reflection"
    assert M.classify(refl, [0.0, 2.0]) == "reflection"  # зсув ⊥ осі «поглинається»
    rz = np.eye(3)
    rz[:2, :2] = M.rot2(0.8)
    assert M.classify(rz, [0, 0, 1.0]) == "screw motion"
    assert M.classify(rz, [1.0, 2.0, 0]) == "rotation"
    assert M.classify(-np.eye(3), [1.0, 1.0, 1.0]) == "rotoreflection"
    assert M.classify(np.diag([1.0, 1.0, -1.0]), [1, 0, 0.0]) == "glide reflection"
    assert M.classify(np.eye(3), [1, 0, 0.0]) == "translation"
    assert M.classify(-np.eye(1), [3.0]) == "point reflection"


@settings(max_examples=30, deadline=None)
@given(SEEDS)
def test_parity_of_axis_codimension(seed):
    """dim U^⊥ парна для власних рухів і непарна для невласних."""
    rng = np.random.default_rng(seed)
    n = int(rng.integers(2, 6))
    a = _orthogonal(rng, n)
    _, u, _ = M.motion_axis(a, rng.normal(size=n))
    codim = n - (u.shape[1] if u.size else 0)
    assert (codim % 2 == 0) == (np.linalg.det(a) > 0)


@settings(max_examples=40, deadline=None)
@given(SEEDS)
def test_example2_and_problem4_composition_of_rotations(seed):
    """Приклад 2: s_{p,α} s_{q,β} — поворот на α + β навколо r; задача 4 — побудова r."""
    rng = np.random.default_rng(seed)
    p, q = rng.normal(size=2), rng.normal(size=2)
    al, be = rng.uniform(0.2, 2.8, size=2)
    a, t = M.compose(M.rotation_about(p, al), M.rotation_about(q, be))
    assert np.allclose(a, M.rot2(al + be))
    r = M.rotation_center(a, t)
    assert np.allclose(M.composition_center(p, al, q, be), r, atol=1e-8)


def test_example2_translation_when_angles_cancel():
    """Кут α + β ∈ 2πℤ: композиція — паралельний перенос (немає центру)."""
    a, t = M.compose(M.rotation_about([0, 0], 1.0), M.rotation_about([1, 0], -1.0))
    assert np.allclose(a, np.eye(2)) and np.linalg.norm(t) > 0.1


@settings(max_examples=40, deadline=None)
@given(SEEDS)
def test_proposition1_triangle(seed):
    """Пропозиція 1: s_{p,2α} s_{q,2β} s_{r,2γ} = id."""
    rng = np.random.default_rng(seed)
    p, q, r = rng.normal(size=(3, 2))
    u, v = q - p, r - p
    if abs(u[0] * v[1] - u[1] * v[0]) < 1e-2:
        return
    a, t = M.proposition1_product(p, q, r)
    assert np.allclose(a, np.eye(2), atol=1e-8) and np.allclose(t, 0, atol=1e-8)


@pytest.mark.parametrize(
    ("name", "order", "flags"),
    [
        ("tetrahedron", 24, 24),
        ("cube", 48, 48),
        ("octahedron", 48, 48),
        ("dodecahedron", 120, 120),
        ("icosahedron", 120, 120),
    ],
)
def test_platonic_symmetry_orders(name, order, flags):
    """|Sym P| = число прапорів = (вершини)·(ребра з вершини)·2; Sym₊ — вдвічі менша."""
    v = M.platonic(name)
    g = M.symmetry_group(v)
    assert len(g) == order == M.flags_3d(v) == flags
    assert sum(np.linalg.det(a) > 0 for a in g) == order // 2


def test_sym_of_irregular_polytope_is_smaller_than_flags():
    """Контрприклад до означення 3: прямокутний паралелепіпед 1×2×3 — 48 прапорів, але
    |Sym| = 8 (лише відбиття в координатних площинах і їх добутки) — не правильний."""
    v = M.platonic("cube") * np.array([1.0, 2.0, 3.0])
    assert M.flags_3d(v) == 48 and len(M.symmetry_group(v)) == 8


def test_problem5_cube_elements():
    """Задача 5: 48 елементів групи куба за класами."""
    counts = M.cube_class_counts()
    expected = {
        ("rotation", 0): 1,
        ("rotation", 90): 6,
        ("rotation", 180): 3 + 6,
        ("rotation", 120): 8,
        ("rotoreflection", 0): 9,  # відбиття: 3 координатні + 6 діагональних площин
        ("rotoreflection", 180): 1,  # центральна симетрія
        ("rotoreflection", 90): 6,
        ("rotoreflection", 60): 8,
    }
    assert counts == expected and sum(counts.values()) == 48


@settings(max_examples=40, deadline=None)
@given(st.floats(0.1, 10), st.booleans(), st.booleans())
def test_problem6_o11(t, neg, swap):
    """Задача 6: O₁,₁ у координатах q = x₁x₂ — diag(t, 1/t) і antidiag(t, 1/t)."""
    t = -t if neg else t
    a = M.o11(t, swap)
    assert M.preserves_form(a, M.G_NULL)
    assert M.o11_decompose(a) == (pytest.approx(t), swap)


@settings(max_examples=40, deadline=None)
@given(SEEDS)
def test_problem6_every_element_has_this_form(seed):
    """Будь-яке A з Aᵀ G A = G для q = x₁² − x₂² після заміни y₁ = x₁ + x₂, y₂ = x₁ − x₂ має вигляд
    o11(t, swap)."""
    rng = np.random.default_rng(seed)
    phi = rng.normal()
    boost = np.array([[np.cosh(phi), np.sinh(phi)], [np.sinh(phi), np.cosh(phi)]])
    signs = np.diag(rng.choice([-1.0, 1.0], size=2))
    a = boost @ signs
    assert M.preserves_form(a, M.G_11)
    c = np.array([[1.0, 1.0], [1.0, -1.0]])  # y = C x
    b = c @ a @ np.linalg.inv(c)
    # q(x) = x1² − x2² = y1 y2
    assert M.preserves_form(b, M.G_NULL)
    t, swap = M.o11_decompose(b)
    assert np.allclose(b, M.o11(t, swap))


@settings(max_examples=40, deadline=None)
@given(SEEDS)
def test_problem7_sss_pseudo_euclidean(seed):
    """Задача 7: невироджені трикутники з рівними q(сторін) переводяться рухом
    псевдоевклідової площини."""
    rng = np.random.default_rng(seed)
    tri = rng.normal(size=(3, 2))
    phi = rng.normal()
    lin = np.array([[np.cosh(phi), np.sinh(phi)], [np.sinh(phi), np.cosh(phi)]]) @ np.diag(
        rng.choice([-1.0, 1.0], 2)
    )
    shift = rng.normal(size=2)
    tri2 = tri @ lin.T + shift
    assert np.allclose(M.q_sides(tri, M.G_11), M.q_sides(tri2, M.G_11))
    a, t = M.sss_motion(tri, tri2, M.G_11)
    assert M.preserves_form(a, M.G_11, tol=1e-6)
    assert np.allclose(M.apply(a, t, tri), tri2)


def test_problem7_needs_form_preservation():
    """Евклідово-рівні трикутники не обов'язково «рівні» для q = x₁² − x₂²: поворот на 45°."""
    tri = np.array([[0.0, 0], [1, 0], [0, 1]])
    tri2 = tri @ M.rot2(np.pi / 4).T
    assert not np.allclose(M.q_sides(tri, M.G_11), M.q_sides(tri2, M.G_11))


def test_task_axis_glide_reflection():
    """Задача 2 нотатки: A = diag(1, −1), t = (2, 3) — ковзне відбиття, вісь x₂ = 3/2, b = (2, 0)."""
    p, _u, b = M.motion_axis(np.diag([1.0, -1.0]), [2.0, 3.0])
    assert np.isclose(p[1], 1.5) and np.allclose(b, [2.0, 0.0])
    assert M.classify(np.diag([1.0, -1.0]), [2.0, 3.0]) == "glide reflection"


def test_task_center_half_turns():
    """Задача 3 нотатки: s_{(0,0),π/2} s_{(2,0),π/2} — центральна симетрія відносно (1, 1)."""
    a, t = M.compose(M.rotation_about([0, 0], np.pi / 2), M.rotation_about([2, 0], np.pi / 2))
    assert np.allclose(a, -np.eye(2))
    assert np.allclose(M.rotation_center(a, t), [1.0, 1.0])
    assert np.allclose(M.composition_center([0, 0], np.pi / 2, [2, 0], np.pi / 2), [1.0, 1.0])


def test_exercise3_skew_half_turns_give_screw():
    """Вправа 3: півоберти навколо мимобіжних Oz і {x = 1, z = 0} — гвинтовий рух."""
    r1 = (np.diag([-1.0, -1.0, 1.0]), np.zeros(3))
    r2 = (np.diag([-1.0, 1.0, -1.0]), np.array([2.0, 0.0, 0.0]))
    f = M.compose(r2, r1)
    assert M.classify(*f) == "screw motion"
    _, _, b = M.motion_axis(*f)
    assert np.isclose(np.linalg.norm(b), 2.0)


def test_exercise2_glide_needs_three_reflections():
    """Вправа 2: ковзне відбиття — рівно 3 відбиття (алгоритм задачі 2 дає 3, менше неможливо)."""
    mirrors = M.as_reflections(np.diag([1.0, -1.0]), np.array([1.0, 0.0]))
    assert len(mirrors) == 3
