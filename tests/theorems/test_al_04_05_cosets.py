"""Вінберг, гл. 4 §5 — розбиття на суміжні класи: (13)–(14), приклади 1–16, теорема Лагранжа й
наслідки, Ферма — Ейлер, орбіти й стабілізатори (теорема 2, (15), задачі 1–2), нормальні
підгрупи (16)–(17), теорема 3, фактогрупи, задачі 3–5; лема Бернсайда, RSA, код Геммінга."""

from __future__ import annotations

import cmath
import itertools
import math
from collections import Counter

import numpy as np
from hypothesis import given, settings
from hypothesis import strategies as st

from mathkit.core import groups as G
from mathkit.core import mvpoly as MV

S3 = G.symmetric_group(3)
S4 = G.symmetric_group(4)
FAST = settings(max_examples=40, deadline=None)


def _zn(n):
    return list(range(n)), lambda a, b: (a + b) % n, lambda a: (-a) % n


# ── (13)–(14): суміжні класи ────────────────────────────────────────────


def test_congruence_is_equivalence_and_cosets_partition():
    h = [p for p in S4 if p[3] == 3]  # стабілізатор 3 (приклад 5)
    for side in ("left", "right"):
        cl = G.cosets(S4, h, G.mul, side)
        assert sum(len(c) for c in cl) == 24 and len(set().union(*cl)) == 24
        assert all(len(c) == len(h) for c in cl)


def test_inverse_maps_left_to_right_cosets():
    h = [G.identity(3), (1, 0, 2)]
    left = G.cosets(S3, h, G.mul, "left")
    right = set(G.cosets(S3, h, G.mul, "right"))
    for c in left:
        assert frozenset(G.inv(x) for x in c) in right  # (gH)⁻¹ = Hg⁻¹


def test_example5_left_and_right_cosets_of_stabilizer():
    n = 4
    h = [p for p in S4 if p[n - 1] == n - 1]
    left = G.cosets(S4, h, G.mul, "left")
    right = G.cosets(S4, h, G.mul, "right")
    # ліві класи: σ(n) = k; праві: σ⁻¹(n) = k, тобто σ(k) = n
    assert {frozenset(p for p in S4 if p[n - 1] == k) for k in range(n)} == set(left)
    assert {frozenset(p for p in S4 if p[k] == n - 1) for k in range(n)} == set(right)
    assert set(left) & set(right) == {frozenset(h)}  # спільний лише клас H (n > 2)


def test_examples1_3_complex_plane_cosets():
    # C/R: z ~ w ⟺ Im z = Im w; C*/R₊: arg; C*/T: |z|
    rng = np.random.default_rng(0)
    for _ in range(20):
        z = complex(*rng.normal(size=2))
        t = rng.uniform(0.1, 5)
        assert abs((z + t).imag - z.imag) < 1e-12
        assert abs(cmath.phase(z * t) - cmath.phase(z)) < 1e-12
        u = cmath.exp(1j * rng.uniform(0, 6))
        assert abs(abs(z * u) - abs(z)) < 1e-12


def test_example4_gl_sl_cosets_left_equal_right():
    g = [m for m in G.gl2_mod(3)]
    h = [m for m in g if (m[0] * m[3] - m[1] * m[2]) % 3 == 1]

    def op(x, y):
        return G.mat2_mul_mod(x, y, 3)

    assert set(G.cosets(g, h, op, "left")) == set(G.cosets(g, h, op, "right"))
    assert G.index(g, h) == 2  # |K*| = 2


# ── теорема Лагранжа і наслідки ────────────────────────────────────


@FAST
@given(st.integers(2, 60))
def test_lagrange_in_zn(n):
    g, _op, _ = _zn(n)
    for _d, h in G.zmod_subgroups(n).items():
        assert n == G.index(g, h) * len(h)
        assert n % len(h) == 0


def test_lagrange_s4_all_subgroups_of_generated_type():
    orders = set()
    for a, b in itertools.combinations(S4, 2):
        h = G.generate([a, b], G.mul, G.identity(4))
        orders.add(len(h))
        assert 24 % len(h) == 0
    assert orders <= {1, 2, 3, 4, 6, 8, 12, 24}


def test_lagrange_converse_fails_a4():
    a4 = [p for p in S4 if G.sign(p) == 1]
    found6 = False
    for gens in itertools.combinations(a4, 2):
        if len(G.generate(gens, G.mul, G.identity(4))) == 6:
            found6 = True
    assert not found6  # 6 | 12, але підгрупи порядку 6 в A₄ немає


def test_corollaries_order_divides_and_prime_cyclic():
    for p in S4:
        assert 24 % G.perm_order(p) == 0
        assert G.power(p, 24, G.mul, G.identity(4), G.inv) == G.identity(4)  # наслідок 4
    for p in (5, 7, 11):  # наслідок 3: ℤ_p циклічна, кожен a ≠ 0 твірний
        assert all(G.add_order(a, p) == p for a in range(1, p))


@FAST
@given(st.integers(2, 400), st.integers(1, 10**6))
def test_euler_theorem(n, a):
    if math.gcd(a, n) == 1:
        assert pow(a, G.euler_phi(n), n) == 1
        assert G.euler_phi(n) % G.mult_order(a, n) == 0


def test_example6_numbers():
    assert G.euler_phi(125) == 100 and pow(2, 100, 125) == 1
    assert all(pow(a, 12, 13) == 1 for a in range(1, 13))


def test_fermat_test_fooled_by_carmichael():
    n = 561  # 3·11·17
    assert all(pow(a, n - 1, n) == 1 for a in range(2, n) if math.gcd(a, n) == 1)
    assert G.euler_phi(n) != n - 1


# ── орбіти й стабілізатори ──────────────────────────────────────────


def test_theorem2_orbit_bijection_with_cosets():
    x = 2
    stab = G.stabilizer(x, S4, G.act_perm)
    cl = G.cosets(S4, stab, G.mul, "left")
    images = {frozenset(G.act_perm(g, x) for g in c) for c in cl}
    assert all(len(im) == 1 for im in images)  # клас gGₓ переводить x в одну точку
    assert len(images) == len(G.orbit(x, S4, G.act_perm)) == 4


def test_orbit_stabilizer_formula15_dihedral():
    for n in range(3, 9):
        dn = sorted(G.dihedral(n))
        for x in range(n):
            assert len(G.orbit(x, dn, G.act_perm)) * len(G.stabilizer(x, dn, G.act_perm)) == 2 * n


def test_problem1_conjugate_stabilizers():
    for g in S4:
        for x in range(4):
            gx = G.act_perm(g, x)
            lhs = set(G.stabilizer(gx, S4, G.act_perm))
            rhs = {G.mul(G.mul(g, s), G.inv(g)) for s in G.stabilizer(x, S4, G.act_perm)}
            assert lhs == rhs


def test_example10_problem2_cube_three_ways():
    c = G.cube_group()
    assert len(c) == 48 and len(G.cube_group(True)) == 24
    expected = {"vertices": (8, 6), "edges": (12, 4), "faces": (6, 8)}
    for kind, cells in G.cube_cells().items():
        o = G.orbit(cells[0], c, G.act_matrix_on_cell)
        s = G.stabilizer(cells[0], c, G.act_matrix_on_cell)
        assert (len(o), len(s)) == expected[kind]
        assert len(o) * len(s) == 48


def test_example10_vertex_edge_stabilizer_chain():
    c = G.cube_group()
    v = frozenset([(1, 1, 1)])
    gv = [m for m in c if G.act_matrix_on_cell(m, v) == v]
    e = frozenset([(1, 1, 1), (1, 1, -1)])
    orbit_e = G.orbit(e, gv, G.act_matrix_on_cell)
    gve = [m for m in gv if G.act_matrix_on_cell(m, e) == e]
    assert len(gv) == 6 and len(orbit_e) == 3 and len(gve) == 2  # 48 = 8·3·2


def test_example11_polynomial_stabilizer():
    f = MV.mv([(1, (1, 1, 0, 0)), (1, (0, 0, 1, 1))])
    stab = G.poly_stabilizer(f, 4)
    orbit = {frozenset(MV.mv_norm(MV.permute(f, s)).items()) for s in S4}
    assert len(stab) == 8 and len(orbit) == 3 and 24 == len(orbit) * len(stab)


# ── нормальні підгрупи, теорема 3, фактогрупи ──────────────────────────


def test_theorem3_compatibility_iff_normal():
    a3 = [p for p in S3 if G.sign(p) == 1]
    h = [G.identity(3), (1, 0, 2)]
    assert G.is_normal_op(a3, S3, G.mul, G.inv) and G.quotient_table(S3, a3, G.mul) is not None
    assert not G.is_normal_op(h, S3, G.mul, G.inv) and G.quotient_table(S3, h, G.mul) is None


def test_index_two_is_normal():
    for n in (3, 4):
        sn = G.symmetric_group(n)
        an = [p for p in sn if G.sign(p) == 1]
        assert G.index(sn, an) == 2 and G.is_normal_op(an, sn, G.mul, G.inv)
    d4 = sorted(G.dihedral(4))
    rot = [G.power((1, 2, 3, 0), k, G.mul, G.identity(4), G.inv) for k in range(4)]
    assert G.index(d4, rot) == 2 and G.is_normal_op(rot, d4, G.mul, G.inv)


def test_example16_stabilizer_not_normal():
    for n in (3, 4, 5):
        sn = G.symmetric_group(n)
        h = [p for p in sn if p[n - 1] == n - 1]
        assert not G.is_normal_op(h, sn, G.mul, G.inv)
    s2 = G.symmetric_group(2)
    assert G.is_normal_op([p for p in s2 if p[1] == 1], s2, G.mul, G.inv)


def test_examples12_15_quotients():
    # ℤ/6ℤ всередині ℤ/36: фактор за ⟨6⟩ ≅ ℤ₆
    g, op, _ = _zn(36)
    h = G.zmod_subgroups(36)[6]
    t = G.quotient_table(g, h, op)
    assert t is not None and len({k[0] for k in t}) == 6
    # GL₂(𝔽₃)/SL₂ ≅ 𝔽₃*: клас визначається det
    gl = G.gl2_mod(3)
    sl = [m for m in gl if (m[0] * m[3] - m[1] * m[2]) % 3 == 1]
    q = G.quotient_table(gl, sl, lambda x, y: G.mat2_mul_mod(x, y, 3))
    assert q is not None and len({k[0] for k in q}) == 2


@FAST
@given(st.integers(2, 40), st.integers(1, 40))
def test_problem4_quotient_of_cyclic_is_cyclic(n, d):
    if n % d:
        return
    g, op, _ = _zn(n)
    h = G.zmod_subgroups(n)[d] if d in G.zmod_subgroups(n) else None
    if h is None:
        return
    cl = G.cosets(g, h, op)
    where = {x: i for i, c in enumerate(cl) for x in c}
    gen = where[1]  # клас твірного 1 породжує фактор
    seen, cur = {gen}, 1
    for _ in range(len(cl)):
        cur = (cur + 1) % n
        seen.add(where[cur])
    assert len(seen) == len(cl)


def test_problem5_diagonal_not_normal():
    gl = G.gl2_mod(3)
    diag = [m for m in gl if m[1] == 0 and m[2] == 0]

    def op(x, y):
        return G.mat2_mul_mod(x, y, 3)

    def inv(x):
        return next(y for y in gl if op(x, y) == (1, 0, 0, 1))

    assert not G.is_normal_op(diag, gl, op, inv)
    gl2 = G.gl2_mod(2)
    diag2 = [m for m in gl2 if m[1] == 0 and m[2] == 0]
    assert diag2 == [(1, 0, 0, 1)]  # |K| = 2: діагональна група тривіальна — нормальна


def test_problem3_compatible_equivalence_is_congruence():
    # еквівалентність на ℤ₁₂, сумісна з +: класи — суміжні класи підгрупи класу нуля
    g, _op, _ = _zn(12)
    for d, h in G.zmod_subgroups(12).items():
        rel = {(a, b) for a in g for b in g if (a - b) % d == 0}
        compatible = all(((a + c) % 12, (b + e) % 12) in rel for (a, b) in rel for (c, e) in rel)
        assert compatible
        zero_class = {b for (a, b) in rel if a == 0}
        assert zero_class == set(h)


# ── задачі ───────────────────────────────────────────────────────


def test_task1_burnside_necklaces_and_isomers():
    d6 = sorted(G.dihedral(6))
    assert G.burnside_count(d6, G.colourings(6, 3), G.act_on_colouring) == 92
    reps = G.orbit_representatives(d6, G.colourings(6, 2))
    assert len(reps) == 13
    assert Counter(sum(r) for r in reps) == {0: 1, 1: 1, 2: 3, 3: 3, 4: 3, 5: 1, 6: 1}


def test_task2_rsa_roundtrip():
    n, e, d = G.rsa_keys(5, 11, 3)
    assert (n, d) == (55, 27)
    assert pow(8, e, n) == 17 and pow(17, d, n) == 8
    assert all(pow(pow(m, e, n), d, n) == m for m in range(n))  # і для m, не взаємно простих з n


def test_task3_hamming_syndrome_decoding():
    code = G.hamming_code()
    assert len(code) == 16
    space = list(itertools.product((0, 1), repeat=7))

    def add(u, v):
        return tuple((a + b) % 2 for a, b in zip(u, v, strict=True))

    cl = G.cosets(space, code, add)
    assert len(cl) == 8
    assert all(len({G.syndrome(v) for v in c}) == 1 for c in cl)  # синдром сталий на класі
    rng = np.random.default_rng(3)
    for _ in range(50):
        c = code[rng.integers(16)]
        e = [0] * 7
        e[rng.integers(7)] = 1
        assert G.syndrome_decode(add(c, tuple(e))) == c
    assert G.syndrome((1, 0, 1, 0, 1, 1, 1)) == (0, 1, 1)  # помилка в 6-й позиції: 110₂ = 6
    assert G.syndrome_decode((1, 0, 1, 0, 1, 1, 1)) == (1, 0, 1, 0, 1, 0, 1)
