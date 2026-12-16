"""Вінберг, гл. 4 §3 — циклічні групи.

Висновки — hypothesis на Sₙ, ℤ/n, (ℤ/n)*, ℂ*, GL₂(ℤ); умови — контрприклади
(незалежність циклів, нециклічні групи, нескінченні порядки).
"""

from __future__ import annotations

import cmath
import itertools
import math
from fractions import Fraction

import numpy as np
from hypothesis import given, settings
from hypothesis import strategies as st

from mathkit.core import groups as G

perms = st.integers(1, 8).flatmap(lambda n: st.permutations(range(n)).map(tuple))
mods = st.integers(1, 60)


def zmod_add(n):
    return lambda a, b: (a + b) % n


# ── степені й формула (7) ─────────────────────────────────────────────────────


@given(perms, st.integers(-12, 12), st.integers(-12, 12))
def test_power_law_7(p, k, m):
    e = G.identity(len(p))

    def pw(j):
        return G.power(p, j, G.mul, e, G.inv)

    assert G.mul(pw(k), pw(m)) == pw(k + m)  # (7) у всіх знакових випадках
    assert pw(k * m) == G.power(pw(k), m, G.mul, e, G.inv)
    assert G.inv(pw(k)) == pw(-k)


# ── пропозиція 1 і наслідок ──────────────────────────────────────────────────


@given(perms, st.integers(-40, 40), st.integers(-40, 40))
def test_prop1_order(p, k, m):
    e = G.identity(len(p))
    n = G.element_order(p, G.mul, e)
    assert (G.power(p, k, G.mul, e, G.inv) == e) == (k % n == 0)
    assert (G.power(p, k, G.mul, e, G.inv) == G.power(p, m, G.mul, e, G.inv)) == ((k - m) % n == 0)
    sub = G.cyclic_subgroup(p, G.mul, e)
    assert len(sub) == len(set(sub)) == n  # (8): n різних елементів


def test_infinite_order_counterexample():
    # у нескінченній групі порядок може бути ∞: 2 ∈ ℚ*, t₁ ∈ Trans ℝ
    assert G.element_order(Fraction(2), lambda a, b: a * b, Fraction(1), limit=200) is None
    assert G.element_order(1, lambda a, b: a + b, 0, limit=200) is None
    # ord e = 1, у решти > 1
    assert G.element_order(G.identity(4), G.mul, G.identity(4)) == 1


def test_example1_characteristic():
    # характеристика поля ℤ/p — адитивний порядок будь-якого ненульового елемента
    for p in (2, 3, 5, 7, 11, 13):
        assert {G.add_order(a, p) for a in range(1, p)} == {p}
    # для ℤ/n із складеним n (не поле) порядки різні: 2 в ℤ/6 має порядок 3
    assert G.add_order(2, 6) == 3 and G.add_order(1, 6) == 6


# ── приклад 2: цикли ─────────────────────────────────────────────────────────


def test_example2_vinberg_sigma():
    s = G.two_row((1, 2, 3, 4, 5, 6, 7, 8), (5, 6, 7, 4, 8, 3, 2, 1))
    # (2637)(158) у нумерації з 1
    cyc = {tuple(i + 1 for i in c) for c in G.perm_cycles(s)}
    assert cyc == {(1, 5, 8), (2, 6, 3, 7)}
    assert G.perm_order(s) == 12 == G.element_order(s, G.mul, G.identity(8))
    assert s == G.cycle_perm(8, (1, 5, 2, 6), (0, 4, 7))


@given(perms)
def test_cycle_decomposition_and_lcm(p):
    n = len(p)
    cycles = G.perm_cycles(p)
    # цикли незалежні (непересічні), їхній добуток у будь-якому порядку — p
    flat = [i for c in cycles for i in c]
    assert len(flat) == len(set(flat))
    for order in itertools.permutations(cycles):
        assert G.cycle_perm(n, *order) == p
    assert G.perm_order(p) == G.element_order(p, G.mul, G.identity(n))


def test_lcm_needs_independent_cycles():
    # (12)(23) — не незалежні: добуток — 3-цикл порядку 3, а не НСК(2, 2) = 2
    a, b = G.cycle_perm(3, (0, 1)), G.cycle_perm(3, (1, 2))
    assert G.perm_order(G.mul(a, b)) == 3
    assert G.mul(a, b) != G.mul(b, a)


def test_problem1_landau_bound():
    for n in range(1, 41):
        g = G.landau(n)
        assert g <= math.exp(n / math.e)
    # перебором по S₇: максимум порядків — g(7) = 12
    assert max(G.perm_order(p) for p in G.symmetric_group(7)) == G.landau(7) == 12
    # межа e^{n/e} дуже груба: ln g(n) ~ √(n ln n)
    assert G.landau(40) < math.exp(40 / math.e) / 50


# ── приклад 3, задача 2: ℂ* ──────────────────────────────────────────────────


@given(st.integers(1, 30), st.integers(0, 60))
def test_example3_roots_of_unity_finite_order(n, k):
    c = cmath.exp(2j * math.pi * k / n)
    m = n // math.gcd(n, k)
    assert abs(c**m - 1) < 1e-9
    assert all(abs(c**j - 1) > 1e-9 for j in range(1, m))


def test_problem2_arctan_34_incommensurable():
    # c = (4 + 3i)/5, |c| = 1, arg c = arctg(3/4). Якби cⁿ = 1, то (4 + 3i)ⁿ = 5ⁿ у ℤ[i].
    # Гомоморфізм ℤ[i] → 𝔽₅, i ↦ 3 (3² = −1): 4 + 3i ↦ 13 ≡ 3, 5 ↦ 0, а 3ⁿ ≢ 0.
    assert (3 * 3) % 5 == (-1) % 5
    assert (4 + 3 * 3) % 5 == 3
    a, b = 1, 0  # (4 + 3i)ⁿ = a + bi
    for n in range(1, 200):
        a, b = 4 * a - 3 * b, 3 * a + 4 * b
        assert (a, b) != (5**n, 0)
        assert (a + 3 * b) % 5 == pow(3, n, 5) != 0


def test_infinite_order_on_circle_and_off():
    c = complex(4, 3) / 5
    assert G.element_order(c, lambda x, y: x * y, 1, limit=500) is None
    # |c| ≠ 1 — степені тікають від кола
    assert abs((1.01 + 0j) ** 500) > 100


# ── приклад 4: рухи скінченного порядку ─────────────────────────────────────


@given(st.integers(1, 12), st.integers(0, 11), st.floats(-3, 3), st.floats(-3, 3))
def test_example4_finite_order_motion(n, k, px, py):
    # поворот на 2πk/n навколо o = (1, 2): точки p, φp, … φⁿ⁻¹p мають центр ваги o
    o = np.array([1.0, 2.0])
    r = G.o2(2 * math.pi * k / n)

    def phi(x):
        return r @ (x - o) + o

    pts = [np.array([px, py])]
    for _ in range(n - 1):
        pts.append(phi(pts[-1]))
    assert np.allclose(phi(pts[-1]), pts[0], atol=1e-8)
    assert np.allclose(phi(np.mean(pts, axis=0)), np.mean(pts, axis=0), atol=1e-8)


def test_translation_has_infinite_order():
    # перенесення ≠ id не має скінченного порядку: центра ваги немає
    assert G.element_order(0.5, lambda a, b: a + b, 0.0, limit=500) is None


# ── приклад 5: матриця порядку 6 ─────────────────────────────────────────────


def test_example5_matrix_order_6():
    a = np.array([[0, -1], [1, 1]])
    a2 = a @ a
    assert np.array_equal(a2, [[-1, -1], [1, 0]])
    assert np.array_equal(a2 @ a, -np.eye(2, dtype=int))
    assert G.int_matrix_order(a) == 6
    # характеристичний многочлен x² − x + 1: власні числа — первісні корені 6-го степеня
    ev = np.linalg.eigvals(a)
    assert all(abs(abs(cmath.phase(z)) - math.pi / 3) < 1e-9 for z in ev)


def test_example5_random_matrix_infinite_order():
    rng = np.random.default_rng(0)
    for _ in range(200):
        m = rng.normal(size=(2, 2))
        x = np.eye(2)
        for _ in range(30):
            x = x @ m
            assert not np.allclose(x, np.eye(2), atol=1e-6)


# ── пропозиція 2 (9), пропозиція 3, теореми 1–2 ──────────────────────────────


@given(mods, st.integers(0, 200))
def test_prop2_order_of_power(n, k):
    assert G.add_order(k % n, n) == n // math.gcd(n, k)


@given(perms, st.integers(0, 30))
def test_prop2_in_sn(p, k):
    e = G.identity(len(p))
    n = G.element_order(p, G.mul, e)
    assert G.element_order(G.power(p, k, G.mul, e, G.inv), G.mul, e) == n // math.gcd(n, k)


@given(mods)
def test_prop3_generators(n):
    gens = [k for k in range(n) if len(G.zmod_generated(n, k)) == n]
    assert gens == [k for k in range(n) if math.gcd(k, n) == 1] or (n == 1 and gens == [0])
    assert len(gens) == G.euler_phi(n)


def test_example9_primitive_12th_roots():
    eps = [cmath.exp(2j * math.pi * k / 12) for k in range(12)]
    prim = [
        k
        for k in range(12)
        if G.element_order(k, lambda a, b: (a + b) % 12, 0) == 12  # ε_k ↔ k ∈ ℤ₁₂
    ]
    assert prim == [1, 5, 7, 11]
    assert all(abs(eps[k] ** 12 - 1) < 1e-9 for k in prim)


@given(mods, st.integers(0, 59))
def test_theorem1_iso_to_zn(n, k):
    # ⟨g⟩ порядку n: k ↦ gᵏ — ізоморфізм ℤₙ → ⟨g⟩; тут g — n-цикл у Sₙ
    g = G.cycle_perm(n, tuple(range(n))) if n > 1 else (0,)
    e = G.identity(n)
    f = {j: G.power(g, j, G.mul, e, G.inv) for j in range(n)}
    assert len(set(f.values())) == n
    a, b = k % n, (3 * k + 1) % n
    assert f[(a + b) % n] == G.mul(f[a], f[b])


@given(st.integers(1, 48))
@settings(max_examples=40)
def test_theorem2_subgroups_of_cyclic(n):
    # усі підгрупи ℤₙ (перебором підмножин, замкнених щодо +, для малих n — через породження)
    subs = {G.zmod_generated(n, k) for k in range(n)}
    # теорема 2: кожна підгрупа циклічна (породжена одним елементом) —
    # перевіряємо, що підгрупа, породжена ДВОМА елементами, вже є серед subs
    for a, b in itertools.product(range(n), repeat=2):
        h = G.generate([a, b], zmod_add(n), 0)
        assert h in subs
    # і рівно одна підгрупа кожного порядку q | n
    by_order = {}
    for h in subs:
        by_order.setdefault(len(h), []).append(h)
    assert sorted(by_order) == [q for q in range(1, n + 1) if n % q == 0]
    assert all(len(v) == 1 for v in by_order.values())


def test_theorem2_needs_cyclic():
    # група Клейна ℤ₂ × ℤ₂: три підгрупи порядку 2 — «рівно одна» ламається
    klein = list(itertools.product(range(2), repeat=2))

    def add(x, y):
        return ((x[0] + y[0]) % 2, (x[1] + y[1]) % 2)

    order2 = {G.generate([x], add, (0, 0)) for x in klein if x != (0, 0)}
    assert len(order2) == 3
    # S₃: три підгрупи порядку 2 і нециклічна сама
    s3 = G.symmetric_group(3)
    assert all(G.element_order(p, G.mul, G.identity(3)) < 6 for p in s3)


def test_corollary_prime_order():
    for p in (2, 3, 5, 7, 11, 13):
        assert {len(G.zmod_generated(p, k)) for k in range(p)} == {1, p}


@given(mods)
def test_gauss_sum_phi(n):
    # кожен елемент породжує єдину підгрупу ⟨x⟩; елементів порядку d рівно φ(d)
    from collections import Counter

    cnt = Counter(G.add_order(a, n) for a in range(n))
    assert all(cnt[d] == G.euler_phi(d) for d in range(1, n + 1) if n % d == 0)
    assert sum(G.euler_phi(d) for d in range(1, n + 1) if n % d == 0) == n


def test_problem3_units_cyclic():
    # задача 3 Вінберга (розв'язано в al.01.02): (ℤ/n)* циклічна при n ≤ 7, n = 9; не при n = 8
    assert all(G.units_cyclic(n) for n in (1, 2, 3, 4, 5, 6, 7, 9))
    assert not G.units_cyclic(8)
    assert {G.mult_order(a, 8) for a in G.units(8)} == {1, 2}


# ── вправи ───────────────────────────────────────────────────────────────────


pairs = st.integers(1, 7).flatmap(
    lambda n: st.tuples(st.permutations(range(n)).map(tuple), st.permutations(range(n)).map(tuple))
)


@given(pairs)
def test_exercise_conjugate_and_inverse_orders(pq):
    p, q = pq
    e = G.identity(len(p))
    o = G.element_order(p, G.mul, e)
    assert G.element_order(G.inv(p), G.mul, e) == o
    assert G.element_order(G.mul(G.mul(q, p), G.inv(q)), G.mul, e) == o
    assert G.element_order(G.mul(p, q), G.mul, e) == G.element_order(G.mul(q, p), G.mul, e)


@given(st.integers(1, 30), st.integers(1, 30))
def test_exercise_zm_times_zn(m, n):
    def add(x, y):
        return ((x[0] + y[0]) % m, (x[1] + y[1]) % n)

    orders = [G.element_order((a, b), add, (0, 0)) for a in range(m) for b in range(n)]
    assert (max(orders) == m * n) == (math.gcd(m, n) == 1)


def test_exercise_commuting_coprime_orders():
    a = G.cycle_perm(5, (0, 1))  # порядок 2
    b = G.cycle_perm(5, (2, 3, 4))  # порядок 3, комутує з a
    assert G.perm_order(G.mul(a, b)) == 6
    # без комутування — ламається: (12)·(123) у S₃ має порядок 2, не 6
    c, d = G.cycle_perm(3, (0, 1)), G.cycle_perm(3, (0, 1, 2))
    assert G.perm_order(G.mul(c, d)) == 2


# ── задачі нотатки ───────────────────────────────────────────────────────────


def test_task1_crystallographic_restriction():
    orders = set()
    rng = range(-3, 4)
    for a, b, c, d in itertools.product(rng, repeat=4):
        if abs(a * d - b * c) != 1:
            continue
        o = G.int_matrix_order([[a, b], [c, d]], limit=30)
        if o is not None:
            orders.add(o)
    assert orders == {1, 2, 3, 4, 6}
    # «п'ятий порядок» неможливий: слід 2cos(2π/5) не цілий
    assert not float(2 * math.cos(2 * math.pi / 5)).is_integer()


def test_task2_faro_shuffles():
    out52, in52 = G.faro(52), G.faro(52, out=False)
    assert G.perm_order(out52) == 8 == G.mult_order(2, 51)
    assert G.perm_order(in52) == 52 == G.mult_order(2, 53)
    # out-shuffle: позиція i ↦ 2i mod 51 (крім останньої карти)
    assert all(out52[i] == 2 * i % 51 for i in range(51)) and out52[51] == 51
    # довжини циклів out-shuffle: дві нерухомі (верх і низ), решта — цикли довжини 8 і 2
    lens = sorted(len(c) for c in G.perm_cycles(out52))
    assert math.lcm(*lens) == 8 and sum(lens) == 50


def test_task3_diffie_hellman_subgroup():
    p = 23
    assert G.mult_order(5, p) == 22  # 5 — первісний корінь
    h = pow(5, 2, p)
    assert G.mult_order(h, p) == 11  # (9): 22 / (22, 2)
    sub = {pow(h, k, p) for k in range(11)}
    assert sub == {x * x % p for x in range(1, p)}  # квадрати
    # простий порядок: кожен елемент ≠ 1 породжує всю підгрупу
    assert all({pow(x, k, p) for k in range(11)} == sub for x in sub if x != 1)
    # «мала підгрупа»: −1 = 22 має порядок 2, і 5ᵏ видає парність k
    assert G.mult_order(22, p) == 2
    assert all((pow(pow(5, k, p), 11, p) == 1) == (k % 2 == 0) for k in range(44))
