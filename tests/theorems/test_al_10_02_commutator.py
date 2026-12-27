"""Вінберг, гл. 10 §2: комутант, похідний ряд, розв'язні групи; прикладні задачі нотатки."""

import itertools
import math

import numpy as np
import pytest
from hypothesis import given, settings
from hypothesis import strategies as st

from mathkit.core import commutator as K
from mathkit.core.groups import generate, identity, inv, is_normal, mul, sign, symmetric_group
from mathkit.core.semidirect import cyclic_semidirect, cyclic_twists

perms5 = st.permutations(range(5)).map(tuple)


def even(n):
    return [p for p in symmetric_group(n) if sign(p) == 1]


def moved(p):
    return sum(i != x for i, x in enumerate(p))


@given(perms5, perms5, perms5)
def test_properties(x, y, g):
    c = K.commutator(x, y)
    assert (c == identity(5)) == (mul(x, y) == mul(y, x))
    assert inv(c) == K.commutator(y, x)
    conj = lambda a: mul(mul(g, a), inv(g))  # noqa: E731
    assert conj(c) == K.commutator(conj(x), conj(y))
    assert sign(c) == 1


def test_thm1_smallest():
    for group in (symmetric_group(4), even(4), symmetric_group(3)):
        d = K.derived(group)
        assert is_normal(d, group)
        # G/N абелева ⇔ N ⊇ G′, для всіх нормальних підгруп, породжених двома елементами
        normal = {
            generate({mul(mul(g, x), inv(g)) for g in group for x in ab}, mul, identity(len(ab[0])))
            for ab in itertools.product(group, repeat=2)
        }
        for n in normal:
            abelian = all(K.commutator(x, y) in n for x in group for y in group)
            assert abelian == (d <= n)


def test_prop1_generators():
    for n in (3, 4, 5):
        cycles = [p for p in even(n) if moved(p) == 3]
        assert generate(cycles, mul, identity(n)) == frozenset(even(n))
    pairs = lambda n: [p for p in even(n) if moved(p) == 4 and mul(p, p) == identity(n)]  # noqa: E731
    assert generate(pairs(5), mul, identity(5)) == frozenset(even(5))
    assert len(generate(pairs(4), mul, identity(4))) == 4  # n = 4: лише V₄


@given(st.sampled_from([2, 3, 5, 7]), st.integers(2, 4), st.integers(0, 10**6))
def test_prop2_shears(p, n, seed):
    rng = np.random.default_rng(seed)
    a = np.eye(n, dtype=int)
    for _ in range(12):
        i, j = rng.choice(n, 2, replace=False)
        a[i] = (a[i] + rng.integers(p) * a[j]) % p
    b = np.eye(n, dtype=int)
    for i, j, c in K.shears(a, p):
        e = np.eye(n, dtype=int)
        e[i, j] = c
        b = b @ e % p
    assert (a == b).all()


def test_examples_1_2_4():
    sizes = lambda g: [len(x) for x in K.derived_series(g)]  # noqa: E731
    assert sizes(symmetric_group(3)) == [6, 3, 1]
    assert sizes(symmetric_group(4)) == [24, 12, 4, 1]
    assert sizes(even(5)) == [60]
    assert K.derived(symmetric_group(5)) == frozenset(even(5))


def matrices(p):
    return [
        ((a, b), (c, d))
        for a, b, c, d in itertools.product(range(p), repeat=4)
        if (a * d - b * c) % p == 1
    ]


def test_example_3():
    def times(x, y, p):
        return tuple(
            tuple(sum(x[i][k] * y[k][j] for k in (0, 1)) % p for j in (0, 1)) for i in (0, 1)
        )

    def inverse(x, p):
        (a, b), (c, d) = x
        return ((d, -b % p), (-c % p, a))

    index = {}
    for p in (2, 3, 5):
        group = matrices(p)
        op = lambda x, y, p=p: times(x, y, p)  # noqa: E731
        comms = {op(op(x, y), op(inverse(x, p), inverse(y, p))) for x in group for y in group}
        index[p] = len(group) // len(generate(comms, op, ((1, 0), (0, 1))))
    # |K| > 3 потрібне: SL₂ над F₂ і F₃ має менший комутант
    assert index == {2: 2, 3: 3, 5: 1}
    lam, c = 3.0, 0.7
    x, y = np.diag([lam, 1 / lam]), np.array([[1, c], [0, 1]])
    assert np.allclose(x @ y @ np.linalg.inv(x) @ np.linalg.inv(y), [[1, (lam**2 - 1) * c], [0, 1]])


def test_task_1_book():
    for n, m in ((7, 3), (12, 2), (15, 4), (9, 6), (8, 2)):
        for k in cyclic_twists(n, m):
            elements, op = cyclic_semidirect(n, m, k)
            back = {x: next(y for y in elements if op(x, y) == (0, 0)) for x in elements}
            comms = {op(op(x, y), op(back[x], back[y])) for x in elements for y in elements}
            d = generate(comms, op, (0, 0))
            assert d == {(i, 0) for i in range(0, n, math.gcd(n, k - 1))}


def test_example_5_triangular():
    rng = np.random.default_rng(0)
    level = [np.triu(rng.normal(size=(4, 4))) + 3 * np.eye(4) for _ in range(16)]
    # похідний ряд B₄: спершу одиниці на діагоналі, потім зникають діагоналі над нею
    for zero_diagonals in (0, 1, 3):
        level = [
            a @ b @ np.linalg.inv(a) @ np.linalg.inv(b)
            for a, b in zip(level[::2], level[1::2], strict=True)
        ]
        for x in level:
            assert np.allclose(np.tril(x), np.eye(4))
            assert np.allclose(np.triu(x, 1) - np.triu(x, zero_diagonals + 1), 0)


@pytest.mark.parametrize("n", [2, 3, 4, 5, 6])
def test_task_nails(n):
    word = K.hanging(range(1, n + 1))
    assert word
    assert all(K.without_nail(word, k) == () for k in range(1, n + 1))
    # звичайна петля так не вміє
    assert K.without_nail(tuple(range(1, n + 1)), 1) != ()
    if n in (2, 4):
        assert len(word) == n * n


def test_task_rubik():
    p = K.cube_word("R U R' D R U' R' D'")
    assert len(K.moved_pieces(p)) == 3
    assert all(0 not in c for c in K.moved_pieces(p))  # самі кути
    q = p
    for _ in range(2):
        q = mul(p, q)
    assert q == identity(54)
    # R U R' та D⁻¹ мають рівно один спільний кут
    assert len(K.moved_pieces(K.cube_word("R U R'")) & K.moved_pieces(K.cube_word("D"))) == 1
    assert len(K.moved_pieces(K.cube_word("R U"))) > 12
    # грань — непарна на кутах і на ребрах: 4-цикли
    assert sorted(len(K.moved_pieces(K.cube_move(f))) for f in "RLUDFB") == [8] * 6


def test_task_barrington():
    lit = lambda k: lambda a: K.bit(k, a)  # noqa: E731
    both = K.conjunction(lit(0), lit(1))
    a = K.CYCLE_A
    for bits in itertools.product((0, 1), repeat=2):
        assert K.run(both(a), bits) == (a if all(bits) else K.E5)
    # xor через ∧ і ¬, а тоді and чотирьох
    neither = K.conjunction(K.negation(lit(0)), K.negation(lit(1)))
    xor = K.conjunction(K.negation(both), K.negation(neither))
    for bits in itertools.product((0, 1), repeat=2):
        assert K.run(xor(a), bits) == (a if sum(bits) == 1 else K.E5)
    four = K.conjunction(both, K.conjunction(lit(2), lit(3)))
    assert len(both(a)) == 4 and len(four(a)) == 16
    for bits in itertools.product((0, 1), repeat=4):
        assert K.run(four(a), bits) == (a if all(bits) else K.E5)


def test_task_quintic():
    for k in range(4):
        p = K.monodromy(K.loop(k))
        assert moved(p) == 2 and p[0] == k + 1
    gens = [K.monodromy(K.loop(k)) for k in range(4)]
    assert len(generate(gens, mul, identity(5))) == 120
    first, second = (K.path_commutator(K.loop(a), K.loop(b)) for a, b in ((0, 1), (2, 3)))
    assert moved(K.monodromy(first)) == 3
    deep = K.path_commutator(first, second)
    assert moved(K.monodromy(deep)) == 3
    # радикал із раціональної функції після комутатора петель повертається
    for path in (first, deep):
        for n, g in (
            (2, path**4 - 256 / 3125),
            (5, path - K.BRANCH[0]),
            (3, (path - K.BRANCH[1]) ** 2),
        ):
            w = K.follow_radical(g, n)
            assert abs(w[-1] - w[0]) < 1e-9
    single = K.follow_radical(K.loop(0) ** 4 - 256 / 3125, 2)
    assert abs(single[-1] + single[0]) < 1e-9


@pytest.mark.parametrize(("n", "p", "q"), [(6, 1, 3), (6, 1, 2), (8, 1, 4), (5, 2, 5)])
def test_task_butterfly_translations(n, p, q):
    h, tx, ty = K.lattice_operators(n, p, q)
    assert np.allclose(h @ tx, tx @ h) and np.allclose(h @ ty, ty @ h)
    c = tx @ ty @ np.linalg.inv(tx) @ np.linalg.inv(ty)
    assert np.allclose(c, c[0, 0] * np.eye(n * n))
    assert abs(c[0, 0] - 1) > 0.1 and c[0, 0] ** q == pytest.approx(1)
    e = np.round(np.linalg.eigvalsh(h), 7)
    _, counts = np.unique(e, return_counts=True)
    assert all(k % q == 0 for k in counts)


@settings(max_examples=20)
@given(st.floats(-3, 3), st.floats(-3, 3))
def test_task_butterfly_bands(kx, ky):
    for p, q in ((1, 3), (2, 5), (3, 8)):
        b = K.bands(p, q)
        e = np.linalg.eigvalsh(K.harper(p, q, kx, ky))
        assert (e >= b[:, 0] - 1e-9).all() and (e <= b[:, 1] + 1e-9).all()


@given(st.integers(3, 8), st.integers(3, 8), st.integers(0, 10**6))
def test_task_rubik_lemma(m, n, seed):
    # носії мають одну спільну точку 0 ⇒ комутатор — цикл на трьох точках
    rng = np.random.default_rng(seed)
    size = m + n - 1
    left, right = list(range(m)), [0, *range(m, size)]
    x, y = list(range(size)), list(range(size))
    for p, support in ((x, left), (y, right)):
        order = [int(k) for k in rng.permutation(support)]
        for a, b in itertools.pairwise([*order, order[0]]):
            p[a] = b
    c = K.commutator(tuple(x), tuple(y))
    assert moved(c) == 3 and {i for i, k in enumerate(c) if i != k} == {0, x[0], y[0]}


def test_small_field_formula():
    # n ≥ 3: E + cE_ij = (E + cE_ik, E + E_kj) над будь-яким полем
    for p in (2, 3):
        e = np.eye(3, dtype=int)
        x, y, z = e.copy(), e.copy(), e.copy()
        x[0, 2], y[2, 1], z[0, 1] = p - 1, 1, p - 1
        xi, yi = (2 * e - x) % p, (2 * e - y) % p
        assert (x @ y @ xi @ yi % p == z).all()
