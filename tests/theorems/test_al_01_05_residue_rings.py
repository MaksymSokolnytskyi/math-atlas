"""Вінберг, гл. 1 §5: кільця лишків — узгодженість, ℤₙ, теорема 1, характеристика, приклади 7–8."""

from __future__ import annotations

import itertools
import math

import numpy as np
import pytest
from hypothesis import given, settings
from hypothesis import strategies as st

from mathkit.core import modular as M
from mathkit.core import rings as R

ints = st.integers(-(10**6), 10**6)
mods = st.integers(2, 200)


# ── Узгодженість (с. 29–31) ────────────────────────────────────────────────────


@settings(max_examples=300, deadline=None)
@given(ints, ints, st.integers(-50, 50), st.integers(-50, 50), mods)
def test_congruence_compatible(a, b, s, t, n):
    a2, b2 = a + s * n, b + t * n  # a ≡ a', b ≡ b'
    assert (a + b - (a2 + b2)) % n == 0
    assert (a * b - a2 * b2) % n == 0


def test_compatibility_counterexamples():
    xs = range(-6, 7)
    same_abs = lambda x, y: abs(x) == abs(y)  # noqa: E731
    assert M.compatibility_witness(xs, same_abs, lambda x, y: x * y) is None
    w = M.compatibility_witness(xs, same_abs, lambda x, y: x + y)
    assert w is not None
    a, a2, b, b2 = w
    assert abs(a + b) != abs(a2 + b2)
    mod5 = lambda x, y: (x - y) % 5 == 0  # noqa: E731
    assert M.compatibility_witness(xs, mod5, lambda x, y: x + y) is None
    # ступінь не узгоджена: 2 ≡ 7 (mod 5), але 2^2 ≢ 2^7
    assert M.compatibility_witness(range(0, 8), mod5, lambda x, y: 2**y) is not None


def test_residue_class():
    cls = M.residue_class(1, 4, -10, 10)
    assert cls == [-7, -3, 1, 5, 9] and all(x % 4 == 1 for x in cls)


def test_quotient_ring_axioms():
    for n in (1, 2, 5, 6, 12):
        ring = R.zmod(n)
        assert ring.is_ring() is True and ring.commutative() and ring.associative()


# ── Теорема 1 і задача 1 ───────────────────────────────────────────────────────


@pytest.mark.parametrize("n", range(2, 40))
def test_theorem1_field_iff_prime(n):
    is_field = all(math.gcd(a, n) == 1 for a in range(1, n))
    assert is_field == M.is_prime(n)
    if M.is_prime(n):
        for a in range(1, n):
            assert sorted(M.multiples_row(a, n)) == list(range(n))  # рядок (7) — перестановка
    else:
        k = next(d for d in range(2, n) if n % d == 0)
        assert (k * (n // k)) % n == 0  # [k][l] = 0


@settings(max_examples=300, deadline=None)
@given(st.integers(0, 500), mods)
def test_problem1_units_iff_coprime(k, n):
    if math.gcd(k, n) == 1:
        assert k * M.inverse_mod(k, n) % n == 1 % n
    else:
        with pytest.raises(ValueError):
            M.inverse_mod(k, n)
        assert all(k * x % n != 1 for x in range(n))


@settings(max_examples=200, deadline=None)
@given(st.integers(-1000, 1000), st.integers(-1000, 1000))
def test_ext_gcd_bezout(a, b):
    d, x, y = M.ext_gcd(a, b)
    assert a * x + b * y == d and abs(d) == math.gcd(a, b)


@settings(max_examples=200, deadline=None)
@given(st.integers(0, 300), st.integers(0, 300), st.integers(2, 120))
def test_linear_congruence(a, b, n):
    sols = M.solve_linear(a, b, n)
    brute = [x for x in range(n) if (a * x - b) % n == 0]
    assert sols == brute


# ── Приклад 7: 2^100 mod 1000 ──────────────────────────────────────────────────


def test_example7():
    assert pow(2, 7, 125) == 3 and pow(2, 35, 125) == 125 - 7
    assert pow(2, 50, 125) == 124 and pow(2, 100, 125) == 1
    assert pow(2, 100, 1000) == 376 and str(2**100).endswith("376")
    assert M.crt([1, 0], [125, 8]) == (376, 1000)


@settings(max_examples=200, deadline=None)
@given(st.integers(0, 10**6), st.integers(0, 10**6), st.integers(1, 10**6))
def test_fast_power(a, e, n):
    val, mults = M.pow_mod(a, e, n)
    assert val == pow(a, e, n)
    assert mults <= 2 * max(1, e.bit_length())


# ── Характеристика і біном ─────────────────────────────────────────────────────


@pytest.mark.parametrize("p", [2, 3, 5, 7, 11, 13])
def test_char_p_and_freshman_dream(p):
    assert M.characteristic(lambda a, b: (a + b) % p, 1, 0) == p
    assert M.freshman_dream_holds(p)
    row = M.pascal_mod(p + 1, p)[p, : p + 1]
    assert row[0] == 1 and row[p] == 1 and not row[1:p].any()


def test_char_composite_ring_and_dream_fails():
    assert M.characteristic(lambda a, b: (a + b) % 6, 1, 0) == 6  # кільце, не поле
    assert not M.freshman_dream_holds(4)  # (1 + 1)^4 = 0, а 1 + 1 = 2 у Z_4
    assert not M.freshman_dream_holds(6)


@pytest.mark.parametrize("p", [2, 3, 5, 7, 11, 13, 101])
def test_problem2_fermat(p):
    assert all(pow(a, p, p) == a for a in range(p))
    assert all(M.order(a, p) in [d for d in range(1, p) if (p - 1) % d == 0] for a in range(1, p))


def test_lucas_sierpinski():
    t = M.pascal_mod(64, 2)
    for n, k in itertools.product(range(64), repeat=2):
        if k <= n:
            assert t[n, k] == (1 if (k & n) == k else 0)  # Люка: C(n,k) непарне ⟺ k ⊆ n бітово


# ── Приклад 8 і квадратні рівняння ─────────────────────────────────────────────


def test_example8():
    assert M.sqrt_mod(5, 11) == [4, 7]
    assert M.solve_quadratic(1, 1, -1, 11) == [3, 7]
    assert all((x * x + x - 1) % 11 == 0 for x in (3, 7))


def test_quadratic_residues_half():
    for p in (3, 5, 7, 11, 13, 101):
        assert len(M.quadratic_residues(p)) == (p - 1) // 2


def test_char2_no_formula():
    with pytest.raises(ValueError):
        M.solve_quadratic(1, 1, 1, 2)
    assert [x for x in range(2) if (x * x + x + 1) % 2 == 0] == []  # x² + x + 1 у Z_2 без коренів


# ── Задачі нотатки ─────────────────────────────────────────────────────────────


@pytest.mark.parametrize("n", range(2, 30))
def test_wilson(n):
    assert M.wilson(n) == (n - 1 if M.is_prime(n) else (2 if n == 4 else 0))


def test_problem_linear_and_crt():
    assert M.inverse_mod(17, 43) == 38 and M.solve_linear(17, 5, 43) == [18]
    assert M.solve_linear(6, 4, 10) == [4, 9]
    assert M.crt([2, 3, 2], [3, 5, 7]) == (23, 105)


def test_problem_isbn_luhn():
    assert M.isbn10_check("030640615") == "2"
    assert M.isbn10_detects("030640615") == (True, True)
    assert M.luhn_valid("79927398713") and not M.luhn_valid("79927398710")


def test_problem_last_digits():
    assert pow(7, 2026, 100) == 49
    assert pow(3, 1000, 7) == 4


def test_randu_planes():
    x = M.randu(1, 5000).astype(np.int64)
    # a² ≡ 6a − 9 (mod 2³¹) ⇒ x_{k+2} − 6x_{k+1} + 9x_k ≡ 0
    assert np.all((x[2:] - 6 * x[1:-1] + 9 * x[:-2]) % 2**31 == 0)
    assert (65539**2 - 6 * 65539 + 9) % 2**31 == 0


def test_lcg_hull_dobell():
    assert M.lcg_period(5, 3, 16) == 16  # c непарне, a ≡ 1 (mod 4) — повний період
    assert M.lcg_period(4, 1, 16) < 16


def test_crypto_toys():
    n, d = M.rsa_keys(61, 53, 17)
    assert (n, d) == (3233, 2753)
    for m in (0, 1, 65, 3232):
        assert pow(pow(m, 17, n), d, n) == m
    a_pub, b_pub, ka, kb = M.diffie_hellman(23, 5, 6, 15)
    assert ka == kb == 2 and (a_pub, b_pub) == (8, 19)


def test_wraparound():
    x = np.array([127, 128, 255, 256, -129])
    assert M.wraparound(x).tolist() == [127, -128, -1, 0, 127]
    assert M.wraparound(np.array([100]) + np.array([100])).tolist() == [-56]
