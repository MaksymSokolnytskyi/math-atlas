"""§09.02 Вінберга (с. 386–395): ідеали, факторкільця, теорема про гомоморфізм, кільця головних ідеалів."""

from __future__ import annotations

import itertools
import math

import numpy as np
import pytest
from hypothesis import given, settings
from hypothesis import strategies as st

from mathkit.core import ideals as I
from mathkit.core import polynomials as P
from mathkit.core.modular import crt, is_prime, totient
from mathkit.core.rings import dual_mul, mat2, prime_factors, zmod


def mul2(a, b):
    return tuple(
        tuple(sum(a[i][k] * b[k][j] for k in range(2)) for j in range(2)) for i in range(2)
    )


def test_prop1_compatibility():
    # матриці над F_2 з нульовим другим стовпцем: лівий ідеал, але не правий ⇒ множення класів не визначене
    els = [((a, b), (c, d)) for a, b, c, d in itertools.product((0, 1), repeat=4)]
    m = lambda x, y: tuple(tuple(v % 2 for v in r) for r in mul2(x, y))  # noqa: E731
    left = {e for e in els if e[0][1] == e[1][1] == 0}
    assert I.compatible_with_product(1, left, m, els)
    assert not I.compatible_with_product(2, left, m, els)
    a, a2 = ((0, 0), (0, 0)), ((1, 0), (0, 0))  # a ≡ a2
    b = ((0, 1), (0, 0))
    diff = m(a2, b)
    assert m(a, b) == ((0, 0), (0, 0))
    assert diff not in left


@pytest.mark.parametrize("n", [6, 7, 8, 12])
def test_ex2_ideals_of_zn(n):
    ideals = I.all_ideals(zmod(n))
    assert len(ideals) == sum(n % d == 0 for d in range(1, n + 1))
    assert ideals == {frozenset(range(0, n, d)) for d in range(1, n + 1) if n % d == 0}
    assert (len(ideals) == 2) == is_prime(n)  # приклад 1: поле ⇔ немає нетривіальних


def test_ex6_matrix_ring_is_simple():
    # будь-яка ненульова матриця над F_2 породжує всю алгебру: E_ik A E_lj = a_kl E_ij
    r = mat2(2)
    unit = [tuple(int(k == i) for k in range(4)) for i in range(4)]
    for a in r.elements:
        if not any(a):
            continue
        prods = {r.mul(r.mul(u, a), v) for u in unit for v in unit}
        assert set(unit) <= prods


@given(st.integers(-9, 9), st.integers(-9, 9), st.integers(-9, 9), st.integers(-9, 9))
def test_ex5_complex_from_quotient(a, b, c, d):
    r = [*I.poly_mulmod([a, b], [c, d], [1, 0, 1]), 0, 0][:2]
    assert complex(*r) == complex(a, b) * complex(c, d)
    r = [*I.poly_mulmod([a, b], [c, d], [0, 0, 1]), 0, 0][:2]
    assert tuple(r) == dual_mul((a, b), (c, d))


@pytest.mark.parametrize("n", [12, 45, 60, 77, 100])
def test_ex11_crt_units(n):
    parts = [p ** next(k for k in range(1, 9) if n % p ** (k + 1)) for p in prime_factors(n)]
    images = {tuple(a % q for q in parts) for a in range(n)}
    assert len(images) == n
    units = {tuple(a % q for q in parts) for a in range(n) if math.gcd(a, n) == 1}
    assert units == set(
        itertools.product(*[[a for a in range(q) if math.gcd(a, q) == 1] for q in parts])
    )
    assert totient(n) == round(n * math.prod(1 - 1 / p for p in prime_factors(n)))


def test_thm2_not_principal():
    # (2, t) ⊂ ℤ[t]: многочлени з парним вільним членом; спільні дільники 2 і t — лише ±1
    common = [d for d in range(-4, 5) if d and 2 % d == 0 and all(c % d == 0 for c in (0, 1))]
    assert common == [-1, 1]
    # а 1 до ідеалу не належить: 2f + tg у нулі парне
    for f0 in range(-5, 6):
        assert (2 * f0) % 2 == 0 != 1


@given(
    st.lists(st.integers(0, 4), min_size=1, max_size=5),
    st.lists(st.integers(0, 4), min_size=1, max_size=5),
)
def test_thm3_bezout(a, b):
    a, b = P.norm(a, 5), P.norm(b, 5)
    d, x, y = I.poly_ext_gcd(a, b, 5)
    assert P.add(P.mul(a, x, 5), P.mul(b, y, 5), 5) == d
    if d:
        assert not P.divmod_poly(a, d, 5)[1]
        assert not P.divmod_poly(b, d, 5)[1]


def test_thm4_field_iff_prime():
    # усі зведені многочлени степеня 3 над F_2
    for low in itertools.product((0, 1), repeat=3):
        f = [*low, 1]
        irreducible = all(P.evaluate(f, c, 2) for c in (0, 1))  # степінь 3: досить коренів
        inv = [
            I.poly_inverse(a, f, 2)
            for a in map(list, itertools.product((0, 1), repeat=3))
            if any(a)
        ]
        assert all(v is not None for v in inv) == irreducible
        t = I.quotient_table(f, 2)
        assert ((t[1:, 1:] == 0).sum() == 0) == irreducible


def test_ex13_gaussian_quotient():
    # ℤ[i]/(p) — поле ⇔ p ≡ 3 (mod 4)
    for p in (2, 3, 5, 7, 11, 13):
        els = [(a, b) for a in range(p) for b in range(p) if (a, b) != (0, 0)]
        zero_div = any(all(c % p == 0 for c in I.g_mul(x, y)) for x in els for y in els)
        assert zero_div == (p % 4 != 3)


def test_ex13_two_squares():
    for p in filter(is_prime, range(5, 800)):
        if p % 4 == 1:
            a, b = I.two_squares_prime(p)
            assert a * a + b * b == p
        else:
            assert I.r2(p) == 0


def test_problem5_count():
    for n in range(1, 400):
        assert I.r2(n) == len(I.representations(n))


def test_quotient_size_is_norm():
    # |ℤ[i]/(u)| = N(u): класи — остачі від ділення
    for u in ((1, 1), (2, 1), (3, 0), (3, 2)):
        rem = {I.g_divmod((a, b), u)[1] for a in range(-8, 9) for b in range(-8, 9)}
        classes = []
        for r in rem:
            if all(I.g_divmod((r[0] - s[0], r[1] - s[1]), u)[1] != (0, 0) for s in classes):
                classes.append(r)
        assert len(classes) == I.g_norm(u)


@given(st.lists(st.integers(0, 6), min_size=3, max_size=3))
def test_thm5_interpolation(ys):
    g = I.poly_crt([[y] for y in ys], [[-c % 7, 1] for c in (1, 2, 4)], 7)
    assert [P.evaluate(g, c, 7) if g else 0 for c in (1, 2, 4)] == ys
    assert g == P.norm(P.lagrange([1, 2, 4], ys, 7), 7)


@given(st.integers(0, 10_000))
@settings(max_examples=20)
def test_thm5_fourier(seed):
    # C[t]/(tⁿ − 1) ≅ Cⁿ: циклічна згортка ↔ множення значень
    a, b = np.random.default_rng(seed).normal(size=(2, 8))
    conv = np.array([sum(a[j] * b[(k - j) % 8] for j in range(8)) for k in range(8)])
    assert np.allclose(np.fft.fft(conv), np.fft.fft(a) * np.fft.fft(b))


# ── вправи й задачі ────────────────────────────────────────────────────────────


def test_ex_nilpotent_quotients():
    assert I.poly_mulmod([0, 1], [0, 1], [0, 0, 1], 5) == []
    a, b = [[1, 2], [0, 3]], [[4, 5], [0, 6]]
    c = np.array(a) @ np.array(b)
    assert c[0, 0] == 4
    assert c[1, 1] == 18


def test_ex_sum_and_intersection():
    r = zmod(24)
    a, b = I.generated_ideal(r, [6]), I.generated_ideal(r, [8])
    assert I.generated_ideal(r, [6, 8]) == I.generated_ideal(r, [2])
    assert a & b == frozenset({0})


def test_task_1105():
    pos = sorted({tuple(sorted(map(abs, z))) for z in I.representations(1105)})
    assert pos == [(4, 33), (9, 32), (12, 31), (23, 24)]
    assert I.r2(1105) == 32
    assert I.r2(3 * 1105) == 0
    # перший рівень ящика з виродженням 8 серед n, m ≥ 1 — це 1105
    deg = lambda e: sum(1 for a, b in I.representations(e) if a > 0 and b > 0)  # noqa: E731
    assert next(e for e in range(2, 1200) if deg(e) == 8) == 1105
    assert [deg(e) for e in (2, 5, 50, 65)] == [1, 2, 3, 4]


def test_task_dual_numbers():
    # f = (x² + 1)/(x + 2) у точці 3 + ε
    num = I.poly_mulmod([3, 1], [3, 1], [0, 0, 1])
    num = [num[0] + 1, num[1]]
    assert num == [10, 6]
    q = (num[0] / 5, (num[1] * 5 - num[0]) / 25)
    assert [float(v) for v in q] == [2.0, 0.8]
    h = 1e-6
    f = lambda x: (x * x + 1) / (x + 2)  # noqa: E731
    assert (f(3 + h) - f(3 - h)) / (2 * h) == pytest.approx(0.8)


def test_task_aes():
    m = [1, 1, 0, 1, 1, 0, 0, 0, 1]  # t⁸ + t⁴ + t³ + t + 1
    enc = lambda a: sum(c << i for i, c in enumerate(a))  # noqa: E731
    assert enc(I.poly_inverse([0, 1], m, 2)) == 0x8D
    assert enc(I.poly_inverse([1, 1, 0, 0, 1, 0, 1], m, 2)) == 0xCA  # 0x53 ↔ 0xCA
    assert all(I.poly_inverse([k >> i & 1 for i in range(8)], m, 2) for k in range(1, 256))


def test_task_carmichael():
    naive = [
        n
        for n in range(3, 1200)
        if not is_prime(n)
        and all(pow(a, n - 1, n) == 1 for a in range(1, n) if math.gcd(a, n) == 1)
    ]
    assert naive == [561, 1105]
    assert [n for n in range(3, 3000) if I.is_carmichael(n)] == [561, 1105, 1729, 2465, 2821]


def test_task_matrix_exponential():
    a = np.array([[0, 1, 0], [0, 0, 0], [0, 0, 1.0]])
    s = np.array([[1, 1, 0], [0, 1, 1], [1, 0, 1.0]])
    a = s @ a @ np.linalg.inv(s)
    assert np.allclose(a @ a @ (a - np.eye(3)), 0)
    series = sum(np.linalg.matrix_power(a, k) / math.factorial(k) for k in range(25))
    assert np.allclose(np.eye(3) + a + (math.e - 2) * a @ a, series)
    g = I.poly_crt([[1.0, 1.0], [math.e]], [[0.0, 0.0, 1.0], [-1.0, 1.0]])
    assert g == pytest.approx([1, 1, math.e - 2])


def test_task_cyclic_code():
    g = [1, 1, 0, 1]
    assert P.divmod_poly([1, 0, 0, 0, 0, 0, 0, 1], g, 2) == ([1, 1, 1, 0, 1], [])
    code = I.cyclic_code(g, 7)
    assert code.shape == (16, 7)
    assert I.min_distance(code) == 3
    words = {tuple(w) for w in code}
    assert all(tuple(np.roll(w, 1)) in words for w in code)  # ідеал ⇒ замкнений щодо t·
    for w in code:
        for i in range(7):
            e = w.copy()
            e[i] ^= 1
            assert I.correct_single(list(e), g) == list(w)
    assert I.correct_single([1, 0, 1, 1, 1, 1, 0], g) == [1, 0, 1, 1, 1, 0, 0]


def test_crt_integers_matches_theorem():
    assert crt([2, 3, 2], [3, 5, 7])[0] == 23
