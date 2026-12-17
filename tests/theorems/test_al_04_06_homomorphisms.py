"""Вінберг, гл. 4 §6 — гомоморфізми: властивості 1)–5), приклади 1–19, знак підстановки (задача 1),
теорема 1 про гомоморфізм і наслідок |G| = |Im f||Ker f|, четверна група Клейна, Sym △ ≅ S₃,
тетраедр ≅ S₄, обертання куба ≅ S₄, задачі 2–5; задачі нотатки: класи обертань куба, характери ℤₙ,
орієнтація, |GL₂(ℤ_p)|."""

from __future__ import annotations

import cmath
import itertools
import math
from collections import Counter

import numpy as np
from hypothesis import given, settings
from hypothesis import strategies as st

from mathkit.core import groups as G

S3 = G.symmetric_group(3)
S4 = G.symmetric_group(4)
FAST = settings(max_examples=40, deadline=None)


def _zn(n):
    return list(range(n)), lambda a, b: (a + b) % n


# ── властивості 1)–5) ─────────────────────────────────────────────────


def test_properties_on_sign_homomorphism():
    def mul_pm(a, b):
        return a * b

    assert G.is_homomorphism(G.sign, S4, G.mul, mul_pm)
    assert G.sign(G.identity(4)) == 1  # 1) f(e) = e
    assert all(G.sign(G.inv(p)) == G.sign(p) for p in S4)  # 2) f(a⁻¹) = f(a)⁻¹ у {±1}
    ker = G.kernel(G.sign, S4, 1)
    assert len(ker) == 12 and G.is_normal_op(ker, S4, G.mul, G.inv)  # 4) ядро нормальне
    for a, b in itertools.product(S4, S4):  # 5) f(a) = f(b) ⟺ a⁻¹b ∈ Ker
        assert (G.sign(a) == G.sign(b)) == (G.mul(G.inv(a), b) in set(ker))


def test_injective_iff_trivial_kernel():
    n = 12
    g, op = _zn(n)
    for k in range(n):

        def f(x, k=k):
            return (k * x) % n

        assert G.is_homomorphism(f, g, op, op)
        injective = len(G.hom_image(f, g)) == n
        assert injective == (G.kernel(f, g, 0) == [0])


def test_example2_power_map_and_nonabelian_failure():
    n = 5
    pts = [cmath.exp(2j * math.pi * k / 7) * 1.3 for k in range(7)]
    for a, b in itertools.product(pts, pts):
        assert abs((a * b) ** n - a**n * b**n) < 1e-9
    roots = [cmath.exp(2j * math.pi * k / n) for k in range(n)]
    assert all(abs(z**n - 1) < 1e-9 for z in roots)  # ядро x ↦ xⁿ на ℂ* — Cₙ

    def sq(p):
        return G.mul(p, p)

    assert not G.is_homomorphism(sq, S3, G.mul, G.mul)  # для неабелевої — ні


def test_examples3_5_exp_cos_det():
    rng = np.random.default_rng(0)
    for _ in range(20):
        x, y = rng.normal(size=2)
        assert np.isclose(np.exp(x + y), np.exp(x) * np.exp(y))
        assert np.isclose(cmath.exp(1j * (x + y)), cmath.exp(1j * x) * cmath.exp(1j * y))
        a, b = rng.normal(size=(2, 3, 3))
        assert np.isclose(np.linalg.det(a @ b), np.linalg.det(a) * np.linalg.det(b))
    assert abs(cmath.exp(2j * math.pi) - 1) < 1e-12  # ядро x ↦ e^{ix} — 2πℤ


# ── знак підстановки ────────────────────────────────────────────────


def test_problem1_sign_of_cycle_and_formula():
    for n in range(2, 7):
        for p in G.symmetric_group(n):
            assert G.sign_by_cycles(p) == G.sign(p)
        for length in range(2, n + 1):
            cyc = G.cycle_perm(n, list(range(length)))
            assert G.sign(cyc) == (-1) ** (length - 1)


def test_example6_sign_is_hom_and_an_half():
    for n in range(2, 7):
        sn = G.symmetric_group(n)
        an = G.kernel(G.sign, sn, 1)
        assert len(an) * 2 == math.factorial(n)  # приклад 12: |Aₙ| = n!/2
    rng = np.random.default_rng(1)
    s7 = G.symmetric_group(7)
    for _ in range(200):
        a, b = (s7[i] for i in rng.integers(len(s7), size=2))
        assert G.sign(G.mul(a, b)) == G.sign(a) * G.sign(b)


# ── теорема 1 ───────────────────────────────────────────────────────


@FAST
@given(st.integers(2, 30), st.integers(1, 30))
def test_theorem1_zn_to_zm(n, m):
    # гомоморфізми ℤₙ → ℤₘ: x ↦ kx, де m | kn
    g, op_n = _zn(n)
    _, op_m = _zn(m)
    for k in range(m):
        if (k * n) % m:
            continue

        def f(x, k=k):
            return (k * x) % m

        assert G.is_homomorphism(f, g, op_n, op_m)
        phi = G.first_iso_map(f, g, op_n, 0)
        assert len(phi) == len(G.hom_image(f, g))
        assert n == len(G.hom_image(f, g)) * len(G.kernel(f, g, 0))  # наслідок


def test_theorem1_sign_and_s4_to_s3():
    phi = G.first_iso_map(G.s4_to_s3, S4, G.mul, G.identity(3))
    assert len(phi) == 6  # Im = S₃
    assert all(len(c) == 4 for c in phi.values())


def test_hom_count_zm_zn_is_gcd():
    for m, n in itertools.product(range(1, 13), range(1, 13)):
        g, op_m = _zn(m)
        _, op_n = _zn(n)
        homs = {
            tuple((k * x) % n for x in g)
            for k in range(n)
            if G.is_homomorphism(lambda x, k=k, n=n: (k * x) % n, g, op_m, op_n)
        }
        assert len(homs) == math.gcd(m, n)


# ── приклади 7–15 ───────────────────────────────────────────────────


def test_examples7_10_complex_quotients():
    rng = np.random.default_rng(2)
    for _ in range(30):
        z, w = (complex(*rng.normal(size=2)) for _ in range(2))
        assert np.isclose((z + w).imag, z.imag + w.imag)  # Im: ℂ → ℝ
        assert np.isclose(abs(z * w), abs(z) * abs(w))  # |·|: ℂ* → ℝ₊*
        assert np.isclose((z * w) / abs(z * w), (z / abs(z)) * (w / abs(w)))  # ℂ* → 𝕋
        x = rng.normal()
        assert np.isclose(cmath.exp(2j * math.pi * (x + 3)), cmath.exp(2j * math.pi * x))  # Ker = ℤ


def test_example13_differential_is_hom():
    rng = np.random.default_rng(3)
    for _ in range(20):
        a1, a2 = rng.normal(size=(2, 2, 2))
        b1, b2 = rng.normal(size=(2, 2))

        def compose(f, g):
            (a, b), (c, d) = f, g
            return (a @ c, a @ d + b)

        a, _ = compose((a1, b1), (a2, b2))
        assert np.allclose(a, a1 @ a2)  # d(fg) = df·dg


def test_example14_triangle_symmetries_s3():
    # D₃ як підстановки вершин: ін'єктивний гомоморфізм у S₃, образ — уся S₃
    d3 = G.dihedral(3)
    assert set(d3) == set(S3)


def test_tetrahedron_is_s4():
    t = G.tetrahedron_group()
    assert len(t) == 24
    verts = sorted(G.TETRAHEDRON)

    def to_perm(m):
        return tuple(verts.index(tuple(int(x) for x in m @ np.array(v))) for v in verts)

    perms = {to_perm(m) for m in t}
    assert perms == set(S4)


def test_example15_klein_kernel():
    assert G.is_homomorphism(G.s4_to_s3, S4, G.mul, G.mul)
    assert set(G.hom_image(G.s4_to_s3, S4)) == set(S3)
    ker = G.kernel(G.s4_to_s3, S4, G.identity(3))
    assert set(ker) == set(G.KLEIN_V4)
    assert G.is_normal_op(ker, S4, G.mul, G.inv)
    assert all(G.mul(a, a) == G.identity(4) for a in ker)  # V₄ ≅ ℤ₂ × ℤ₂, не циклічна
    assert G.s4_to_s3((0, 2, 1, 3)) == (1, 0, 2)  # (23) міняє перші два многочлени


# ── задачі 2–5 ──────────────────────────────────────────────────────


def test_problem2_cstar_mod_cn():
    # z ↦ zⁿ: ℂ* → ℂ* сюр'єктивний з ядром Cₙ ⇒ ℂ*/Cₙ ≅ ℂ*
    n = 6
    rng = np.random.default_rng(4)
    for _ in range(20):
        w = complex(*rng.normal(size=2))
        z = w ** (1 / n)
        assert np.isclose(z**n, w)


def test_problem3_gl2_sl2_orders():
    for p in (2, 3, 5):
        gl = G.gl2_mod(p)
        assert len(gl) == G.gl2_order(p)
        sl = [m for m in gl if (m[0] * m[3] - m[1] * m[2]) % p == 1]
        assert len(sl) == G.sl2_order(p) == p * (p * p - 1)


def test_problem5_sl2_z2_is_s3():
    gl = G.gl2_mod(2)
    assert len(gl) == 6
    vecs = [(1, 0), (0, 1), (1, 1)]

    def to_perm(m):
        return tuple(vecs.index(G.act_mat2_on_vector(m, v, 2)) for v in vecs)

    assert {to_perm(m) for m in gl} == set(S3)
    assert G.is_homomorphism(to_perm, gl, lambda x, y: G.mat2_mul_mod(x, y, 2), G.mul)


def test_problem4_d4_is_sym_of_polynomial():
    stab = set(G.poly_stabilizer({(1, 1, 0, 0): 1, (0, 0, 1, 1): 1}, 4))
    # D₄ — симетрії квадрата з вершинами 0, 2, 1, 3 по колу (пари {0,1}, {2,3} — діагоналі)
    order = [0, 2, 1, 3]
    sq = G.dihedral(4)
    relabel = {tuple(order[p[order.index(i)]] for i in range(4)) for p in sq}
    assert stab == relabel


# ── приклади 16–19: орієнтація і обертання куба ─────────────────────────


def test_examples16_18_orientation():
    rng = np.random.default_rng(5)
    for _ in range(30):
        a, b = rng.normal(size=(2, 3, 3))
        assert G.orientation(a @ b) == G.orientation(a, b)
    c = G.cube_group()
    plus = [m for m in c if G.orientation(m) == 1]
    assert (
        len(plus) == 24
        and G.index([G.matrix_key(m) for m in c], [G.matrix_key(m) for m in plus]) == 2
    )


def test_example19_cube_rotations_s4():
    rot = G.cube_group(True)
    perms = [G.diagonal_perm(m) for m in rot]
    assert set(perms) == set(S4) and len(set(perms)) == 24
    keys = {G.matrix_key(m): m for m in rot}
    for a, b in itertools.product(rot[:8], rot):
        prod = keys[G.matrix_key(a @ b)]
        assert G.diagonal_perm(prod) == G.mul(G.diagonal_perm(a), G.diagonal_perm(b))


def test_task1_rotation_classes_match_cycle_types():
    rot = G.cube_group(True)
    pairs = Counter()
    for m in rot:
        lens = [len(c) for c in G.perm_cycles(G.diagonal_perm(m)) if len(c) > 1]
        cyc = tuple(sorted(lens + [1] * (4 - sum(lens)), reverse=True))
        pairs[(G.rotation_axis_type(m), cyc)] += 1
    assert pairs == {
        ("id", (1, 1, 1, 1)): 1,
        ("face90", (4,)): 6,
        ("face180", (2, 2)): 3,
        ("vertex120", (3, 1)): 8,
        ("edge180", (2, 1, 1)): 6,
    }


def test_task2_characters_kernel_image():
    n = 12
    for k in range(n):
        chi = G.zn_characters(n, k)
        ker = [x for x in range(n) if abs(chi[x] - 1) < 1e-9]
        img = {complex(round(z.real, 9), round(z.imag, 9)) for z in chi}
        assert len(ker) == math.gcd(k, n) and len(img) == n // math.gcd(k, n)
        assert len(ker) * len(img) == n
        for x, y in itertools.product(range(n), range(n)):
            assert abs(chi[(x + y) % n] - chi[x] * chi[y]) < 1e-9
    # ортогональність характерів — основа ДПФ
    m = np.array([G.zn_characters(n, k) for k in range(n)])
    assert np.allclose(m @ m.conj().T, n * np.eye(n))


def test_task3_mirror_detection():
    rot = np.array([[0, -1, 0], [1, 0, 0], [0, 0, 1]], dtype=float)
    mirror = np.diag([1.0, -1.0, 1.0])
    scale = np.diag([2.0, 0.5, 3.0])
    assert G.orientation(rot, scale, rot) == 1
    assert G.orientation(rot, mirror, scale) == -1
    assert G.orientation(mirror, rot, mirror) == 1
    tri = np.array([[0, 0, 0], [1, 0, 0], [0, 1, 0]], dtype=float)
    normal = np.cross(tri[1] - tri[0], tri[2] - tri[0])
    t = rot @ mirror
    nt = np.cross(t @ tri[1] - t @ tri[0], t @ tri[2] - t @ tri[0])
    assert np.dot(nt, t @ normal) < 0  # дзеркало перевертає обхід граней
