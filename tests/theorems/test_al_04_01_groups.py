"""Вінберг, гл. 4 §1 — групи: означення й приклади.

Висновки — hypothesis на Sₙ, GLₙ, O₂; умови — контрприклади (несиметрична «група» з правими
аксіомами, підмножини, що не є підгрупами).
"""

from __future__ import annotations

import itertools
import math
from fractions import Fraction

import numpy as np
from hypothesis import given, settings
from hypothesis import strategies as st

from mathkit.core import groups as G
from mathkit.core.determinants import det_gauss
from mathkit.core.linear import matmul
from mathkit.core.mvpoly import mv, permute
from mathkit.core.structures import Magma, isomorphisms

perms4 = st.permutations(range(4)).map(tuple)
angles = st.floats(-10, 10, allow_nan=False)


# ── означення 1–2: групи перетворень і група ──────────────────────────────────


def test_example1_product_and_count():
    s = G.two_row((1, 2, 3, 4), (3, 4, 1, 2))
    t = G.two_row((1, 2, 3, 4), (4, 3, 2, 1))
    assert G.two_row_of(G.mul(s, t)) == ((1, 2, 3, 4), (2, 1, 4, 3))
    # той самий σ з переставленими стовпчиками — переписаний «під» t, як у Вінберга
    assert G.two_row((4, 3, 2, 1), (2, 1, 4, 3)) == s
    for n in range(1, 7):
        assert len(G.symmetric_group(n)) == math.factorial(n)
    # n! записів однієї підстановки: будь-яка перестановка стовпчиків
    cols = list(zip((1, 2, 3, 4), (3, 4, 1, 2), strict=True))
    forms = {G.two_row([c[0] for c in o], [c[1] for c in o]) for o in itertools.permutations(cols)}
    assert forms == {s}


@given(perms4, perms4, perms4)
def test_group_axioms_sn(a, b, c):
    e = G.identity(4)
    assert G.mul(G.mul(a, b), c) == G.mul(a, G.mul(b, c))
    assert G.mul(a, e) == a == G.mul(e, a)
    assert G.mul(a, G.inv(a)) == e == G.mul(G.inv(a), a)


@given(perms4, perms4)
def test_inverse_of_product_and_division(a, b):
    e = G.identity(4)
    assert G.inv(G.mul(a, b)) == G.mul(G.inv(b), G.inv(a))
    # ax = b і xa = b мають єдині розв'язки a⁻¹b і ba⁻¹
    sols_left = [x for x in G.symmetric_group(4) if G.mul(a, x) == b]
    sols_right = [x for x in G.symmetric_group(4) if G.mul(x, a) == b]
    assert sols_left == [G.mul(G.inv(a), b)]
    assert sols_right == [G.mul(b, G.inv(a))]
    assert G.mul(G.mul(a, b), G.mul(G.inv(b), G.inv(a))) == e


def test_sn_nonabelian_from_3():
    for n in (1, 2):
        sn = G.symmetric_group(n)
        assert all(G.mul(a, b) == G.mul(b, a) for a in sn for b in sn)
    for n in (3, 4, 5):
        a = (1, 0, *range(2, n))
        b = (0, 2, 1, *range(3, n))
        assert G.mul(a, b) != G.mul(b, a)


@given(st.lists(st.floats(-5, 5, allow_nan=False), min_size=2, max_size=2))
def test_example4_translations(ab):
    a, b = (np.array([x, 0.5 * x]) for x in ab)
    x = np.array([0.3, -1.2])

    def t(v):
        return lambda p: p + v

    assert np.allclose(t(a)(t(b)(x)), t(a + b)(x))
    assert np.allclose(t(-a)(t(a)(x)), x)


def test_example7_klein_group():
    els = "eabc"
    rows = {"e": "eabc", "a": "aecb", "b": "bcea", "c": "cbae"}
    m = Magma(tuple(els), {(x, y): rows[x][els.index(y)] for x in els for y in els})
    assert m.is_group() and m.commutative() and m.identity() == "e"
    assert all(m(x, x) == "e" for x in els)
    # кожна перестановка a, b, c — автоморфізм
    for p in itertools.permutations("abc"):
        f = dict(zip("abc", p, strict=True)) | {"e": "e"}
        assert all(f[m(x, y)] == m(f[x], f[y]) for x in els for y in els)
    # ≅ ℤ₂ × ℤ₂, але не ℤ₄
    z22 = Magma.of(
        list(itertools.product(range(2), repeat=2)),
        lambda u, v: ((u[0] + v[0]) % 2, (u[1] + v[1]) % 2),
    )
    z4 = Magma.of(range(4), lambda u, v: (u + v) % 4)
    assert isomorphisms(m, z22) and not isomorphisms(m, z4)


def test_problem2_table_is_s3():
    m = Magma(tuple(G.PROBLEM2_ELEMENTS), G.problem2_table())
    assert m.is_group() and m.identity() == "Е" and not m.commutative()
    s3 = Magma.of(G.symmetric_group(3), G.mul)
    isos = isomorphisms(m, s3)
    assert len(isos) == 6  # |Aut S₃| = 6
    involutions = {a for a in G.PROBLEM2_ELEMENTS if a != "Е" and m(a, a) == "Е"}
    assert involutions == set("АВД")
    assert m("Б", "Б") == "Г" and m("Б", "Г") == "Е"


def test_problem3_right_axioms_give_group():
    """Права одиниця + праві обернені ⇒ група (перевірка на всіх асоціативних операціях на 3
    елементах), а «мішані» аксіоми — ні: x·y = x має праву одиницю й ліві обернені."""
    els = range(3)
    checked = 0
    for vals in itertools.product(els, repeat=9):

        def op(a, b, vals=vals):
            return vals[3 * a + b]

        m = Magma(tuple(els), {(a, b): op(a, b) for a in els for b in els})
        if not m.associative():
            continue
        if G.right_identity_and_inverses(list(els), op) is not None:
            checked += 1
            assert m.is_group()
    assert checked == 3  # ℤ₃ з різними нулями
    # мішані сторони: x·y = x
    m = Magma.of(range(3), lambda x, y: x)
    assert m.associative()
    assert all(m(a, 0) == a for a in range(3))  # права одиниця 0
    assert all(m(0, a) == 0 for a in range(3))  # «ліві обернені»: 0·a = 0
    assert not m.is_group()


# ── підгрупи ─────────────────────────────────────────────────────────────────


def test_example8_sym_f():
    f = mv([(1, (1, 1, 0, 0)), (1, (0, 0, 1, 1))])
    sym = G.poly_stabilizer(f, 4)
    assert len(sym) == 8 and G.is_subgroup(sym)
    blocks = {frozenset({0, 1}), frozenset({2, 3})}
    for s in sym:
        assert {frozenset(s[i] for i in b) for b in blocks} == blocks
    # симетричний многочлен ⇔ Sym f = Sₙ
    e2 = mv(
        [(1, tuple(int(i in c) for i in range(4))) for c in itertools.combinations(range(4), 2)]
    )
    assert len(G.poly_stabilizer(e2, 4)) == 24


@given(perms4, perms4)
def test_sym_f_closed(s, t):
    f = mv([(1, (2, 1, 0, 0)), (3, (0, 0, 1, 1)), (1, (1, 2, 0, 0))])
    if permute(f, s) == f and permute(f, t) == f:
        assert permute(f, G.mul(s, t)) == f


@given(angles, angles)
def test_example9_o2(a, b):
    r, s = G.o2(a), G.o2(b, -1)
    for m in (r, s):
        assert G.is_orthogonal(m)
        x, y = m[:, 0], m[:, 1]
        # (2): a² + c² = b² + d² = 1, ab + cd = 0
        assert np.isclose(x @ x, 1) and np.isclose(y @ y, 1) and np.isclose(x @ y, 0)
    assert np.isclose(np.linalg.det(r), 1) and np.isclose(np.linalg.det(s), -1)
    assert np.allclose(G.o2(a) @ G.o2(b), G.o2(a + b))
    # відбиття (4) — інволюція з віссю під кутом b/2
    assert np.allclose(s @ s, np.eye(2))
    axis = np.array([math.cos(b / 2), math.sin(b / 2)])
    assert np.allclose(s @ axis, axis)
    # o2_params — обернене
    al, d = G.o2_params(s)
    assert d == -1 and np.allclose(G.o2(al, -1), s)


@settings(max_examples=50)
@given(st.lists(st.floats(-3, 3, allow_nan=False), min_size=4, max_size=4))
def test_o2_classification(v):
    """Будь-яка ортогональна 2×2 — вигляду (3) або (4): QR-розклад дає Q ∈ O₂."""
    a = np.array(v).reshape(2, 2) + 0.1 * np.eye(2)
    if abs(np.linalg.det(a)) < 1e-3:
        return
    q, _ = np.linalg.qr(a)
    al, d = G.o2_params(q)
    assert np.allclose(G.o2(al, d), q)


def test_example11_dihedral():
    for n in range(3, 10):
        dn = G.dihedral(n)
        assert len(dn) == 2 * n and G.is_subgroup(dn)
        # матрична модель: n поворотів і n відбиттів зберігають вершини n-кутника
        verts = np.array(
            [[math.cos(2 * math.pi * k / n), math.sin(2 * math.pi * k / n)] for k in range(n)]
        )
        for det in (1, -1):
            for k in range(n):
                img = verts @ G.o2(2 * math.pi * k / n, det).T
                d = np.linalg.norm(img[:, None, :] - verts[None, :, :], axis=2)
                assert np.allclose(d.min(axis=1), 0, atol=1e-9)
    assert not all(G.mul(a, b) == G.mul(b, a) for a in G.dihedral(3) for b in G.dihedral(3))


def _det(m):
    return det_gauss(m)


fr = st.integers(-4, 4).map(Fraction)
mat3 = st.lists(st.lists(fr, min_size=3, max_size=3), min_size=3, max_size=3)


@given(mat3, mat3)
def test_examples12_14_subgroups(a, b):
    # SLₙ: det(AB) = det A · det B
    assert _det(matmul(a, b)) == _det(a) * _det(b)
    # строго трикутні у Вінберга = верхні трикутні з ненульовою діагоналлю
    ua = [
        [a[i][j] if j > i else (a[i][j] or 1) if j == i else 0 for j in range(3)] for i in range(3)
    ]
    ub = [
        [b[i][j] if j > i else (b[i][j] or 2) if j == i else 0 for j in range(3)] for i in range(3)
    ]
    p = matmul(ua, ub)
    assert all(p[i][j] == 0 for i in range(3) for j in range(i))
    assert all(p[i][i] == ua[i][i] * ub[i][i] != 0 for i in range(3))
    # діагональні: абелева підгрупа
    da = [[ua[i][i] if i == j else 0 for j in range(3)] for i in range(3)]
    db = [[ub[i][i] if i == j else 0 for j in range(3)] for i in range(3)]
    assert matmul(da, db) == matmul(db, da)


def test_strictly_triangular_trap():
    """Англійське «strictly triangular» (нульова діагональ) не лежить у GLₙ взагалі."""
    n = [[0, 1, 5], [0, 0, 2], [0, 0, 0]]
    assert _det(n) == 0
    n3 = matmul(matmul(n, n), n)
    assert all(x == 0 for row in n3 for x in row)  # нільпотентна


def test_sl2z_inverse_integer():
    for m in ([[2, 1], [1, 1]], [[1, 3], [0, 1]], [[5, 2], [7, 3]]):
        assert _det(m) == 1
        inv = [[m[1][1], -m[0][1]], [-m[1][0], m[0][0]]]
        assert matmul(m, inv) == [[1, 0], [0, 1]]


def test_counterexamples_not_subgroups():
    # без замкненості: транспозиції S₃
    trans = [(1, 0, 2), (2, 1, 0), (0, 2, 1)]
    assert not G.is_subgroup([*trans, G.identity(3)])
    # без обернених: цілі невироджені матриці замкнені щодо множення і містять E, але
    # diag(2, 1)⁻¹ = diag(1/2, 1) не ціла — тому в прикладі 13 потрібне det = ±1
    m = [[2, 0], [0, 1]]
    assert _det(m) == 2 and matmul(m, [[Fraction(1, 2), 0], [0, 1]]) == [[1, 0], [0, 1]]
    # «непорожність» замість e ∈ H працює лише разом з умовами 1–2 (зауваження 4)
    assert not G.is_subgroup([])


# ── вправи й задачі ─────────────────────────────────────────────────────────


def test_problem1_vinberg_homeomorphisms():
    grid = np.linspace(0, 1, 4001)
    f = grid**2
    g = (np.exp(3 * grid) - 1) / (np.exp(3) - 1)
    fg = G.compose_on_grid(f, g, grid)
    assert fg[0] == 0 and np.isclose(fg[-1], 1) and np.all(np.diff(fg) > 0)
    finv = G.monotone_inverse(f, grid)
    assert np.allclose(finv, np.sqrt(grid), atol=2e-2)
    assert np.allclose(G.compose_on_grid(f, finv, grid), grid, atol=1e-3)
    # степеневі xᵃ: xᵃ∘xᵇ = x^{ab} — підгрупа, ізоморфна (ℝ₊, ·)
    assert np.allclose(G.compose_on_grid(grid**2.0, grid**1.5, grid), grid**3.0, atol=1e-6)


def test_exercise_gl2_fp():
    for p in (2, 3, 5):
        g = G.gl2_mod(p)
        assert len(g) == (p * p - 1) * (p * p - p)
    # GL₂(𝔽₂) ≅ S₃: дія на трьох ненульових векторах
    g2 = G.gl2_mod(2)
    vecs = [(1, 0), (0, 1), (1, 1)]

    def act(m):
        a, b, c, d = m
        return tuple(vecs.index(((a * x + b * y) % 2, (c * x + d * y) % 2)) for x, y in vecs)

    images = {act(m) for m in g2}
    assert images == set(G.symmetric_group(3))
    assert all(act(G.mat2_mul_mod(x, y, 2)) == G.mul(act(x), act(y)) for x in g2 for y in g2)


def test_exercise_exponent_two_abelian():
    for n in range(1, 4):
        els = list(itertools.product(range(2), repeat=n))
        m = Magma.of(els, lambda u, v: tuple((a + b) % 2 for a, b in zip(u, v, strict=True)))
        assert all(m(x, x) == els[0] for x in els) and m.commutative()


def test_problem_sym_square_is_d4():
    """Задача 2 нотатки: Sym(x₁x₂ + x₂x₃ + x₃x₄ + x₄x₁) = D₄ квадрата 1-2-3-4; Sym(x₁x₂ + x₃x₄) —
    теж D₄, але квадрата 1-3-2-4 (пари {1,2}, {3,4} — його діагоналі)."""
    cyc = mv([(1, tuple(int(i in (k, (k + 1) % 4)) for i in range(4))) for k in range(4)])
    sym_c = set(G.poly_stabilizer(cyc, 4))
    assert sym_c == set(G.dihedral(4))
    f = mv([(1, (1, 1, 0, 0)), (1, (0, 0, 1, 1))])
    sym_f = set(G.poly_stabilizer(f, 4))
    relabel = (0, 2, 1, 3)  # вершини квадрата 1-3-2-4
    conj = {G.mul(G.mul(relabel, s), G.inv(relabel)) for s in sym_c}
    assert conj == sym_f
    assert sym_c != sym_f and len(sym_c & sym_f) == 4


@given(angles, angles)
def test_problem_reflections_compose_to_rotation(b, c):
    """S_β S_γ = R_{2(β−γ)}: відбиття відносно прямих під кутами β і γ."""
    sb, sc = G.o2(2 * b, -1), G.o2(2 * c, -1)
    assert np.allclose(sb @ sc, G.o2(2 * (b - c)))
    # і поворот на α — добуток двох відбиттів: R_α = S_{α/2} S_0
    assert np.allclose(G.o2(b), G.o2(b, -1) @ G.o2(0, -1))
