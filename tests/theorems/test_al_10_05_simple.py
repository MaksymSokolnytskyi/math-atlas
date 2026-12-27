"""Гл. 10 §5 Вінберга (с. 461–465): прості групи, композиційний ряд, простота A_n і SO₃; задачі нотатки."""

import itertools
import math
import random

import numpy as np
import pytest
from hypothesis import given, settings
from hypothesis import strategies as st

from mathkit.core import simple_groups as G
from mathkit.core.group_actions import axis_rotation, conjugacy_classes, cycle_type
from mathkit.core.groups import generate, identity, inv, is_normal, mul, sign, symmetric_group


def product(sizes):
    return math.prod(sizes)


# ── Означення 1 і композиційний ряд ─────────────────────────────────────────────────────────


def test_def1_prime_cyclic_is_simple():
    for n in range(2, 14):
        shift = tuple((i + 1) % n for i in range(n))
        group = sorted(generate([shift], mul, identity(n)))
        prime = all(n % d for d in range(2, n))
        assert (len(G.normal_subgroups(group)) == 2) == prime


def test_jordan_holder():
    dihedral = sorted(generate([(1, 2, 3, 4, 5, 0), (0, 5, 4, 3, 2, 1)], mul, identity(6)))
    for group in (symmetric_group(4), dihedral, G.alternating(4), symmetric_group(3)):
        found = []
        for pick in (max, min):
            series = G.composition_series(group, pick)
            assert all(is_normal(b, a) for a, b in itertools.pairwise(series))
            found.append(sorted(G.factor_orders(series)))
        assert found[0] == found[1]
        assert product(found[0]) == len(group)


def test_factors_do_not_determine_group():
    c6 = sorted(generate([(1, 2, 3, 4, 5, 0)], mul, identity(6)))
    a = sorted(G.factor_orders(G.composition_series(c6)))
    b = sorted(G.factor_orders(G.composition_series(symmetric_group(3))))
    assert a == b == [2, 3]


def test_exercise1_solvable_iff_abelian_factors():
    assert G.factor_orders(G.composition_series(symmetric_group(4))) == [2, 3, 2, 2]
    assert G.factor_orders(G.composition_series(symmetric_group(5))) == [2, 60]


# ── Лема 1 і речення 1 ──────────────────────────────────────────────────────────────────────


@pytest.mark.parametrize("n", [4, 5, 6])
def test_lemma1(n):
    big, small = symmetric_group(n), G.alternating(n)
    in_small = {x: c for c in conjugacy_classes(small) for x in c}
    for c in conjugacy_classes(big):
        s = next(iter(c))
        if sign(s) < 0:
            continue
        t = cycle_type(s)
        splits = all(k % 2 for k in t) and len(set(t)) == len(t)
        # умова леми достатня і необхідна: інакше клас ділиться рівно навпіл
        assert len(in_small[s]) == (len(c) // 2 if splits else len(c))


def test_prop1_three_cases():
    cases = [
        ((1, 2, 3, 4, 5, 6, 0), (1, 2, 0, 3, 4, 5, 6), (3, 1, 1, 1, 1)),
        ((1, 2, 0, 4, 5, 3), (3, 4, 2, 0, 1, 5), (2, 2, 1, 1)),
        ((1, 0, 3, 2, 5, 4, 7, 6), (1, 2, 0, 3, 4, 5, 6, 7), (2, 2, 1, 1, 1, 1)),
    ]
    for s, g, kind in cases:
        assert sign(g) == 1
        assert cycle_type(mul(G.conjugate(g, s), inv(s))) == kind


@pytest.mark.parametrize("n", [5, 6])
def test_prop1_every_closure_is_everything(n):
    group = G.alternating(n)
    for c in conjugacy_classes(group):
        s = next(iter(c))
        if s != identity(n):
            assert len(G.normal_closure(s, group)) == len(group)


def test_prop1_by_class_sizes():
    for group, order in ((G.alternating(5), 60), (G.alternating(6), 360)):
        assert G.union_orders([len(c) for c in conjugacy_classes(group)]) == {1, order}


def test_counterexample_a4():
    group = G.alternating(4)
    proper = [h for h in G.normal_subgroups(group) if 1 < len(h) < 12]
    assert [len(h) for h in proper] == [4]
    assert all(mul(x, x) == identity(4) for x in proper[0])


# ── PSL₂(F_q) ───────────────────────────────────────────────────────────────────────────────


def projective_group(p):
    """PSL₂(F_p) на p + 1 точках проективної прямої; p — позначення нескінченності."""
    up = (*((x + 1) % p for x in range(p)), p)  # x ↦ x + 1

    def swap(x):  # x ↦ −1/x
        return p if x == 0 else 0 if x == p else -pow(x, -1, p) % p

    return sorted(generate([up, tuple(swap(x) for x in range(p + 1))], mul, identity(p + 1)))


@pytest.mark.parametrize(
    ("p", "order", "simple"), [(2, 6, False), (3, 12, False), (5, 60, True), (7, 168, True)]
)
def test_exercise_psl(p, order, simple):
    group = projective_group(p)
    assert len(group) == order == p * (p * p - 1) // math.gcd(2, p - 1)
    orders = G.union_orders([len(c) for c in conjugacy_classes(group)])
    assert (orders == {1, order}) == simple


# ── SO₃ ─────────────────────────────────────────────────────────────────────────────────────


@settings(max_examples=60, deadline=None)
@given(st.floats(0.05, 3.1), st.floats(0, math.pi / 2))
def test_so3_product_of_half_turns(alpha, theta):
    m, sm, h = G.tilt(alpha, theta)
    gamma = math.acos(np.clip(m @ sm, -1, 1))
    assert math.isclose(math.sin(gamma / 2), math.sin(alpha / 2) * math.sin(theta), abs_tol=1e-7)
    turn = 2 * gamma
    assert math.isclose(G.angle(h), min(turn, 2 * math.pi - turn), abs_tol=1e-6)


def test_so3_all_angles_appear():
    alpha = 0.4
    got = [G.angle(G.tilt(alpha, t)[2]) for t in np.linspace(0, math.pi / 2, 400)]
    assert got[0] < 1e-9
    assert math.isclose(got[-1], 2 * alpha, abs_tol=1e-9)
    assert max(np.diff(got)) < 0.01  # неперервно, без стрибків


def test_even_dimension_is_not_simple():
    # −E лежить в SO_n при парному n і комутує з усім
    for n in (4, 6, 8):
        assert np.linalg.det(-np.eye(n)) == pytest.approx(1)
    for n in (3, 5, 7):
        assert np.linalg.det(-np.eye(n)) == pytest.approx(-1)


# ── Вправа про кубик, задачі ────────────────────────────────────────────────────────────────


def test_exercise_rubik_factors():
    order = math.factorial(8) * 3**7 * math.factorial(12) * 2**11 // 2
    assert order == 43252003274489856000
    a8, a12 = math.factorial(8) // 2, math.factorial(12) // 2
    assert a8 * a12 * 3**7 * 2**12 == order


def test_task_shuffles():
    r, s = G.flip(), G.monge()
    group = G.close([r, s])
    assert len(group) == 95040 == 12 * 11 * 10 * 9 * 8
    fixed = np.bincount(G.fixed_points(group), minlength=13)
    assert fixed[5:12].sum() == 0
    assert fixed[12] == 1
    # п'ять карт визначають решту: усі образи п'ятірки різні
    assert len(np.unique(group[:, :5] @ 12 ** np.arange(5))) == 95040
    # перші п'ять моментів — як у випадкового тасування (числа Белла)
    f = G.fixed_points(group).astype(int)
    assert [int((f**k).sum()) // 95040 for k in range(1, 7)] == [1, 2, 5, 15, 52, 209]
    # простота: класи лишають індекси 2 і 3, а твірні порядків 11 і 5 їх виключають
    assert G.union_orders(G.class_sizes(group, [r, s])) == {1, 31680, 47520, 95040}
    assert cycle_type(s) == (11, 1)
    word = r
    for _ in range(4):
        word = mul(word, s)
    assert cycle_type(word) == (5, 5, 1, 1)


def test_task_hamming():
    code, lines, group = G.hamming_code(), G.fano_lines(), G.fano_group()
    assert (len(code), len(lines), len(group)) == (16, 7, 168)
    assert {w for w in code if sum(w) == 3} == {
        tuple(int(k in t) for k in range(1, 8)) for t in lines
    }
    for p in random.Random(0).sample(group, 20):
        assert {tuple(w[p[i]] for i in range(7)) for w in code} == code
    assert len({(p[0], p[1]) for p in group}) == 42  # будь-яка пара — в будь-яку
    assert G.union_orders([len(c) for c in conjugacy_classes(group)]) == {1, 168}

    def lost(erased):  # чи є ненульове слово коду лише на стертих місцях
        return any(any(w) and all(k in erased for k, b in enumerate(w) if b) for w in code)

    bad = [sum(lost(set(e)) for e in itertools.combinations(range(7), k)) for k in range(8)]
    assert bad == [0, 0, 0, 7, 35, 21, 7, 1]
    p = 0.01
    risk = sum(b * p**k * (1 - p) ** (7 - k) for k, b in enumerate(bad))
    assert risk == pytest.approx(7.06e-6, rel=0.01)


def test_task_gates():
    levels = G.gate_words(6)
    assert [len(x) for x in levels] == [24] + [72 * 2**k for k in range(6)]
    rho = G.angle(G.GATE_T @ G.GATE_H)
    x = 2 * math.cos(rho)
    assert 2 * x * x + 4 * x + 1 == pytest.approx(
        0, abs=1e-12
    )  # не цілий алгебраїчний ⇒ кут несумірний з π
    # степені одного слова підходять до будь-якого кута навколо своєї осі
    turns = np.sort(np.arange(1, 2000) * rho % (2 * math.pi))
    assert np.diff(turns).max() < 0.02
    ball = lambda eps: (eps - math.sin(eps)) / math.pi  # noqa: E731
    need = next(t for t in range(200) if 24 * (3 * 2**t - 2) * 1e-30 / (6 * math.pi) >= 1)
    assert need == 98
    assert ball(0.01) == pytest.approx(0.01**3 / (6 * math.pi), rel=1e-4)


@settings(max_examples=60, deadline=None)
@given(st.floats(0.01, 6.2), st.floats(0, 0.5))
def test_task_echo(alpha, delta):
    s = axis_rotation(np.array([0, 0, 1.0]), alpha)
    g = axis_rotation(np.array([math.cos(delta), 0, math.sin(delta)]), math.pi)
    rho = G.echo_residue(alpha, delta)
    assert math.isclose(G.angle(g @ s @ g @ s), min(rho, 2 * math.pi - rho), abs_tol=1e-6)
    assert rho <= 4 * delta + 1e-12
