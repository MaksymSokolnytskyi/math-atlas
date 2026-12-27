"""Гл. 10 §6 Вінберга (с. 465–471): розширення Галуа, сепарабельність, кругові поля; задачі нотатки."""

import itertools
import math
import random

import numpy as np
import pytest

from mathkit.core import galois as G
from mathkit.core import polynomials as P
from mathkit.core.group_actions import cycle_type
from mathkit.core.groups import generate, identity, mul

# ── Теорема 1, лема 1, приклади ─────────────────────────────────────────────────────────────


def test_prop1_counts_cube_root():
    """∛2: із трьох коренів у дійсному полі Q(∛2) лежить один; у полі розкладу — всі три."""
    roots = [2 ** (1 / 3) * np.exp(2j * np.pi * k / 3) for k in range(3)]
    assert sum(abs(r.imag) < 1e-12 for r in roots) == 1
    # поле розкладу: образ (∛2, ω) — 3 · 2 способи, і кожен дає іншу перестановку коренів
    omega = np.exp(2j * np.pi / 3)
    perms = set()
    for k in range(3):
        for e in (1, 2):
            image = [roots[k] * omega ** (e * j) for j in range(3)]
            perms.add(tuple(int(np.argmin([abs(z - r) for r in roots])) for z in image))
    assert len(perms) == 6


def test_lemma1_fails_over_finite_field():
    plane = set(itertools.product((0, 1), repeat=2))
    lines = [{(0, 0), v} for v in plane if v != (0, 0)]
    assert set().union(*lines) == plane


def test_prop2_separable():
    # (f, f′) = 1 ⇔ немає кратних коренів; за модулем 5 многочлен x⁵ − x − 1 сепарабельний
    assert G.factor_type([-1, -1, 0, 0, 0, 1], 5) == (5,)
    assert G.factor_type([1, 2, 1], 7) is None  # (x + 1)²
    assert G.factor_type([-2, 0, 0, 1], 3) is None  # x³ − 2 = (x − 2)³ mod 3


def test_factor_type_against_roots():
    rng = random.Random(6)
    for _ in range(200):
        p = rng.choice([2, 3, 5, 7, 11, 13])
        f = [rng.randrange(p) for _ in range(5)] + [1]
        t = G.factor_type(f, p)
        if t is not None:
            assert sum(t) == 5
            assert t.count(1) == len(P.roots_fp(f, p))


def test_example2_frobenius():
    # в F₁₆ піднесення до квадрата — автоморфізм порядку 4, нерухомі лише 0 і 1
    sq = lambda x: G.EXP[2 * G.LOG[x] % 15] if x else 0  # noqa: E731
    field = range(16)
    assert all(sq(x ^ y) == sq(x) ^ sq(y) for x in field for y in field)
    assert [x for x in field if sq(x) == x] == [0, 1]
    assert all(sq(sq(sq(sq(x)))) == x for x in field)
    assert any(sq(sq(x)) != x for x in field)


@pytest.mark.parametrize("n", range(1, 41))
def test_example3_cyclotomic(n):
    f = G.cyclotomic(n)
    assert len(f) - 1 == len(G.units(n))
    for k in range(1, n + 1):
        value = sum(c * np.exp(2j * np.pi * k * j / n) for j, c in enumerate(f))
        assert (abs(value) < 1e-7) == (math.gcd(k, n) == 1)


def test_example3_relations_survive():
    places = [1, 5, 6, 12, 16, 18, 24, 25]
    zero = [k for k in range(1, 31) if abs(G.root_sum(places, 30, k)) < 1e-9]
    assert zero == G.units(30)


def test_example4_cubic():
    for f, square in (
        ([1, -3, 0, 1], True),
        ([-1, -2, 1, 1], True),
        ([-1, -1, 0, 1], False),
        ([-2, 0, 0, 1], False),
    ):
        d = P.discriminant([int(c) for c in f])
        root = math.isqrt(max(int(d), 0))
        assert (d > 0 and root * root == d) == square
        types = set(G.type_frequencies(f, 500))
        assert ((2, 1) in types) != square  # транспозиція є ⇔ група S₃


# ── Задачі ──────────────────────────────────────────────────────────────────────────────────


@pytest.mark.parametrize("n", [5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 18])
def test_task_centrifuge(n):
    s = G.semigroup(G.prime_divisors(n), n)
    assert G.balanced_counts(n) == {k for k in range(n + 1) if k in s and n - k in s}


def test_task_centrifuge_answers():
    assert G.balanced_counts(7) == {0, 7}
    assert set(range(13)) - G.balanced_counts(12) == {1, 11}
    odd = {5, 6, 12, 18, 24, 25}
    assert G.is_balanced(odd, 30)
    for p in (2, 3, 5):  # немає жодного правильного p-кутника
        assert not any({(a + 30 // p * j) % 30 for j in range(p)} <= odd for a in range(30))


def test_task_period():
    c7, c9 = G.cycles(3)
    for orbit, f in ((c7, [-1, -2, 1, 1]), (c9, [1, -3, 0, 1])):
        for a, b in itertools.pairwise([*orbit, orbit[0]]):
            assert G.step(a) == pytest.approx(b)
            assert sum(c * a**k for k, c in enumerate(f)) == pytest.approx(0, abs=1e-9)
        assert abs(math.prod(2 * x for x in orbit)) == pytest.approx(8)
    # тотожність: (x − 2)(x + 1)·(два кубічні) = третя ітерація − x
    left = [1]
    for g in ([-2, 1], [1, 1], [-1, -2, 1, 1], [1, -3, 0, 1]):
        left = P.mul(left, g)
    it = [0, 1]
    for _ in range(3):
        it = P.sub(P.mul(it, it), [2])
    assert list(left) == list(P.sub(it, [0, 1]))
    assert [len(G.cycles(p)) for p in (3, 5, 7)] == [(2**p - 2) // p for p in (3, 5, 7)]


def test_task_groups():
    five = (1, 2, 3, 4, 0)
    cases = [
        ([-1, -1, 0, 0, 0, 1], [five, (1, 0, 2, 3, 4)], 120),
        ([16, 20, 0, 0, 0, 1], [five, (1, 2, 0, 3, 4)], 60),
        ([-2, 0, 0, 0, 0, 1], [five, (0, 2, 4, 1, 3)], 20),
        ([12, -5, 0, 0, 0, 1], [five, (0, 4, 3, 2, 1)], 10),
        ([1, 3, -3, -4, 1, 1], [five], 5),
    ]
    for f, gens, order in cases:
        group = generate(gens, mul, identity(5))
        assert len(group) == order
        freq = G.type_frequencies(f, 6000)
        total = sum(freq.values())
        kinds = [cycle_type(g) for g in group]
        assert set(freq) <= set(kinds)  # чужих типів немає зовсім
        for t in set(kinds):
            assert freq[t] / total == pytest.approx(kinds.count(t) / order, abs=0.045)
    for a, b, square in ((-1, -1, False), (20, 16, True), (0, -2, False), (-5, 12, True)):
        d = 256 * a**5 + 3125 * b**4
        assert (math.isqrt(d) ** 2 == d) == square


def test_exercise_x4_plus_1():
    # незвідний над Q, але розкладається за кожним простим модулем
    assert (4,) not in G.type_frequencies([1, 0, 0, 0, 1], 5000)
    assert G.cyclotomic(8) == [1, 0, 0, 0, 1]


def test_task_bch():
    assert G.bch_generator() == [1, 0, 0, 0, 1, 0, 1, 1, 1]
    words = [G.bch_encode(b) for b in itertools.product((0, 1), repeat=7)]
    assert min(sum(w) for w in words if any(w)) == 5
    for w in words[::9]:
        assert all(G.syndrome(w, k) == 0 for k in (1, 2, 3, 4))
        for places in itertools.combinations(range(15), 2):
            hit = [c ^ (j in places) for j, c in enumerate(w)]
            assert G.bch_correct(hit) == w
            assert G.syndrome(hit, 2) == G.EXP[2 * G.LOG[G.syndrome(hit, 1)] % 15]
