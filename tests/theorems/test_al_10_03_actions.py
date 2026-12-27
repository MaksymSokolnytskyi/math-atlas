"""Вінберг, гл. 10 §3: дії груп, орбіти, стабілізатори, спряженість, лема Бернсайда."""

import itertools
import math
from collections import Counter

import numpy as np
import pytest
from hypothesis import given
from hypothesis import strategies as st

from mathkit.core import group_actions as K
from mathkit.core.groups import generate, identity, inv, is_normal, mul, symmetric_group

perms6 = st.permutations(range(6)).map(tuple)
CUBE = K.cube_group()
FACES = K.as_permutations(CUBE, K.CUBE_FACES)
CORNERS = np.array(list(itertools.product((-1.0, 1.0), repeat=3)))
EDGES = np.array([p for p in itertools.product((-1.0, 0.0, 1.0), repeat=3) if p.count(0.0) == 1])


@given(perms6, perms6)
def test_ex5_conjugation(s, t):
    c = mul(mul(t, s), inv(t))
    assert all(c[t[i]] == t[s[i]] for i in range(6))
    assert K.cycle_type(c) == K.cycle_type(s)


def test_ex5_classes():
    partitions = {3: 3, 4: 5, 5: 7}
    for n, count in partitions.items():
        classes = K.conjugacy_classes(symmetric_group(n))
        assert len(classes) == count == len({K.cycle_type(next(iter(c))) for c in classes})


def test_problem1_cube_classes():
    assert len(CUBE) == 24
    group = K.as_permutations(CUBE, np.vstack([K.CUBE_FACES, CORNERS / 2]))
    sizes = sorted(len(c) for c in K.conjugacy_classes(group))
    assert sizes == [1, 3, 6, 6, 8]


def test_thm1_orbit_as_cosets():
    group = symmetric_group(4)
    act = lambda g, x: frozenset(g[i] for i in x)  # noqa: E731
    x = frozenset({0, 1})
    stab = [g for g in group if act(g, x) == x]
    fibres = {}
    for g in group:
        fibres.setdefault(act(g, x), set()).add(g)
    assert len(fibres) * len(stab) == len(group)
    for y, f in fibres.items():
        u = next(iter(f))
        assert f == {mul(u, h) for h in stab}  # f(y) = uH
        for g in group:  # еквіваріантність
            assert {mul(g, v) for v in f} == fibres[act(g, y)]
        # (10): стабілізатор іншої точки спряжений
        assert {g for g in group if act(g, y) == y} == {mul(mul(u, h), inv(u)) for h in stab}


def test_table1():
    for points, size in ((K.CUBE_FACES, 6), (CORNERS, 8), (EDGES, 12)):
        p = K.as_permutations(CUBE, points)
        assert len({g[0] for g in p}) == size == len(points)
        assert sum(g[0] == 0 for g in p) == 24 // size


def test_ex8_smallest_prime_index():
    group = symmetric_group(3)
    assert is_normal([g for g in group if K.cycle_type(g) != (2, 1)], group)  # індекс 2
    assert not is_normal([g for g in group if g[2] == 2], group)  # індекс 3 — не найменший


@given(st.lists(perms6, min_size=1, max_size=2), st.integers(1, 3))
def test_problem2_burnside(gens, colours):
    group = list(generate(gens, mul, identity(6)))
    points = itertools.product(range(colours), repeat=6)
    act = [lambda x, g=g: tuple(x[g[i]] for i in range(6)) for g in gens]
    assert len(K.orbits(points, act)) == K.colour_count(group, colours)


def test_problem3_cube_colourings():
    assert [K.colour_count(FACES, k) for k in (1, 2, 3)] == [1, 10, 57]
    for k in range(1, 7):
        assert K.colour_count(FACES, k) == (k**6 + 3 * k**4 + 12 * k**3 + 8 * k**2) // 24


def test_class_equation():
    group = symmetric_group(5)
    for c in K.conjugacy_classes(group):
        x = next(iter(c))
        assert len(c) * sum(mul(g, x) == mul(x, g) for g in group) == 120


@pytest.mark.parametrize(("n", "k"), [(2, 6), (3, 4), (5, 3)])
def test_task_bosons_counting(n, k):
    # орбіти Sₙ на наборах станів — «скільки частинок у кожному стані»
    group = symmetric_group(n)
    assert K.colour_count(group, k) == math.comb(n + k - 1, n)


def test_task_bosons_condense():
    # рекурсія проти прямого перебору рівнів, одна вісь
    beta, n = 0.7, 3
    direct = sum(
        math.exp(-beta * sum(c)) for c in itertools.combinations_with_replacement(range(60), n)
    )
    _, z, c = K.boson_sums(n, beta, 1)
    assert z[n] * c**n == pytest.approx(direct, rel=1e-9)
    # частка в основному стані прямує до 1 − (T/T_c)³, похибка спадає як N^(−1/3)
    gaps = []
    for n in (300, 2400):
        tc = (n / 1.202) ** (1 / 3)
        gaps.append(1 - 0.5**3 - K.ground_fraction(n, 2 / tc))
    assert 0 < gaps[1] < 0.6 * gaps[0] < 0.06
    n = 300
    tc = (n / 1.202) ** (1 / 3)
    assert K.ground_fraction(n, 1 / (1.5 * tc)) < 0.02
    rng = np.random.default_rng(1)
    longest = [
        np.mean([K.sample_cycles(rng, n, b)[0] for _ in range(12)])
        for b in (2 / tc, 1 / (1.5 * tc))
    ]
    assert longest[0] > 60 and longest[1] < 12


def test_task_fullerene():
    v, edges = K.fullerene()
    assert len(v) == 60 and len(edges) == 90
    turns = K.icosahedral_group()
    assert len(turns) == 60
    proper = K.as_permutations(turns, v)
    full = proper + K.as_permutations(-turns, v)
    assert len({p[0] for p in proper}) == 60  # один замісник: єдина сполука
    # пари: Бернсайд рукою і прямий перелік
    assert len(K.pair_classes(proper)) == (1770 + 15 * 30) // 60 == 37
    assert len(K.pair_classes(full)) == 23
    fixed = Counter(sum(p[i] == i for i in range(60)) for p in K.as_permutations(-turns, v))
    assert fixed == Counter({0: 45, 4: 15})


def test_task_logic():
    assert [K.npn_classes(n) for n in (1, 2, 3, 4)] == [2, 4, 14, 222]


def test_task_layers():
    count = lambda p: K.tie_weights(p).max() + 1  # noqa: E731
    assert count(K.shifts(12)) == 12
    assert count(symmetric_group(5)) == 2
    assert count(K.on_pairs(4)) == 15
    assert count(K.grid_symmetries(4)) == (16**2 + 2 * 4**2) // 8  # Бернсайд на парах
    # лінійне відображення комутує з дією ⇔ ваги сталі на орбітах пар
    rng = np.random.default_rng(0)
    for perms in (K.shifts(7), K.on_pairs(4), K.grid_symmetries(4)):
        w = rng.normal(size=400)[K.tie_weights(perms)]
        for p in perms[:: max(1, len(perms) // 6)]:
            m = np.eye(len(p))[:, list(p)].T
            assert np.allclose(m @ w, w @ m)
        # найзагальніший шар: усереднення довільної матриці
        a = rng.normal(size=w.shape)
        mean = np.mean([a[np.ix_(p, p)] for p in perms], axis=0)
        labels = K.tie_weights(perms)
        assert all(np.ptp(mean[labels == k]) < 1e-9 for k in range(labels.max() + 1))


def test_task_defects():
    for m in (1, -1, 0.5, -0.5):
        assert K.winding(lambda p, m=m: m * p, np.pi) == pytest.approx(m)
    # для стрілок (mod 2π) пів оберта не замикається: виходить не те число
    assert K.winding(lambda p: 0.5 * p % (2 * np.pi), 2 * np.pi) == pytest.approx(0.5)
    assert abs((0.5 * 2 * np.pi) % (2 * np.pi)) > 1
