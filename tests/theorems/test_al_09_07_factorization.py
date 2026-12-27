"""Вінберг, гл. 9 §7: факторіальні кільця, лема Гаусса, конус, ідеали ℤ[√−5]."""

import itertools
import math
from fractions import Fraction

import numpy as np
import pytest
from hypothesis import given
from hypothesis import strategies as st

from mathkit.core import factorization as Q
from mathkit.core.mvpoly import mv_eval, mv_mul, total_degree, vandermonde
from mathkit.core.noetherian import exact, in_ideal

small = st.integers(-12, 12)
D = -5


@given(small, small, small, small)
def test_ex4_norm_is_multiplicative(a, b, c, e):
    x, y = (a, b), (c, e)
    assert Q.q_norm(Q.q_mul(x, y, D), D) == Q.q_norm(x, D) * Q.q_norm(y, D)


def test_ex4_six_factors_twice():
    assert Q.factorizations((6, 0), D) == {((2, 0), (3, 0)), ((1, -1), (1, 1))}
    assert all(Q.is_irreducible(x, D) for x in ((2, 0), (3, 0), (1, 1), (1, -1)))
    # у ℤ[√−2] розклад один
    assert len(Q.factorizations((6, 0), -2)) == 1


def test_thm1_chain_stops():
    # кожен розклад у ℤ[√−5] скінченний: норма щоразу щонайменше вдвічі менша
    for x in ((21, 0), (9, 0), (14, 7), (23, 5)):
        for f in Q.factorizations(x, D):
            assert len(f) <= math.log2(Q.q_norm(x, D))
            assert math.prod(Q.q_norm(y, D) for y in f) == Q.q_norm(x, D)


def test_task_ideals():
    p = Q.ideal([(2, 0), (1, 1)], D)
    q1, q2 = Q.ideal([(3, 0), (1, 1)], D), Q.ideal([(3, 0), (1, -1)], D)
    assert p == Q.ideal([(2, 0), (1, -1)], D)
    assert p * p == Q.ideal([(2, 0)], D)
    assert q1 * q2 == Q.ideal([(3, 0)], D)
    assert p * q1 == Q.ideal([(1, 1)], D)
    assert p * q2 == Q.ideal([(1, -1)], D)
    assert [i.norm for i in (p, q1, q2)] == [2, 3, 3]
    assert all(Q.principal_generator(i) is None for i in (p, q1, q2))
    # q₁² = (2 − √−5): квадрат кожного ідеалу головний, бо класів два
    assert Q.principal_generator(q1 * q1) in {(2, -1), (-2, 1)}


@given(small, small, small, small, small, small)
def test_thm6_norms_and_products(a, b, c, e, f, g):
    x, y, z = (a, b), (c, e), (f, g)
    if (0, 0) in (x, y, z):
        return
    i, j = Q.ideal([x, y], D), Q.ideal([z], D)
    assert (i * j).norm == i.norm * j.norm
    assert j.norm == Q.q_norm(z, D)
    assert x in i and y in i and Q.q_mul(x, z, D) in i * j
    assert Q.principal_generator(j) is not None
    # клас ідеалу видно з форми комірки: лише дві можливості
    form = Q.reduced_form(i)
    assert form in {(1, 0, 5), (2, 2, 3)}
    assert (form == (1, 0, 5)) == (Q.principal_generator(i) is not None)


def test_lemma3_prime_ideals_are_maximal():
    # фактор за ідеалом норми p — поле з p елементів: добуток ненульових класів ненульовий
    q = Q.ideal([(3, 0), (1, 1)], D)
    reps = [(k, 0) for k in range(3)]
    nonzero = [r for r in reps if r not in q]
    assert len(nonzero) == 2
    assert all(Q.q_mul(x, y, D) not in q for x in nonzero for y in nonzero)


def test_task_two_forms():
    assert Q.reduced_forms(-20) == [(1, 0, 5), (2, 2, 3)]
    for p in Q.primes(1500):
        if p in (2, 5):
            continue
        principal, other = Q.represents((1, 0, 5), p), Q.represents((2, 2, 3), p)
        assert principal == (p % 20 in (1, 9))
        assert other == (p % 20 in (3, 7))


def test_task_euler():
    assert Q.reduced_forms(-163) == [(1, 1, 41)]
    known = set(Q.primes(2000))
    assert all(n * n + n + 41 in known for n in range(40))
    assert 40 * 40 + 40 + 41 == 41 * 41
    # серед форм x² + x + q клас один лише для q = 2, 3, 5, 11, 17, 41 (Рабинович)
    lucky = [q for q in range(2, 200) if len(Q.reduced_forms(1 - 4 * q)) == 1]
    primes = set(Q.primes(40000))
    good = [q for q in range(2, 200) if all(n * n + n + q in primes for n in range(q - 1))]
    assert good == [2, 3, 5, 11, 17, 41]
    assert set(good) <= set(lucky)


def test_ex1_vandermonde():
    for n in (2, 3, 4):
        v = vandermonde(n)
        for i, j in itertools.combinations(range(n), 2):
            assert not Q.divide_linear(v, j, i)[1]
        product = {(0,) * n: 1}
        for f in Q.linear_forms(n):
            product = mv_mul(product, f)
        assert product == v
        assert total_degree(v) == n * (n - 1) // 2


@given(st.tuples(*[st.integers(0, 4)] * 3))
def test_task_fermions_divisible(m):
    # кожен антисиметричний многочлен ділиться на визначник Вандермонда
    f = Q.antisymmetrize({m: 1}, 3)
    if len(set(m)) < 3:
        assert not f
        return
    for i, j in itertools.combinations(range(3), 2):
        f, rest = Q.divide_linear(f, j, i)
        assert not rest
    assert f and total_degree(f) == sum(m) - 3


def test_task_fermions_energy():
    # Hψ = (N²/2)ψ для ∏(x_i − x_j)·e^{−|x|²/2}, H = ½Σ(−∂² + x²)
    rng = np.random.default_rng(0)
    h = 1e-3
    for n in (2, 3, 4):
        x = rng.normal(size=n)
        psi = Q.trapped_fermions(x)
        lap = sum(
            Q.trapped_fermions(x + e) + Q.trapped_fermions(x - e) - 2 * psi for e in np.eye(n) * h
        )
        energy = (-lap / h**2 + x @ x * psi) / 2 / psi
        assert energy == pytest.approx(n * n / 2, rel=1e-3)
        # це той самий стан, що й визначник Слейтера з перших N функцій осцилятора
        hermite = [np.polynomial.hermite.hermval(x, np.eye(n)[k]) / 2**k for k in range(n)]
        slater = np.linalg.det(np.array(hermite)) * math.exp(-(x @ x) / 2)
        assert slater == pytest.approx(psi, rel=1e-6)


@given(st.floats(-3, 3), st.floats(-3, 3), st.floats(-3, 3), st.floats(0, 6.28))
def test_task_surface(x, y, z, angle):
    f = Q.norm_form()
    assert f == {(3, 0, 0): 1, (0, 3, 0): 1, (0, 0, 3): 1, (1, 1, 1): -3}
    value = x**3 + y**3 + z**3 - 3 * x * y * z
    assert mv_eval(f, (x, y, z)) == pytest.approx(value, abs=1e-9)
    assert np.linalg.det(Q.circulant(x, y, z)) == pytest.approx(value, abs=1e-8)
    w = np.exp(2j * np.pi / 3)
    product = (x + y + z) * (x + w * y + w**2 * z) * (x + w**2 * y + w * z)
    assert abs(product - value) < 1e-9
    # поворот навколо осі (1, 1, 1) нічого не змінює
    a = np.ones(3) / math.sqrt(3)
    p = np.array([x, y, z])
    turned = p * math.cos(angle) + np.cross(a, p) * math.sin(angle)
    turned += a * (a @ p) * (1 - math.cos(angle))
    assert mv_eval(f, turned) == pytest.approx(value, abs=1e-9)


def test_ex2_3_cone():
    cone = [exact({(1, 1, 0): 1, (0, 0, 2): -1})]
    u, v, w = (exact({m: 1}) for m in ((1, 0, 0), (0, 1, 0), (0, 0, 1)))
    assert in_ideal(mv_mul(u, v), [w, *cone])
    assert not in_ideal(u, [w, *cone]) and not in_ideal(v, [w, *cone])
    assert Q.orders_on_cone((1, 0, 0)) == (2, 0) and Q.orders_on_cone((0, 1, 0)) == (0, 2)
    assert Q.orders_on_cone((1, 1, 0)) == Q.orders_on_cone((0, 0, 2)) == (2, 2)


def test_lemma1_gauss():
    # над факторіальним ℤ: примітивні дільники з ℚ[x] лежать у ℤ[x]; над ℤ[√−5] це хибно
    # 2x² + 2x + 3 розкладається над полем відношень: дискримінант 4 − 24 = −20 = (2√−5)²
    d = 4 - 24
    assert d == -20
    # корені (−1 ± √−5)/2; множники (2x + 1 ∓ √−5) дають добуток 2·(2x² + 2x + 3)
    a, b = (1, -1), (1, 1)
    assert Q.q_mul(a, b, D) == (6, 0) and (a[0] + b[0], a[1] + b[1]) == (2, 0)
    # розклад у ℤ[√−5][x] вимагав би старших коефіцієнтів із добутком 2, тобто оборотного множника
    assert all(
        x in {(1, 0), (-1, 0)} or y in {(1, 0), (-1, 0)}
        for x in Q.elements_of_norm(1, D) + Q.elements_of_norm(2, D) + Q.elements_of_norm(4, D)
        for y in [Q.q_divides(x, (2, 0), D)]
        if y
    )


def test_thm3_normality():
    # K[t², t³] не нормальне, отже й не факторіальне: t⁶ = (t²)³ = (t³)²
    t = Fraction(3, 7)
    assert (t**2) ** 3 == (t**3) ** 2
    assert (t**3 / t**2) ** 2 == t**2  # t = t³/t² — корінь y² − t², але в кільці не лежить


def test_ulam_spiral():
    s = Q.ulam_spiral(39, 41)
    assert s[19, 19] == 41 and len(np.unique(s)) == 39 * 39
    known = set(Q.primes(2000))
    diagonal = [int(s[k, k]) for k in range(39)]
    assert all(n in known for n in diagonal)
