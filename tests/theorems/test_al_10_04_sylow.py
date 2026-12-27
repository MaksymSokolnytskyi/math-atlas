"""Вінберг, гл. 10 §4: p-групи й теореми Силова."""

import itertools
import math

import numpy as np
import pytest
from hypothesis import given
from hypothesis import strategies as st

from mathkit.core import group_actions as A
from mathkit.core import sylow as S
from mathkit.core.groups import dihedral, generate, identity, inv, is_normal, mul, symmetric_group


def centre(group):
    return [z for z in group if all(mul(z, g) == mul(g, z) for g in group)]


ALTERNATING5 = [g for g in symmetric_group(5) if sum(c - 1 for c in A.cycle_type(g)) % 2 == 0]


def test_lemma_fixed_points():
    # циклічна група порядку p діє на розфарбуваннях намиста: |X| ≡ |X^S| (mod p)
    for p, a in ((3, 4), (5, 2), (7, 2)):
        words = list(itertools.product(range(a), repeat=p))
        orbits = A.orbits(words, [lambda w: w[1:] + w[:1]])
        assert sum(len(o) == 1 for o in orbits) == a
        assert len(words) % p == a % p  # мала теорема Ферма
        assert {len(o) for o in orbits} == {1, p}


def test_thm1_centre():
    for n in (4, 8):
        group = list(dihedral(n))
        assert len(centre(group)) == 2  # групи порядку 8 і 16
    assert len(centre(list(dihedral(5)))) == 1  # порядок 10 — не p-група


@pytest.mark.parametrize("p", [2, 3])
def test_thm1_heisenberg(p):
    # трикутні матриці над Z_p: порядок p³, центр порядку p, решта — класи по p
    def times(g, h):
        return tuple(
            (a + b + (g[0] * h[1] if i == 2 else 0)) % p
            for i, (a, b) in enumerate(zip(g, h, strict=True))
        )

    group = list(itertools.product(range(p), repeat=3))
    inverse = {g: h for g in group for h in group if times(g, h) == (0, 0, 0)}
    classes = {frozenset(times(times(g, x), inverse[g]) for g in group) for x in group}
    assert sorted(len(c) for c in classes) == [1] * p + [p] * (p * p - 1)


@pytest.mark.parametrize("p", [2, 3, 5])
def test_thms_2_to_4(p):
    group = symmetric_group(5)
    h = S.sylow_subgroup(group, p)
    all_h = S.conjugates(group, h)
    assert len(h) == p ** S.prime_factors(120)[p]
    assert len(all_h) in S.allowed_counts(120)[p]
    # теорема 3: кожен елемент порядку p^k лежить у котрійсь силовській
    for g in group:
        order = math.lcm(*A.cycle_type(g))
        if order > 1 and set(S.prime_factors(order)) == {p}:
            assert any(g in s for s in all_h)
    # нормалізатор: [G : N(S)] = кількість
    norm = [g for g in group if frozenset(mul(mul(g, x), inv(g)) for x in h) == h]
    assert len(group) == len(norm) * len(all_h)


def test_ex_s4_and_a5_counts():
    count = lambda g, p: len(S.conjugates(g, S.sylow_subgroup(g, p)))  # noqa: E731
    assert [count(symmetric_group(4), p) for p in (2, 3)] == [3, 4]
    assert [count(ALTERNATING5, p) for p in (2, 3, 5)] == [5, 10, 6]


def test_ex1_ex2():
    assert S.allowed_counts(45) == {3: [1], 5: [1]}
    assert S.allowed_counts(15) == {3: [1], 5: [1]}
    assert S.allowed_counts(21) == {3: [1, 7], 7: [1]}
    for p, q in itertools.permutations((2, 3, 5, 7, 11, 13), 2):
        if p > q:
            assert S.allowed_counts(p * q)[p] == [1]


def test_problem2_below_60():
    bad = [n for n in range(2, 60) if S.verdict(n) == "open"]
    assert bad == [30, 56]  # ці два порядки добиває підрахунок елементів
    # указівка автора: для кожного n < 60 (не степеня простого) є p з N ≤ 4
    for n in range(2, 60):
        if len(S.prime_factors(n)) > 1:
            assert min(max(c) for c in S.allowed_counts(n).values()) <= 4 or n in bad
    assert S.verdict(60) == "open" == S.verdict(168)


def test_problem2_exceptions():
    # 30 і 56: рахуємо елементи. Якби обидві кількості були > 1, елементів забракло б
    assert S.allowed_counts(30) == {2: [1, 3, 5, 15], 3: [1, 10], 5: [1, 6]}
    assert 10 * (3 - 1) + 6 * (5 - 1) > 30
    assert S.allowed_counts(56) == {2: [1, 7], 7: [1, 8]}
    assert 8 * (7 - 1) + 8 == 56  # лишається місце рівно для однієї підгрупи порядку 8


def test_task_icosahedron():
    turns = A.icosahedral_group()
    axes = S.half_turn_axes(turns)
    trios = S.frames(axes)
    assert len(axes) == 15 and len(trios) == 5
    assert sorted(i for t in trios for i in t) == list(range(15))
    perms = S.on_frames(turns, axes)
    assert set(perms) == set(ALTERNATING5) and len(perms) == 60  # ізоморфізм на A₅


def test_task_brackets():
    count = len({S.bracket(o) for o in itertools.permutations(range(8))})
    assert count == 315 == math.factorial(8) // 2**7
    assert count % 2 == 1
    flips = [(1, 0, 2, 3, 4, 5, 6, 7), (2, 3, 0, 1, 4, 5, 6, 7), (4, 5, 6, 7, 0, 1, 2, 3)]
    assert len(generate(flips, mul, identity(8))) == 128


def test_task_leaf_order():
    rng = np.random.default_rng(2)
    x, _ = S.clock_genes(rng, 9, 24)
    d = np.linalg.norm(x[:, None] - x[None], axis=2)
    tree = S.average_linkage(d)

    def every(t):
        if isinstance(t, int):
            return [[t]]
        pairs = [(a, b) for a in every(t[0]) for b in every(t[1])]
        return [a + b for a, b in pairs] + [b + a for a, b in pairs]

    orders = every(tree)
    assert len(orders) == 2**8 == len({tuple(o) for o in orders})
    best = S.best_order(tree, d)
    assert best in orders
    assert S.path_length(best, d) == pytest.approx(min(S.path_length(o, d) for o in orders))


@given(
    st.sampled_from(
        [p for p in range(5, 1500, 4) if all(p % q for q in range(2, math.isqrt(p) + 1))]
    )
)
def test_task_two_squares(p):
    mills = set(S.windmills(p))
    assert {S.reshape(w) for w in mills} == mills
    assert all(S.reshape(S.reshape(w)) == w for w in mills)
    assert [w for w in mills if S.reshape(w) == w] == [(1, 1, (p - 1) // 4)]
    x, y, z = S.two_squares_path(p)[-1]
    assert y == z and x * x + (2 * y) ** 2 == p


def test_task_two_squares_needs_prime():
    assert not any(y == z for _, y, z in S.windmills(21))
    assert sum(S.reshape(w) == w for w in S.windmills(21)) == 2  # 21 = 3·7: нерухомих дві


def test_exercise_normal_p_subgroup():
    group = symmetric_group(4)
    common = frozenset.intersection(*S.conjugates(group, S.sylow_subgroup(group, 2)))
    assert len(common) == 4 and is_normal(common, group)  # четверна група Клейна
