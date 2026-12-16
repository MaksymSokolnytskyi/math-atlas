"""Вінберг, гл. 4 §4 — системи твірних.

Висновки — hypothesis на Sₙ, GLₙ(ℚ), SL₂(ℤ), рухах площини; умови — контрприклади
(системи, що породжують менше, ніж уся група).
"""

from __future__ import annotations

import itertools
import math
import random
from fractions import Fraction

import numpy as np
from hypothesis import assume, given, settings
from hypothesis import strategies as st

from mathkit.core import gauss as GS
from mathkit.core import groups as G

perms = st.integers(1, 7).flatmap(lambda n: st.permutations(range(n)).map(tuple))


# ── (11): ⟨S⟩ — найменша підгрупа, що містить S ─────────────────────────────


def test_generated_is_smallest_subgroup():
    s4 = G.symmetric_group(4)
    gens = [G.cycle_perm(4, (0, 1, 2)), G.cycle_perm(4, (1, 2, 3))]
    h = G.generate(gens, G.mul, G.identity(4))
    assert G.is_subgroup(h)
    # кожна підгрупа S₄, що містить gens, містить і h (перебір підгруп, породжених gens ∪ {x})
    for x in s4:
        bigger = G.generate([*gens, x], G.mul, G.identity(4))
        assert h <= bigger
    assert len(h) == 12  # A₄: 3-цикли породжують парні підстановки


def test_example1_dihedral_generators():
    for n in range(3, 10):
        dn = G.dihedral(n)
        rot = tuple((i + 1) % n for i in range(n))
        rotations = {G.power(rot, k, G.mul, G.identity(n), G.inv) for k in range(n)}
        for psi in dn - rotations:  # будь-яке відбиття
            assert G.generate([rot, psi], G.mul, G.identity(n)) == dn


def test_example1_rotation_alone_not_enough():
    n = 6
    rot = tuple((i + 1) % n for i in range(n))
    assert len(G.generate([rot], G.mul, G.identity(n))) == n < 2 * n


# ── теорема 1 і задача 1 ─────────────────────────────────────────────────────


@given(perms)
def test_theorem1_transpositions(p):
    n = len(p)
    word = G.transposition_word(p)
    prod = G.identity(n)
    for a, b in word:
        prod = G.mul(prod, G.transposition(n, a, b))
    assert prod == p
    assert len(word) <= n - 1  # кожен крок ставить на місце хоча б одне число
    # мінімум транспозицій = n − (кількість циклів з нерухомими точками)
    cycles = len(G.perm_cycles(p)) + sum(1 for i in range(n) if p[i] == i)
    assert len(word) == n - cycles


@given(perms)
def test_problem1_adjacent_inversions(p):
    n = len(p)
    word = G.adjacent_word(p)
    assert G.word_product(n, word) == p
    assert len(word) == G.inversions(p)


@settings(max_examples=5)
@given(st.integers(2, 5))
def test_problem1_minimal_is_inversions(n):
    s = [G.transposition(n, i, i + 1) for i in range(n - 1)]
    dist = G.word_metric(s, G.mul, G.identity(n), G.inv)
    assert len(dist) == math.factorial(n)
    assert all(dist[p] == G.inversions(p) for p in G.symmetric_group(n))
    # діаметр графа Келі — n(n−1)/2, найдальший елемент — «перевертання»
    assert max(dist.values()) == n * (n - 1) // 2
    assert dist[tuple(range(n - 1, -1, -1))] == n * (n - 1) // 2


def test_cycle_and_transposition():
    # (12) і (12…n) породжують Sₙ; (13) і (1234) — лише D₄ у S₄ (контрприклад)
    for n in range(2, 8):
        c = tuple((i + 1) % n for i in range(n))
        assert len(
            G.generate([c, G.transposition(n, 0, 1)], G.mul, G.identity(n))
        ) == math.factorial(n)
    c4 = (1, 2, 3, 0)
    h = G.generate([c4, G.transposition(4, 0, 2)], G.mul, G.identity(4))
    assert len(h) == 8 and h == G.dihedral(4)
    # загалом (1 k) з n-циклом породжують Sₙ ⇔ (k − 1, n) = 1
    for n in range(3, 8):
        c = tuple((i + 1) % n for i in range(n))
        for k in range(1, n):
            h = G.generate([c, G.transposition(n, 0, k)], G.mul, G.identity(n))
            assert (len(h) == math.factorial(n)) == (math.gcd(k, n) == 1)


def test_parity_obstruction():
    # 3-цикли породжують лише парні підстановки — не всю Sₙ
    for n in range(3, 7):
        threes = [G.cycle_perm(n, c) for c in itertools.permutations(range(n), 3)]
        h = G.generate(threes, G.mul, G.identity(n))
        assert len(h) == math.factorial(n) // 2
        assert all(G.sign(p) == 1 for p in h)


# ── теорема 2: GLₙ(K) породжується елементарними матрицями ───────────────────


@given(st.integers(1, 4), st.integers(0, 10**6))
@settings(max_examples=60)
def test_theorem2_elementary_factorization(n, seed):
    rnd = random.Random(seed)
    a = [[Fraction(rnd.randint(-4, 4)) for _ in range(n)] for _ in range(n)]
    assume(GS.is_nondegenerate(a))
    ops = GS.rref(a).ops
    # U_s ⋯ U_1 A = E  ⇒  A = U_1⁻¹ ⋯ U_s⁻¹
    prod = GS.elementary_matrix(n, ("swap", 0, 0))
    for op in ops:
        prod = GS.matmul(prod, GS.elementary_matrix(n, GS.inverse_op(op)))
    assert prod == GS.as_field(a)


def test_theorem2_needs_nondegenerate():
    # вироджена матриця не є добутком елементарних: det добутку ≠ 0
    a = [[1, 2], [2, 4]]
    assert not GS.is_nondegenerate(a)
    assert GS.rref(a).matrix != [[1, 0], [0, 1]]


@given(st.integers(0, 10**6))
@settings(max_examples=40)
def test_sl_generated_by_transvections(seed):
    # доповнення: SLₙ породжується лише матрицями E + cEᵢⱼ — заміна рядків і масштаб не потрібні
    rnd = random.Random(seed)
    n = 3
    a = [[Fraction(rnd.randint(-3, 3)) for _ in range(n)] for _ in range(n)]
    assume(GS.is_nondegenerate(a))
    # нормуємо на det: Q_0(1/det)·A має det 1
    d = Fraction(1)
    e = GS.row_echelon(a)
    for i in range(n):
        d *= e.matrix[i][i]
    d *= (-1) ** sum(op[0] == "swap" for op in e.ops)
    a = GS.apply_op(GS.as_field(a), ("scale", 0, 1 / d))
    m = [row[:] for row in a]
    ops = []
    # елімінація лише трансвекціями: спершу робимо ведучий ≠ 0 додаванням рядка
    for j in range(n):
        if m[j][j] == 0:
            k = next(i for i in range(j + 1, n) if m[i][j] != 0)
            ops.append(("add", j, k, Fraction(1)))
            m = GS.apply_op(m, ops[-1])
        for i in range(n):
            if i != j and m[i][j] != 0:
                ops.append(("add", i, j, -m[i][j] / m[j][j]))
                m = GS.apply_op(m, ops[-1])
    # тепер m діагональна з det 1; diag(a, b, c) — теж добуток трансвекцій (тест на 2×2 нижче)
    assert all(m[i][k] == 0 for i in range(n) for k in range(n) if i != k)
    prod_d = Fraction(1)
    for i in range(n):
        prod_d *= m[i][i]
    assert prod_d == 1


def test_diag_2x2_from_transvections():
    # diag(1/a, a) — добуток чотирьох трансвекцій (лема Уайтхеда для 2×2)
    for a in (Fraction(2), Fraction(-3), Fraction(5, 7)):
        ops = [
            ("add", 0, 1, a - 1),
            ("add", 1, 0, Fraction(1)),
            ("add", 0, 1, 1 / a - 1),
            ("add", 1, 0, -a),
        ]
        m = GS.as_field([[1, 0], [0, 1]])
        for op in ops:
            m = GS.matmul(GS.elementary_matrix(2, op), m)
        assert m == [[1 / a, 0], [0, a]]


# ── задача 2: SL₂(ℤ) = ⟨R, S⟩ ──────────────────────────────────────────────


def test_problem2_r_is_st():
    assert G.mat2_mul(G.SL2_S, G.SL2_T) == G.SL2_R
    # T = S⁻¹R, тож ⟨R, S⟩ ⊇ ⟨S, T⟩
    assert G.mat2_mul(G.mat2_pow(G.SL2_S, -1), G.SL2_R) == G.SL2_T
    # S⁴ = E, S² = −E, R⁶ = E (§04.03, приклад 5)
    assert G.mat2_pow(G.SL2_S, 2) == ((-1, 0), (0, -1))
    assert G.mat2_pow(G.SL2_S, 4) == ((1, 0), (0, 1))
    assert G.mat2_pow(G.SL2_R, 6) == ((1, 0), (0, 1))


@given(st.integers(-40, 40), st.integers(-40, 40), st.integers(-40, 40))
def test_problem2_euclid_decomposition(a, c, k):
    assume(math.gcd(a, c) == 1 and (a, c) != (0, 0))
    # доповнюємо (a, c) до матриці з det 1 через розширений Евклід
    _g, x, y = _egcd(a, c)
    b, d = -y + k * a, x + k * c  # a·d − b·c = a x + c y = 1
    m = ((a, b), (c, d))
    assert a * d - b * c == 1
    word = G.sl2z_word(m)
    assert G.eval_sl2_word(word) == m


def _egcd(a, b):
    if b == 0:
        return (a, 1, 0) if a >= 0 else (-a, -1, 0)
    g, x, y = _egcd(b, a % b)
    return g, y, x - (a // b) * y


def test_problem2_needs_both():
    # S одна породжує групу порядку 4, R одна — порядку 6: обидві скінченні, а SL₂(ℤ) нескінченна
    e = ((1, 0), (0, 1))
    assert len(G.generate([G.SL2_S], G.mat2_mul, e)) == 4
    assert len(G.generate([G.SL2_R], G.mat2_mul, e)) == 6


# ── задача 3: рухи площини породжуються відбиттями ───────────────────────────


def reflection(theta, c):
    """Відбиття відносно прямої {x : ⟨x, n⟩ = c}, n = (cos θ, sin θ): x ↦ x − 2(⟨x, n⟩ − c)n."""
    nrm = np.array([math.cos(theta), math.sin(theta)])
    return lambda x: np.asarray(x) - 2 * (np.asarray(x) @ nrm - c) * nrm


@given(
    st.floats(-3, 3),
    st.floats(-3, 3),
    st.lists(st.tuples(st.floats(-3, 3), st.floats(-3, 3)), min_size=3, max_size=3),
)
def test_problem3_translation_two_reflections(ax, ay, pts):
    v = np.array([ax, ay])
    assume(np.linalg.norm(v) > 1e-3)
    th = math.atan2(ay, ax)
    s1, s2 = reflection(th, 0.0), reflection(th, np.linalg.norm(v) / 2)
    for p in pts:
        assert np.allclose(s2(s1(p)), np.asarray(p) + v, atol=1e-9)


@given(
    st.floats(-3, 3),
    st.floats(-3, 3),
    st.floats(-6, 6),
    st.lists(st.tuples(st.floats(-3, 3), st.floats(-3, 3)), min_size=3, max_size=3),
)
def test_problem3_rotation_two_reflections(ox, oy, alpha, pts):
    o = np.array([ox, oy])
    # прямі через o під кутами 0 і α/2 (нормалі — повернуті на π/2)
    n1, n2 = math.pi / 2, alpha / 2 + math.pi / 2
    s1 = reflection(n1, o @ np.array([math.cos(n1), math.sin(n1)]))
    s2 = reflection(n2, o @ np.array([math.cos(n2), math.sin(n2)]))
    r = G.o2(alpha)
    for p in pts:
        assert np.allclose(s2(s1(p)), r @ (np.asarray(p) - o) + o, atol=1e-8)


def test_problem3_glide_needs_three():
    # ковзне відбиття (відбиття + перенесення вздовж осі) — непарна кількість відбиттів, ≥ 3
    s_axis = reflection(math.pi / 2, 0.0)  # відносно осі x

    def glide(p):
        return s_axis(p) + np.array([1.0, 0.0])

    # не має нерухомих точок → не відбиття; змінює орієнтацію → не добуток двох відбиттів
    pts = np.array([[0.0, 0.0], [1.0, 0.0], [0.0, 1.0]])
    img = np.array([glide(p) for p in pts])
    det = np.linalg.det(np.column_stack([img[1] - img[0], img[2] - img[0]]))
    assert det < 0
    assert all(
        np.linalg.norm(glide(p) - p) > 0.5 for p in np.random.default_rng(0).normal(size=(50, 2))
    )
    # явний розклад у три: відбиття від осі x, потім два відбиття від вертикальних прямих x = 0, x = 1/2
    s3, s4 = reflection(0.0, 0.0), reflection(0.0, 0.5)
    for p in pts:
        assert np.allclose(s4(s3(s_axis(p))), glide(p))


# ── задачі нотатки ───────────────────────────────────────────────────────────


def test_task1_cayley_s4_permutohedron():
    s = [G.transposition(4, i, i + 1) for i in range(3)]
    edges = {frozenset((x, y)) for x, y, _ in G.cayley_edges(G.symmetric_group(4), s, G.mul)}
    assert len(edges) == 24 * 3 // 2 == 36
    dist = G.word_metric(s, G.mul, G.identity(4), G.inv)
    from collections import Counter

    assert sorted(Counter(dist.values()).items()) == [
        (0, 1),
        (1, 3),
        (2, 5),
        (3, 6),
        (4, 5),
        (5, 3),
        (6, 1),
    ]


def test_task2_fifteen_puzzle_parity():
    # «15»: будь-яка позиція, досяжна з початкової, має парну підстановку 15 фішок,
    # якщо порожня клітинка повертається на місце. Обмін 14 і 15 (Ллойд) — непарний
    swap = list(range(15))
    swap[13], swap[14] = swap[14], swap[13]
    assert G.sign(tuple(swap)) == -1
    # кожен хід — транспозиція з порожньою клітинкою; повернення порожньої вимагає парної кількості ходів
    rng = random.Random(1)
    board = list(range(16))  # 15 — порожня
    pos = 15
    moves = 0
    for _ in range(400):
        r, c = divmod(pos, 4)
        nb = [
            (r + dr) * 4 + (c + dc)
            for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1))
            if 0 <= r + dr < 4 and 0 <= c + dc < 4
        ]
        q = rng.choice(nb)
        board[pos], board[q] = board[q], board[pos]
        pos = q
        moves += 1
    # повертаємо порожню в кут найкоротшим шляхом
    while pos != 15:
        r, c = divmod(pos, 4)
        q = pos + 4 if r < 3 else pos + 1
        board[pos], board[q] = board[q], board[pos]
        pos = q
        moves += 1
    assert moves % 2 == 0
    assert G.sign(tuple(board)) == 1


def test_task3_sl2_word_and_continued_fraction():
    m = ((17, 5), (10, 3))
    word = G.sl2z_word(m)
    assert G.eval_sl2_word(word) == m
    qs = [k for sym, k in word if sym == "T"][
        : len([1 for sym, k in word if sym == "S" and k == 1])
    ]
    assert qs == [1, -2, -2, -4]
    # 17/10 = q₁ − 1/(q₂ − 1/(q₃ − 1/q₄)) — «мінус-ланцюговий» дріб з кроків Евкліда
    val = Fraction(qs[-1])
    for q in reversed(qs[:-1]):
        val = q - 1 / val
    assert val == Fraction(17, 10)
    # довжина слова — O(log max|aᵢⱼ|): для чисел Фібоначчі (найгірший випадок Евкліда) кроків ~ n
    fib = [1, 1]
    for _ in range(20):
        fib.append(fib[-1] + fib[-2])
    mf = ((fib[21], fib[20]), (fib[20], fib[19]))
    assert mf[0][0] * mf[1][1] - mf[0][1] * mf[1][0] in (1, -1)
