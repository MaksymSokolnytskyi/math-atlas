"""Вінберг, гл. 4 §2 — групи в геометрії й фізиці.

Висновки — hypothesis на GAₙ, рухах, групах Галілея й Лоренца; умови — контрприклади
(множини перетворень, що не є групами; вироджені трикутники; нетранзитивні групи).
"""

from __future__ import annotations

import itertools
import math

import numpy as np
from hypothesis import assume, given, settings
from hypothesis import strategies as st

from mathkit.core import affine as A
from mathkit.core import groups as G

reals = st.floats(-5, 5, allow_nan=False)
angles = st.floats(-10, 10, allow_nan=False)
rapid = st.floats(-3, 3, allow_nan=False)
vec2 = st.tuples(reals, reals).map(np.array)
vec3 = st.tuples(reals, reals, reals).map(np.array)
mat2 = st.tuples(reals, reals, reals, reals).map(lambda t: np.array(t).reshape(2, 2))


def rot3(a: float, b: float) -> np.ndarray:
    """Елемент O₃: поворот навколо z на a, потім навколо x на b."""
    rz = np.array([[math.cos(a), -math.sin(a), 0], [math.sin(a), math.cos(a), 0], [0, 0, 1]])
    rx = np.array([[1, 0, 0], [0, math.cos(b), -math.sin(b)], [0, math.sin(b), math.cos(b)]])
    return rx @ rz


# ── рівність фігур: група ⇒ еквівалентність; кожна аксіома групи потрібна ─────


def test_group_gives_equivalence():
    for s in (
        G.dihedral(4),
        G.symmetric_group(4),
        [G.identity(4)],
        G.generate([(1, 2, 3, 0)], G.mul, G.identity(4)),
    ):
        ax = G.relation_axioms(G.figure_relation(s, 4), 4)
        assert all(ax.values()), ax


def test_each_group_axiom_is_needed():
    # без id: S = {(01)} — фігура {0} не рівна сама собі
    ax = G.relation_axioms(G.figure_relation([(1, 0, 2)], 3), 3)
    assert not ax["reflexive"]
    # без обернених: S = {id, c}, c — 3-цикл; {0} ~ {1}, але не навпаки
    ax = G.relation_axioms(G.figure_relation([(0, 1, 2), (1, 2, 0)], 3), 3)
    assert ax["reflexive"] and not ax["symmetric"]
    # без замкненості: S = {id, (01), (12)}; {0} ~ {1} ~ {2}, але {0} ≁ {2}
    ax = G.relation_axioms(G.figure_relation([(0, 1, 2), (1, 0, 2), (0, 2, 1)], 3), 3)
    assert ax["reflexive"] and ax["symmetric"] and not ax["transitive"]


def test_equivalence_does_not_force_group():
    # «в точності відповідають» — лише евристика: S₃ \ {id} не група, а відношення те саме
    s = [p for p in G.symmetric_group(3) if p != G.identity(3)]
    assert G.identity(3) not in s  # не група: немає одиниці
    assert G.figure_relation(s, 3) == G.figure_relation(G.symmetric_group(3), 3)
    assert all(G.relation_axioms(G.figure_relation(s, 3), 3).values())


def test_subgroup_equivalence_is_finer():
    # H ⊂ G ⇒ рівні щодо H рівні й щодо G (наслідок пропозиції 2)
    # на квадраті повороти й D₄ дають ті самі класи; на шестикутнику — вже ні:
    # {0,1,3} і дзеркальна {0,3,5} рівні щодо D₆, але не щодо поворотів (хіральність)
    rot6 = G.generate([(1, 2, 3, 4, 5, 0)], G.mul, G.identity(6))
    rh, rg = G.figure_relation(rot6, 6), G.figure_relation(G.dihedral(6), 6)
    assert rh <= rg and rh != rg
    chiral = (frozenset({0, 1, 3}), frozenset({0, 3, 5}))
    assert chiral in rg and chiral not in rh


# ── транзитивність ────────────────────────────────────────────────────────────


@given(vec2, vec2)
def test_translations_transitive(x, y):
    assert np.allclose(A.apply_hom(A.translation_hom(y - x), [x])[0], y)


def test_transitivity_examples():
    assert G.is_transitive(G.dihedral(5), 5)
    cyc = G.generate([(1, 2, 3, 0)], G.mul, G.identity(4))
    assert G.is_transitive(cyc, 4)
    # нетранзитивна: орбіти групи {id, (01)} на {0,1,2}
    assert not G.is_transitive([(0, 1, 2), (1, 0, 2)], 3)
    assert G.orbits([(0, 1, 2), (1, 0, 2)], 3) == [frozenset({0, 1}), frozenset({2})]


@given(vec2, angles)
def test_linear_groups_not_transitive(x, t):
    # GLₙ лишає 0 на місці; O₂ зберігає |x| — орбіти O₂ є колами
    r = G.o2(t)
    assert np.allclose(r @ np.zeros(2), 0)
    assert math.isclose(np.linalg.norm(r @ x), np.linalg.norm(x), abs_tol=1e-9)


@given(vec2)
def test_sl2_transitive_off_zero(x):
    assume(np.linalg.norm(x) > 1e-3)
    # g e₁ = x, det g = 1: другий стовпець — x⊥/|x|²
    g = np.column_stack([x, np.array([-x[1], x[0]]) / (x @ x)])
    assert math.isclose(np.linalg.det(g), 1, abs_tol=1e-9)
    assert np.allclose(g @ [1, 0], x)


# ── формула (5), пропозиція 1, повна афінна група ─────────────────────────────


@given(mat2, vec2)
def test_conjugation_formula5(phi, a):
    assume(abs(np.linalg.det(phi)) > 1e-2)
    f = A.affine_hom(phi, [0, 0])
    lhs = f @ A.translation_hom(a) @ np.linalg.inv(f)
    assert np.allclose(lhs, A.translation_hom(phi @ a), atol=1e-6)


@given(mat2, vec2, mat2, vec2)
def test_prop1_product_and_inverse(phi, a, psi, b):
    assume(abs(np.linalg.det(phi)) > 1e-2 and abs(np.linalg.det(psi)) > 1e-2)
    f, g = A.affine_hom(phi, a), A.affine_hom(psi, b)
    # (t_a φ)(t_b ψ) = t_{a+φ(b)} φψ
    assert np.allclose(f @ g, A.affine_hom(phi @ psi, a + phi @ b), atol=1e-6)
    # (t_a φ)⁻¹ = t_{−φ⁻¹(a)} φ⁻¹
    pinv = np.linalg.inv(phi)
    assert np.allclose(np.linalg.inv(f), A.affine_hom(pinv, -pinv @ a), atol=1e-6)
    # розклад f = t_a φ єдиний
    lin, sh = A.affine_split(f)
    assert np.allclose(lin, phi) and np.allclose(sh, a)


@given(angles, st.sampled_from([1, -1]), vec2, angles, st.sampled_from([1, -1]), vec2)
def test_trans_times_subgroup_closed(t1, d1, a, t2, d2, b):
    # G = O₂: добуток і обернений знову мають лінійну частину з O₂
    f, g = A.affine_hom(G.o2(t1, d1), a), A.affine_hom(G.o2(t2, d2), b)
    assert G.is_orthogonal(A.affine_split(f @ g)[0])
    assert G.is_orthogonal(A.affine_split(np.linalg.inv(f))[0], tol=1e-6)


def test_trans_product_needs_subgroup():
    # контрприклад до умови «G — підгрупа»: G = {E, 2E} не група, і Trans·G не замкнена
    f = A.affine_hom(2 * np.eye(2), [0, 0])
    lin, _ = A.affine_split(f @ f)
    assert np.allclose(lin, 4 * np.eye(2))


# ── пропозиція 2: рухи = Trans(ℝ²)·O₂ ─────────────────────────────────────────


@given(angles, st.sampled_from([1, -1]), vec2)
@settings(max_examples=50)
def test_prop2_motion_decomposition(t, d, a):
    # «чорна скринька» f — рух; a = f(o), φ = t_a⁻¹ f — ортогональне лінійне
    def f(x):
        return G.o2(t, d) @ np.asarray(x) + a

    a_rec = f(np.zeros(2))
    phi = np.column_stack([f(e) - a_rec for e in np.eye(2)])
    assert G.is_orthogonal(phi)
    rng = np.random.default_rng(0)
    for x in rng.normal(size=(10, 2)):
        assert np.allclose(f(x), phi @ x + a_rec)


@given(st.floats(0.1, 5), vec2, vec2, vec2)
def test_homothety_is_affine_not_motion(k, c, p, q):
    assume(abs(k - 1) > 1e-3 and np.linalg.norm(p - q) > 1e-3)
    h = A.affine_hom(k * np.eye(2), c)
    pp, qq = A.apply_hom(h, [p, q])
    assert not math.isclose(np.linalg.norm(pp - qq), np.linalg.norm(p - q), rel_tol=1e-6)
    # але в афінній геометрії всі кола рівні: x ↦ r x + c переводить одиничне коло в коло (c, r)
    s = np.linspace(0, 2 * np.pi, 13)
    circ = np.column_stack([np.cos(s), np.sin(s)])
    img = A.apply_hom(h, circ)
    assert np.allclose(np.linalg.norm(img - c, axis=1), k)


# ── задачі 1–2 Вінберга ──────────────────────────────────────────────────────


@given(st.lists(vec2, min_size=3, max_size=3))
def test_problem1_all_triangles_affinely_equal(tri):
    assume(abs(A.signed_area(*tri)) > 1e-2)
    std = [(0, 0), (1, 0), (0, 1)]
    f = A.affine_through(std, tri)
    assert np.allclose(A.apply_hom(f, std), tri, atol=1e-8)
    assert abs(np.linalg.det(A.affine_split(f)[0])) > 0  # f справді в GA₂


def test_problem1_degenerate_counterexample():
    # вироджений «трикутник» не рівний невиродженому: лінійна частина мала б det = 0
    flat = [(0, 0), (1, 1), (2, 2)]
    std = [(0, 0), (1, 0), (0, 1)]
    f_flat = np.column_stack([np.subtract(flat[1], flat[0]), np.subtract(flat[2], flat[0])])
    assert np.linalg.det(f_flat) == 0
    try:
        A.affine_through(flat, std)
    except ValueError:
        pass
    else:
        raise AssertionError("вироджена трійка не задає афінного перетворення")


@given(mat2, vec2, vec2, vec2, st.floats(-3, 3, allow_nan=False))
def test_problem2_division_ratio(phi, sh, p, q, lam):
    assume(abs(np.linalg.det(phi)) > 1e-2 and np.linalg.norm(p - q) > 1e-2)
    assume(abs(lam + 1) > 1e-2)
    # c ділить pq у відношенні λ: c − p = λ(q − c)  ⟺  c = (p + λq)/(1 + λ)
    c = (p + lam * q) / (1 + lam)
    f = A.affine_hom(phi, sh)
    fp, fq, fc = A.apply_hom(f, [p, q, c])
    assert math.isclose(A.division_ratio(fp, fq, fc), lam, rel_tol=1e-6, abs_tol=1e-6)


def test_affine_does_not_preserve_lengths_or_angles():
    # розтяг уздовж x: довжини непаралельних відрізків змінюються по-різному, кут теж
    f = A.affine_hom(np.diag([3.0, 1.0]), [0, 0])
    o, e1, e2, d = A.apply_hom(f, [(0, 0), (1, 0), (0, 1), (1, 1)])
    assert math.isclose(np.linalg.norm(e1 - o) / np.linalg.norm(e2 - o), 3)
    cos = (e1 - o) @ (d - o) / (np.linalg.norm(e1 - o) * np.linalg.norm(d - o))
    assert not math.isclose(cos, math.cos(math.pi / 4))


@given(mat2, vec2, st.lists(vec2, min_size=6, max_size=6))
def test_area_ratio_invariant(phi, sh, pts):
    assume(abs(np.linalg.det(phi)) > 1e-2)
    s1, s2 = A.signed_area(*pts[:3]), A.signed_area(*pts[3:])
    assume(abs(s2) > 1e-2)
    img = A.apply_hom(A.affine_hom(phi, sh), pts)
    t1, t2 = A.signed_area(*img[:3]), A.signed_area(*img[3:])
    assert math.isclose(t1, np.linalg.det(phi) * s1, rel_tol=1e-6, abs_tol=1e-6)
    assert math.isclose(t1 / t2, s1 / s2, rel_tol=1e-5, abs_tol=1e-6)


# ── група Галілея ────────────────────────────────────────────────────────────


@given(vec3, vec3, angles, angles)
def test_galilei_h_o3_is_group(v, w, a, b):
    r = rot3(a, b)
    # R B_v R⁻¹ = B_{Rv}: O₃ нормалізує H, тож H·O₃ — підгрупа GL₄
    lhs = A.spatial(r) @ A.galilean_boost(v) @ A.spatial(r.T)
    assert np.allclose(lhs, A.galilean_boost(r @ v))
    assert np.allclose(A.galilean_boost(v) @ A.galilean_boost(w), A.galilean_boost(v + w))


@given(
    vec3,
    angles,
    angles,
    st.tuples(reals, reals, reals, reals),
    st.lists(vec3, min_size=2, max_size=2),
    reals,
    reals,
)
@settings(max_examples=60)
def test_galilei_invariants(v, a, b, shift, xs, t1, t2):
    g = A.affine_hom(A.galilean_boost(v) @ A.spatial(rot3(a, b)), shift)
    e1, e2 = np.append(xs[0], t1), np.append(xs[1], t2)
    f1, f2 = A.apply_hom(g, [e1, e2])
    # час абсолютний: різниця часів однакова в усіх інерціальних системах
    assert math.isclose(f2[3] - f1[3], t2 - t1, abs_tol=1e-9)
    # відстань між одночасними подіями інваріантна
    e2s = np.append(xs[1], t1)
    f2s = A.apply_hom(g, [e2s])[0]
    assert math.isclose(
        np.linalg.norm(f2s[:3] - f1[:3]), np.linalg.norm(xs[1] - xs[0]), abs_tol=1e-8
    )


def test_galilei_distance_of_nonsimultaneous_not_invariant():
    # одна й та сама точка простору в різні моменти — «та сама точка» лише в одній системі
    e1, e2 = np.array([0, 0, 0, 0.0]), np.array([0, 0, 0, 1.0])
    f1, f2 = A.galilean_boost([1, 0, 0]) @ e1, A.galilean_boost([1, 0, 0]) @ e2
    assert np.linalg.norm(f2[:3] - f1[:3]) == 1


# ── група Пуанкаре ───────────────────────────────────────────────────────────


@given(rapid, st.tuples(reals, reals, reals, reals).map(np.array))
def test_lorentz_preserves_interval(a, e):
    lz = A.lorentz_z(a)
    assert A.is_lorentz(lz)
    assert math.isclose(A.interval(lz @ e), A.interval(e), rel_tol=1e-9, abs_tol=1e-6)


@given(rapid, rapid)
def test_lorentz_rapidities_add(a, b):
    assert np.allclose(A.lorentz_z(a) @ A.lorentz_z(b), A.lorentz_z(a + b), rtol=1e-9, atol=1e-6)
    u, v = math.tanh(a), math.tanh(b)
    assert math.isclose(A.add_velocities(u, v), math.tanh(a + b), abs_tol=1e-12)
    assert abs(A.add_velocities(u, v)) < 1


@given(angles, angles)
def test_o3_inside_o31(a, b):
    assert A.is_lorentz(A.spatial(rot3(a, b)))


def test_lorentz_time_not_absolute():
    # одночасні в одній системі події (t = 0, z = 0 і z = 1) у іншій неодночасні
    lz = A.lorentz_z(0.5)
    f1, f2 = lz @ [0, 0, 0, 0], lz @ [0, 0, 1, 0]
    assert not math.isclose(f1[3], f2[3])
    # галілеєве перетворення — не з O₃,₁: інтервал не зберігається
    assert not A.is_lorentz(A.galilean_boost([0, 0, 0.5]))


def test_galilean_limit():
    # у системі одиниць зі швидкістю світла c: z' = γ(z + vt), t' = γ(t + vz/c²) → (z + vt, t)
    v, z, t = 3.0, 2.0, 5.0
    errs = []
    for c in (1e2, 1e4, 1e6):
        gam = 1 / math.sqrt(1 - (v / c) ** 2)
        zp, tp = gam * (z + v * t), gam * (t + v * z / c**2)
        errs.append(abs(zp - (z + v * t)) + abs(tp - t))
    assert errs[0] > errs[1] > errs[2] and errs[2] < 1e-9


# ── задачі нотатки ────────────────────────────────────────────────────────────


@given(st.lists(vec2, min_size=3, max_size=3))
def test_task1_centroid_is_affine(tri):
    # медіани перетинаються в одній точці: досить перевірити для одного трикутника,
    # бо f переводить середини в середини, а центроїд — у центроїд
    assume(abs(A.signed_area(*tri)) > 1e-2)
    std = np.array([(0, 0), (1, 0), (0, 1)], dtype=float)
    f = A.affine_through(std, tri)
    assert np.allclose(A.apply_hom(f, [std.mean(axis=0)])[0], np.mean(tri, axis=0))
    mids = (std + np.roll(std, -1, axis=0)) / 2
    assert np.allclose(A.apply_hom(f, mids), (np.array(tri) + np.roll(tri, -1, axis=0)) / 2)


def test_task2_velocity_addition_numbers():
    assert math.isclose(A.add_velocities(0.6, 0.6), 15 / 17)
    assert math.isclose(A.add_velocities(0.9, 0.9), 1.8 / 1.81)
    # подія (z, t) = (3, 5) у системі з швидкостю th a = 0.6: ch a = 1.25, sh a = 0.75
    a = math.atanh(0.6)
    e = A.lorentz_z(a) @ [0, 0, 3, 5]
    assert np.allclose(e[2:], [3 * 1.25 + 5 * 0.75, 3 * 0.75 + 5 * 1.25])
    assert math.isclose(A.interval(e), 9 - 25)


def test_task3_max_triangle_in_ellipse():
    # максимальна площа вписаного в еліпс x²/a² + y²/b² = 1 трикутника — 3√3/4 · ab
    a, b = 3.0, 1.5
    best = 0.0
    grid = np.linspace(0, 2 * np.pi, 121)
    for s1, s2 in itertools.product(grid, grid):
        pts = [(a, 0.0), (a * np.cos(s1), b * np.sin(s1)), (a * np.cos(s2), b * np.sin(s2))]
        best = max(best, abs(A.signed_area(*pts)))
    assert math.isclose(best, 3 * math.sqrt(3) / 4 * a * b, rel_tol=1e-3)
    # екстремум — образ правильного трикутника при diag(a, b)
    eq = [(math.cos(2 * math.pi * k / 3), math.sin(2 * math.pi * k / 3)) for k in range(3)]
    img = A.apply_hom(A.affine_hom(np.diag([a, b]), [0, 0]), eq)
    assert math.isclose(abs(A.signed_area(*img)), 3 * math.sqrt(3) / 4 * a * b)
