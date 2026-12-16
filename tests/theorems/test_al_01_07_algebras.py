"""Вінберг, гл. 1 §7: алгебри — таблиця множення базису, ℂ, векторний добуток, кватерніони, 𝔽₄."""

from __future__ import annotations

import itertools

import numpy as np
import pytest
from hypothesis import given, settings
from hypothesis import strategies as st

from mathkit.core import linear as L

small = st.integers(-5, 5)


def vec(n):
    return st.tuples(*[small] * n)


# ── Множення визначене таблицею; перевірка на базисі (с. 39–40) ────────────────


@settings(max_examples=150, deadline=None)
@given(vec(4), vec(4), vec(4), small)
def test_bilinearity_and_axiom3(a, b, c, lam):
    h = L.quaternions()
    assert h.mul(a, h.add(b, c)) == h.add(h.mul(a, b), h.mul(a, c))
    assert h.mul(h.scale(lam, a), b) == h.scale(lam, h.mul(a, b)) == h.mul(a, h.scale(lam, b))


@settings(max_examples=150, deadline=None)
@given(vec(2), vec(2), vec(2))
def test_basis_commutative_associative_implies_global(a, b, c):
    """Якщо на базисі множення комутативне й асоціативне, то й скрізь (с. 40)."""
    for alg in (L.complex_algebra(), L.dual_numbers(), L.split_complex()):
        assert alg.basis_commutative() and alg.basis_associative()
        assert alg.mul(a, b) == alg.mul(b, a)
        assert alg.mul(alg.mul(a, b), c) == alg.mul(a, alg.mul(b, c))


def test_complex_table_matches_python():
    c = L.complex_algebra()
    for a, b in itertools.product(itertools.product(range(-3, 4), repeat=2), repeat=2):
        z = complex(*a) * complex(*b)
        assert c.mul(a, b) == (z.real, z.imag)


# ── Приклад 5: векторний добуток ───────────────────────────────────────────────


@settings(max_examples=150, deadline=None)
@given(vec(3), vec(3), vec(3))
def test_cross_product_algebra(a, b, c):
    x = L.cross_algebra()
    assert x.basis_anticommutative() and x.basis_jacobi() and not x.basis_associative()
    assert np.array_equal(x.mul(a, b), np.cross(a, b))
    assert x.mul(a, b) == x.scale(-1, x.mul(b, a))
    jac = x.add(x.add(x.mul(a, x.mul(b, c)), x.mul(b, x.mul(c, a))), x.mul(c, x.mul(a, b)))
    assert jac == (0, 0, 0)


def test_cross_not_associative_witness():
    x = L.cross_algebra()
    i, j = x.basis(0), x.basis(1)
    assert x.mul(x.mul(i, i), j) == (0, 0, 0)
    assert x.mul(i, x.mul(i, j)) == (0, -1, 0)  # i × k = −j


# ── Приклад 6: кватерніони ─────────────────────────────────────────────────────


def test_quaternion_table():
    h = L.quaternions()
    one, i, j, k = (h.basis(n) for n in range(4))
    minus_one = h.scale(-1, one)
    assert h.mul(i, i) == h.mul(j, j) == h.mul(k, k) == minus_one
    assert h.mul(i, j) == k and h.mul(j, i) == h.scale(-1, k)
    assert h.mul(h.mul(i, j), k) == minus_one  # ijk = −1 (Гамільтон)
    assert h.basis_associative() and not h.basis_commutative()


@settings(max_examples=200, deadline=None)
@given(vec(4), vec(4))
def test_quaternion_norm_multiplicative_and_inverse(p, q):
    h = L.quaternions()
    n = sum(x * x for x in p)
    assert sum(x * x for x in h.mul(p, q)) == n * sum(x * x for x in q)  # тотожність Ейлера
    conj = (p[0], -p[1], -p[2], -p[3])
    assert h.mul(p, conj) == (n, 0, 0, 0)  # p p̄ = |p|² — тому p ≠ 0 оборотний


def test_complex_subalgebra_of_h():
    h = L.quaternions()
    for a, b in itertools.product(itertools.product(range(-2, 3), repeat=2), repeat=2):
        p, q = (a[0], a[1], 0, 0), (b[0], b[1], 0, 0)
        z = complex(*a) * complex(*b)
        assert h.mul(p, q) == (z.real, z.imag, 0, 0)


def test_quaternion_numpy_matches_table():
    rng = np.random.default_rng(0)
    h = L.quaternions()
    for _ in range(20):
        p, q = rng.integers(-5, 6, 4), rng.integers(-5, 6, 4)
        assert np.allclose(L.quat_mul(p, q), h.mul(tuple(p), tuple(q)))


# ── Задача 2: поле з 4 елементів; задача 1: 2^X ─────────────────────────────────


def test_problem2_gf4():
    g = L.gf4_algebra()
    assert g.basis_commutative() and g.basis_associative()
    nonzero = [e for e in g.elements() if e != (0, 0)]
    assert all(g.inverse(e) is not None for e in nonzero)
    alpha = g.basis(1)
    assert g.mul(alpha, g.mul(alpha, alpha)) == g.basis(0)  # α³ = 1: група 𝔽₄* циклічна порядку 3


def test_problem1_power_set_algebra():
    x = frozenset("abc")
    sets = [frozenset(s) for r in range(4) for s in itertools.combinations(sorted(x), r)]

    def add(a, b):
        return a ^ b

    def smul(lam, a):
        return a if lam % 2 else frozenset()

    for lam, a, b in itertools.product(range(2), sets, sets):
        assert smul(lam, add(a, b)) == add(smul(lam, a), smul(lam, b))
        assert smul(lam, a & b) == smul(lam, a) & b == a & smul(lam, b)
    for lam, mu, a in itertools.product(range(2), range(2), sets):
        assert smul(lam + mu, a) == add(smul(lam, a), smul(mu, a))


# ── Інші двовимірні алгебри: дільники нуля ─────────────────────────────────────


def test_dual_and_split_complex_zero_divisors():
    d, s = L.dual_numbers(), L.split_complex()
    assert d.mul((0, 1), (0, 1)) == (0, 0)  # ε² = 0
    assert s.mul((1, 1), (1, -1)) == (0, 0)  # (1 + j)(1 − j) = 0


# ── Застосування: повороти кватерніонами ───────────────────────────────────────


@settings(max_examples=100, deadline=None)
@given(st.floats(-3, 3), st.integers(0, 10**6))
def test_quaternion_rotation(angle, seed):
    rng = np.random.default_rng(seed)
    axis = rng.normal(size=3)
    v = rng.normal(size=3)
    q = L.axis_angle_quat(axis, angle)
    w = L.quat_rotate(q, v)
    assert np.linalg.norm(w) == pytest.approx(np.linalg.norm(v))
    assert np.allclose(L.quat_rotate(-q, v), w)  # q і −q — той самий поворот
    u = axis / np.linalg.norm(axis)
    rod = (
        v * np.cos(angle) + np.cross(u, v) * np.sin(angle) + u * np.dot(u, v) * (1 - np.cos(angle))
    )
    assert np.allclose(w, rod)  # формула Родріга


def test_slerp_endpoints_and_unit():
    q0, q1 = L.axis_angle_quat([0, 0, 1], 0.0), L.axis_angle_quat([1, 1, 0], 2.0)
    assert np.allclose(L.slerp(q0, q1, 0), q0) and np.allclose(L.slerp(q0, q1, 1), q1)
    for t in np.linspace(0, 1, 11):
        assert np.linalg.norm(L.slerp(q0, q1, t)) == pytest.approx(1)


def test_composition_order_matters():
    v = np.array([1.0, 0.0, 0.0])
    qx, qy = L.axis_angle_quat([1, 0, 0], np.pi / 2), L.axis_angle_quat([0, 1, 0], np.pi / 2)
    a = L.quat_rotate(L.quat_mul(qx, qy), v)
    b = L.quat_rotate(L.quat_mul(qy, qx), v)
    assert not np.allclose(a, b)
