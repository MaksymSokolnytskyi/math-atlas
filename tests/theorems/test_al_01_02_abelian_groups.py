"""Вінберг, гл. 1 §2 — абелеві групи й підгрупи як тести; відповіді задач нотатки al.01.02.

Висновки — на випадкових даних (hypothesis), умови — контрприкладами: прибираємо аксіому, і висновок
ламається на конкретному свідку.
"""

from __future__ import annotations

import itertools
import math
from fractions import Fraction

import numpy as np
import pytest
from hypothesis import given
from hypothesis import strategies as st

from mathkit.core import groups as G
from mathkit.core import structures as S

moduli = st.integers(1, 40)


def zmod2(p: int) -> S.Magma:
    """ℤ/p × ℤ/p з покоординатним додаванням."""
    return S.Magma.of(
        list(itertools.product(range(p), repeat=2)),
        lambda u, v: ((u[0] + v[0]) % p, (u[1] + v[1]) % p),
    )


# ── Означення 1 і найпростіші наслідки (с. 14) ─────────────────────────────


@given(moduli)
def test_zmod_is_abelian_group(n):
    """ℤ/n з додаванням задовольняє всі чотири аксіоми Вінберга."""
    assert S.is_abelian_group(S.zmod_add(n))


@given(moduli)
def test_units_form_multiplicative_abelian_group(n):
    """Означення 1′: (ℤ/n)* — мультиплікативна абелева група (аналог прикладу 5)."""
    assert S.is_abelian_group(S.zmod_mul(n, units_only=True))


@given(moduli, st.data())
def test_equation_has_unique_solution(n, data):
    """Наслідок 3: x + a = b має єдиний розв'язок, і це b + (−a)."""
    m = S.zmod_add(n)
    a, b = data.draw(st.integers(0, n - 1)), data.draw(st.integers(0, n - 1))
    assert S.solutions(m, a, b) == [(b - a) % n]


@given(moduli)
def test_zero_and_negatives_unique(n):
    """Наслідки 1–2: правий нуль єдиний, протилежний до кожного — єдиний."""
    m = S.zmod_add(n)
    assert S.right_identities(m) == [0]
    for a in m.elements:
        assert [b for b in m.elements if m(a, b) == 0] == [(-a) % n]


def test_subtraction_is_not_associative():
    """Віднімання — операція на ℤ, у якої є правий нуль (a − 0 = a) і «протилежні» (a − a = 0),
    але немає комутативності й асоціативності: тож аксіоми 1–2 не випливають з 3–4."""
    m = S.Magma.of(range(5), lambda a, b: (a - b) % 5)
    w = S.vinberg_axioms(m)
    assert w["zero"] is None and w["neg"] is None
    assert w["comm"] is not None and w["assoc"] is not None


# ── Контрприклад на кожну аксіому ──────────────────────────────────────────

# e, a, b: e — нуль, a∘a = a∘b = b∘b = e. Комутативна, з нулем і протилежними, не асоціативна.
NON_ASSOC = S.Magma.of(
    "eab", lambda x, y: y if x == "e" else x if y == "e" else "e"
)  # fmt: skip


def test_without_associativity_negative_is_not_unique():
    """Крок «протилежний єдиний» використовує асоціативність. Без неї: у a два протилежні,
    а рівняння x + a = e має два розв'язки."""
    w = S.vinberg_axioms(NON_ASSOC)
    assert w["comm"] is None and w["zero"] is None and w["neg"] is None
    assert w["assoc"] is not None
    assert [y for y in "eab" if NON_ASSOC("a", y) == "e"] == ["a", "b"]
    assert S.solutions(NON_ASSOC, "a", "e") == ["a", "b"]
    assert S.solutions(NON_ASSOC, "a", "a") == ["e"]
    assert S.solutions(NON_ASSOC, "a", "b") == []


def test_without_zero_positive_integers():
    """(ℤ_{>0}, +): комутативна й асоціативна, але нуля немає."""
    m = S.Magma.of(range(1, 6), lambda a, b: min(a + b, 5))  # обрізаємо, щоб таблиця була скінченна
    assert S.right_identities(m) == []
    assert all(a + e != a for a in range(1, 100) for e in range(1, 100))


def test_without_negatives_nonnegative_integers():
    """(ℤ₊, +) — Вінбергів приклад: замкнена в ℤ, нуль є, протилежного до 1 немає."""
    assert not any(1 + b == 0 for b in range(0, 1000))


def test_without_commutativity_s3():
    """S₃ задовольняє 2–4, але не 1: група, не абелева."""
    from mathkit.core.groups import mul, symmetric_group

    els = symmetric_group(3)
    m = S.Magma.of(els, mul)
    w = S.vinberg_axioms(m)
    assert w["assoc"] is None and w["zero"] is None and w["neg"] is None
    assert w["comm"] is not None


def test_one_sided_axioms_need_commutativity():
    """Без комутативності «правий нуль + лівий обернений» не дають групи: a∘b = a."""
    m = S.left_zero("abc")
    assert m.associative()
    assert S.right_identities(m) == ["a", "b", "c"]  # кожен елемент — правий нуль
    e = "a"
    assert all(any(m(x, a) == e for x in m.elements) for a in m.elements)  # лівий обернений є
    assert not m.is_group() and not m.latin()
    assert S.solutions(m, "a", "b") == ["b"] and S.solutions(m, "b", "b") == ["b"]


@given(moduli)
def test_right_axioms_with_commutativity_are_two_sided(n):
    """З комутативністю правий нуль — двобічний, правий протилежний — двобічний."""
    m = S.zmod_add(n)
    assert m.identity() == S.right_identities(m)[0]
    assert m.inverses() is not None


# ── Узагальнена асоціативність ─────────────────────────────────────────────


@pytest.mark.parametrize("n", range(1, 9))
def test_number_of_bracketings_is_catalan(n):
    assert len(S.bracketings(n)) == S.catalan(n - 1)


@given(st.integers(2, 7), st.lists(st.integers(0, 11), min_size=7, max_size=7))
def test_general_associativity(n, xs):
    """Усі розстановки дужок дають одне значення — і в неабелевій групі теж (порядок не міняємо)."""
    perms = G.symmetric_group(4)
    values = [perms[x % len(perms)] for x in xs]
    assert len({S.evaluate(t, G.mul, values) for t in S.bracketings(n)}) == 1


def test_bracketings_differ_without_associativity():
    """Для віднімання 5 розстановок a−b−c−d дають різні числа: асоціативність суттєва."""
    vals = {S.show(t): S.evaluate(t, lambda a, b: a - b, [1, 2, 4, 8]) for t in S.bracketings(4)}
    assert vals == {"a(b(cd))": -5, "a((bc)d)": 11, "(ab)(cd)": 3, "(a(bc))d": -5, "((ab)c)d": -13}
    # дві розстановки збігаються тотожно: a − (b − (c − d)) = (a − (b − c)) − d = a − b + c − d


@pytest.mark.parametrize("n", range(2, 8))
def test_every_bracketing_reaches_left_comb(n):
    """Доведення узагальненої асоціативності: від будь-якої розстановки до лівої гребінки
    ≤ n − 2 кроків (кожен крок подовжує лівий хребет)."""
    dist = S.rotation_distances(n, S.left_comb(n))
    assert len(dist) == S.catalan(n - 1)
    assert max(dist.values()) == n - 2


# ── Підгрупи (означення 2, зауваження 1) ───────────────────────────────────


@pytest.mark.parametrize("n", range(1, 11))
def test_finite_closed_nonempty_subsets_are_subgroups(n):
    """У скінченній групі непорожня замкнена підмножина — підгрупа (вправа 2)."""
    m = S.zmod_add(n)
    for s in S.closed_subsets(m):
        assert S.is_subgroup_of(m, s)


def test_closed_but_not_subgroup_needs_infinity():
    """ℤ₊ замкнена щодо + в ℤ, але не підгрупа: у нескінченній групі замкненості мало."""
    sample = range(0, 50)
    assert all(a + b >= 0 for a in sample for b in sample)
    assert -1 not in sample


def test_remark_1_nonempty_replaces_zero():
    """Зауваження 1: з 1) і 2) та непорожності випливає 0 ∈ B; без непорожності — ∅."""
    m = S.zmod_add(6)
    empty: set[int] = set()
    assert all(m(x, y) in empty for x in empty for y in empty)  # ∅ замкнена й «з протилежними»
    assert 0 not in empty
    for b in S.closed_subsets(m):
        assert 0 in b


def test_union_of_subgroups_is_not_subgroup():
    """2ℤ ∪ 3ℤ не замкнена: 2 + 3 = 5 (вправа 3)."""
    assert 5 % 2 and 5 % 3


@given(st.integers(-200, 200), st.integers(-200, 200))
def test_subgroup_of_z_generated_by_two(a, b):
    """aℤ + bℤ = gcd(a, b)ℤ (теорема про підгрупи ℤ, Безу)."""
    g = math.gcd(a, b)
    combos = {a * x + b * y for x in range(-30, 31) for y in range(-30, 31)}
    assert all(c % g == 0 for c in combos) if g else combos == {0}
    if g and abs(a) + abs(b) <= 60:
        assert g in combos


# ── Підгрупи ℝ: циклічні або щільні ────────────────────────────────────────


@pytest.mark.parametrize("alpha", [math.sqrt(2), math.pi, (1 + math.sqrt(5)) / 2])
def test_irrational_orbit_is_dense(alpha):
    """ℤ + αℤ щільна для ірраціонального α: найбільша дірка на колі → 0."""
    gaps = [G.max_gap(G.fractional_orbit(alpha, n)) for n in (10, 100, 1000, 10000)]
    assert gaps == sorted(gaps, reverse=True) and gaps[-1] < 1e-2
    # швидкість залежить від арифметики α: π ≈ 355/113 «майже раціональне», дірки тануть повільно;
    # золотий перетин — найгірше наближуване число, точки найрівномірніші (теорема трьох проміжків)
    if alpha == (1 + math.sqrt(5)) / 2:
        assert gaps[-1] * 10000 < 3
    if alpha == math.pi:
        assert gaps[-1] * 10000 > 50  # дірка в 30 разів більша, ніж у золотого перетину


@pytest.mark.parametrize("p,q", [(2, 5), (3, 7), (1, 1)])
def test_rational_orbit_is_cyclic(p, q):
    """ℤ + (p/q)ℤ = (1/q)ℤ: орбіта на колі — рівно q точок."""
    pts = {Fraction(k * p, q) % 1 for k in range(100)}
    assert pts == {Fraction(j, q) for j in range(q)}


# ── Задачі ─────────────────────────────────────────────────────────────────


def test_problem_1_subgroups_of_z36():
    """Задача 1: ℤ/36 має 9 підгруп (по одній на дільник), 12 твірних, 2 елементи порядку 6."""
    n = 36
    m = S.zmod_add(n)
    # кожна підгрупа ℤ/n циклічна, але перевіряємо чесно: усі ⟨a, b⟩ — серед dℤ/36
    subs = {S.generated(m, [a, b]) for a in range(n) for b in range(a, n)}
    assert subs == set(G.zmod_subgroups(n).values())
    assert len(subs) == 9
    assert {a for a in range(n) if G.zmod_generated(n, a) == frozenset(range(n))} == {
        a for a in range(n) if math.gcd(a, n) == 1
    }
    assert G.euler_phi(n) == 12
    assert [a for a in range(n) if G.add_order(a, n) == 6] == [6, 30]
    # ⟨a⟩ = ⟨gcd(a, n)⟩ — підгрупа визначається НСД
    for a in range(n):
        assert G.zmod_generated(n, a) == G.zmod_subgroups(n)[math.gcd(a, n)]


@pytest.mark.parametrize("n", range(1, 31))
def test_problem_1_general_n(n):
    """Загалом: підгрупи ℤ/n ↔ дільники n (повний перебір підмножин — для n ≤ 10)."""
    if n <= 10:
        assert set(S.subgroups(S.zmod_add(n))) == set(G.zmod_subgroups(n).values())
    assert {G.zmod_generated(n, a) for a in range(n)} == set(G.zmod_subgroups(n).values())


def test_problem_2_lattice():
    """Задача 2: ⟨(3,1), (1,3), (5,7)⟩ = {(x, y) : y ≡ 3x (mod 8)}, індекс 8."""
    vs = [(3, 1), (1, 3), (5, 7)]
    hnf = G.lattice_hnf(vs)
    assert hnf == ((1, 3), (0, 8))
    assert G.lattice_index(vs) == 8
    box = list(itertools.product(range(-12, 13), repeat=2))
    lat = {v for v in box if G.in_lattice(v, hnf)}
    assert lat == {(x, y) for x, y in box if (y - 3 * x) % 8 == 0}
    # (3,1) і (1,3) самі вже породжують B: det = 8
    assert G.lattice_hnf(vs[:2]) == hnf
    # 8 класів, представники (0, 0…7)
    assert {G.lattice_coset(v, hnf) for v in box} == {(0, r) for r in range(8)}


@given(st.lists(st.tuples(st.integers(-9, 9), st.integers(-9, 9)), min_size=2, max_size=4))
def test_hnf_spans_same_lattice(vs):
    """Форма Ерміта породжує ту саму підгрупу, а індекс = НСД мінорів = a·d."""
    if G.lattice_index(vs) == 0:
        return
    hnf = G.lattice_hnf(vs)
    (a, _), (_, d) = hnf
    assert a * d == abs(G.lattice_index(vs))
    assert all(G.in_lattice(v, hnf) for v in vs)
    # і навпаки: базисні вектори — цілі комбінації vs (перевіряємо через індекс підгрупи vs ∪ hnf)
    assert abs(G.lattice_index([*vs, *hnf])) == a * d


@pytest.mark.parametrize("p", [2, 3, 5, 7])
def test_problem_3_subgroups_of_zp_squared(p):
    """Задача 3: у ℤ/p × ℤ/p рівно p + 3 підгрупи: 0, p + 1 прямих, уся група."""
    m = zmod2(p)
    els = m.elements
    subs = {S.generated(m, [x, y]) for i, x in enumerate(els) for y in els[i:]}
    assert len(subs) == p + 3
    assert sorted(len(s) for s in subs) == [1] + [p] * (p + 1) + [p * p]


def test_problem_4_sum_of_periodic_functions():
    """Задача 4: f = sin x + sin √2x не періодична; f'' + f = −sin √2x, f'' + 2f = sin x."""
    x = np.linspace(-20, 20, 4001)
    f = np.sin(x) + np.sin(math.sqrt(2) * x)
    f2 = -np.sin(x) - 2 * np.sin(math.sqrt(2) * x)
    assert np.allclose(f2 + f, -np.sin(math.sqrt(2) * x))
    assert np.allclose(f2 + 2 * f, np.sin(x))
    # для T = 2πk відхилення sup|f(x+T) − f(x)| = 2|sin(√2 πk)| — ніколи не 0, але як завгодно мале
    k = np.arange(1, 20001)
    dev = 2 * np.abs(np.sin(math.sqrt(2) * math.pi * k))
    assert dev.min() > 0 and dev.min() < 1e-3
    # чисельна перевірка формули для k = 29
    t = 2 * math.pi * 29
    ff = lambda s: np.sin(s) + np.sin(math.sqrt(2) * s)  # noqa: E731
    xs = np.linspace(0, 200, 200001)
    assert abs(np.max(np.abs(ff(xs + t) - ff(xs))) - dev[28]) < 1e-3


def test_problem_4_periods_form_subgroup():
    """Періоди функції — підгрупа ℝ: для sin(2πx/3) це 3ℤ (перевірка на зразку)."""
    f = lambda s: np.sin(2 * math.pi * s / 3)  # noqa: E731
    xs = np.linspace(0, 10, 1001)
    periods = [t for t in np.arange(-12, 12.5, 0.5) if np.allclose(f(xs + t), f(xs), atol=1e-9)]
    assert periods == [t for t in np.arange(-12, 12.5, 0.5) if t % 3 == 0]


def test_problem_5_bracketings():
    """Задача 5: 14 розстановок дужок у a+b+c+d+e; граф — 21 ребро; діаметр 4."""
    trees = S.bracketings(5)
    assert len(trees) == 14
    assert sum(len(S.rotations(t)) for t in trees) == 2 * 21
    assert S.rotation_diameter(5) == 4
    # гребінки зліва і справа — лише на відстані 3
    assert S.rotation_distances(5, S.left_comb(5))[trees[0]] == 3
    far = {
        frozenset((S.show(a), S.show(b)))
        for a in trees
        for b, k in S.rotation_distances(5, a).items()
        if k == 4
    }
    assert len(far) == 4
    assert frozenset(("(ab)(c(de))", "(a((bc)d))e")) in far


def test_problem_6_cyclic_units():
    """Задача 6: (ℤ/n)* циклічна для n ≤ 30 рівно для цих n — і це збігається з критерієм Гаусса."""
    cyclic = [n for n in range(1, 31) if G.units_cyclic(n)]
    assert cyclic == [1, 2, 3, 4, 5, 6, 7, 9, 10, 11, 13, 14, 17, 18, 19, 22, 23, 25, 26, 27, 29]
    assert all(G.units_cyclic(n) == G.gauss_cyclic(n) for n in range(1, 301))
    # (ℤ/8)*: кожен квадрат = 1, тому не ізоморфна ℤ/4 (принцип перенесення)
    assert all(a * a % 8 == 1 for a in G.units(8))
    assert not S.isomorphic(S.zmod_mul(8, units_only=True), S.zmod_add(4))
    assert S.isomorphic(S.zmod_mul(5, units_only=True), S.zmod_add(4))
    assert G.primitive_roots(9) == [2, 5]
