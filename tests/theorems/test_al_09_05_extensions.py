"""§09.05 Вінберга (с. 407–420): скінченні розширення, поля розкладу, скінченні поля, цілі елементи."""

from __future__ import annotations

import math
from fractions import Fraction
from itertools import pairwise, product

import numpy as np
import pytest

from mathkit.core import algebraic_extensions as A
from mathkit.core import polynomials as P
from mathkit.core.euclidean import count_irreducible, irreducibles

F16 = A.GF([1, 1, 0, 0, 1], 2)


def test_thm2_minimal_polynomial_and_denominator():
    # Q[∛2]: 1/(1 + ∛2) = (1 − ∛2 + ∛4)/3; dim = 3
    h = [Fraction(-2), 0, 0, 1]
    assert A.coords(P.mul([1, 1], [Fraction(1, 3), Fraction(-1, 3), Fraction(1, 3)]), h) == [
        1,
        0,
        0,
    ]
    assert A.char_poly(A.mult_matrix([0, 1], h)) == [-2, 0, 0, 1]


def test_thm5_sum_and_product_of_algebraic():
    s, p = A.sum_and_product([-2, 0, 1], [-3, 0, 1])
    assert s == [1, 0, -10, 0, 1] and p == [36, 0, -12, 0, 1]
    s, p = A.sum_and_product([-2, 0, 0, 1], [1, 1, 1])
    a, w = 2 ** (1 / 3), complex(-0.5, math.sqrt(3) / 2)
    assert abs(np.polyval([float(c) for c in s[::-1]], a + w)) < 1e-9
    assert abs(np.polyval([float(c) for c in p[::-1]], a * w)) < 1e-9
    assert all(c.denominator == 1 for c in s + p)  # цілі елементи: теорема 11


def test_ex3_cubic_splitting():
    # D ∈ K² ⇔ другий корінь виражається через перший
    assert P.discriminant([1, -3, 0, 1]) == 81 and P.discriminant([-2, 0, 0, 1]) == -108
    h = [Fraction(1), -3, 0, 1]
    beta = [Fraction(-2), 0, 1]  # α² − 2
    b3 = A.coords(P.mul(P.mul(beta, beta), beta), h)
    f = [x - 3 * y for x, y in zip(b3, A.coords(beta, h), strict=True)]
    assert [f[0] + 1, *f[1:]] == [0, 0, 0]
    a = 2 * math.cos(math.radians(40))
    orbit = [a, a * a - 2, (a * a - 2) ** 2 - 2]
    assert orbit == pytest.approx([2 * math.cos(math.radians(t)) for t in (40, 80, 160)])


@pytest.mark.parametrize(("p", "n"), [(2, 2), (2, 3), (3, 2), (2, 4), (5, 2), (3, 3)])
def test_thm7_finite_fields(p, n):
    hs = irreducibles(n, p)
    assert len(hs) == count_irreducible(n, p) > 0
    f = A.GF(hs[0], p)
    els = f.elements()
    q = p**n
    assert len(set(els)) == q
    assert all(f.power(a, q) == a for a in els)
    assert all(f.mul(a, f.inv(a)) == f.one for a in els if a != f.zero)
    phi = {a: f.frobenius(a) for a in els}
    assert set(phi.values()) == set(els)
    assert all(phi[f.add(a, b)] == f.add(phi[a], phi[b]) for a, b in product(els[:9], els))
    assert sum(phi[a] == a for a in els) == p  # нерухомі — просте підполе


def test_thm7_uniqueness():
    # два тричлени над Z₂ дають ізоморфні F₈: корінь одного знаходиться в другому полі
    f = A.GF([1, 1, 0, 1], 2)
    other = [f.one, f.zero, f.one, f.one]  # 1 + x² + x³
    roots = [a for a in f.elements() if f.value(other, a) == f.zero]
    assert len(roots) == 3


def test_problem1_f4():
    f = A.GF([1, 1, 1], 2)
    a, b = f.x, f.add(f.x, f.one)
    assert f.mul(a, a) == b and f.mul(a, b) == f.one and f.mul(b, b) == a and f.add(a, b) == f.one


def test_ex5_trace_form():
    for p in (3, 5, 7):
        h = P.cyclotomic_prime(p)
        assert A.trace([1], h) == p - 1 and all(
            A.trace(P.monomial(k), h) == -1 for k in range(1, p)
        )
        x = np.array([*range(1, p), -p * (p - 1) // 2])
        y = np.array([(3 * k * k + 1) % 7 for k in range(p)])
        lhs = A.trace(P.mul([int(c) for c in x], [int(c) for c in y]), h)
        assert lhs == p * (x[0] * y[0] + sum(x[k] * y[p - k] for k in range(1, p)))
    g = np.array(A.trace_form([-2, 0, 0, 1]), float)
    assert np.linalg.det(g) == pytest.approx(P.discriminant([-2, 0, 0, 1]))


def test_trace_form_degenerates_in_char_p():
    # несепарабельне: x² = t над F₂(t): tr 1 = 0, tr x = 0; аналог — h′ = 0
    g = A.trace_form([1, 0, 1], 2)
    assert g == [[0, 0], [0, 0]]


def test_problem2_quadratic_integers():
    half = [Fraction(k, 4) for k in range(-8, 9)]
    for d in (-7, -5, -3, -1, 2, 3, 5, 13):
        found = {(a, b) for a in half for b in half if A.is_quadratic_integer(a, b, d)}
        expect = {
            (a, b)
            for a in half
            for b in half
            if (a.denominator == b.denominator == 1)
            or (d % 4 == 1 and a.denominator == b.denominator == 2)
        }
        assert found == expect, d


def test_ex_not_normal():
    # (1 + √−3)/2 — цілий над Z[√−3], але не належить йому
    w = complex(0.5, math.sqrt(3) / 2)
    assert abs(w * w - w + 1) < 1e-12


# ── задачі ────────────────────────────────────────────────────────────────────


def test_task_trisection():
    c = math.cos(math.radians(20))
    f = [-1, -6, 0, 8]
    assert abs(sum(k * c**i for i, k in enumerate(f))) < 1e-12
    assert P.rational_roots(f) == [] and P.rational_roots([-2, 0, 0, 1]) == []


def test_task_shift_register():
    s = A.lfsr([1, 1, 0, 0], [1, 0, 0, 0], 30)
    assert s[:15] == s[15:] and sum(s[:15]) == 8
    assert len({tuple(s[k : k + 4]) for k in range(15)}) == 15
    assert len(F16.powers()) == 15
    v = 1 - 2 * np.array(s[:15])
    assert [int(v @ np.roll(v, k)) for k in range(15)] == [15] + [-1] * 14
    # незвідний, але не примітивний: x⁴ + x³ + x² + x + 1 має період 5
    assert len(A.GF([1, 1, 1, 1, 1], 2).powers()) == 5


def test_task_reed_solomon():
    f, pts = F16, F16.powers()[:10]
    msg = F16.elements()[3:9]  # 6 символів
    code = [f.value(msg, a) for a in pts]
    keep = [0, 2, 3, 6, 7, 9]  # чотири символи втрачено
    xs, ys = [pts[i] for i in keep], [code[i] for i in keep]
    assert [f.interpolate(xs, ys, a) for a in pts] == code
    # два різні слова збігаються щонайбільше в 5 позиціях
    rng = np.random.default_rng(0)
    els = f.elements()
    for _ in range(50):
        m = [els[i] for i in rng.integers(16, size=6)]
        if m != msg:
            assert sum(f.value(m, a) == c for a, c in zip(pts, code, strict=True)) <= 5


def test_task_crystal():
    assert A.lattice_symmetry_orders(2) == [1, 2, 3, 4, 6]
    assert set(A.lattice_symmetry_orders(4)) - set(A.lattice_symmetry_orders(2)) == {5, 8, 10, 12}
    m = np.array(A.mult_matrix([0, 1], P.cyclotomic_prime(5)), int)
    assert np.array_equal(np.linalg.matrix_power(m, 5), np.eye(4, dtype=int))
    z, _ = A.penrose_vertices(4.0)
    d = np.abs(z[:, None] - z[None, :])
    assert d[d > 1e-9].min() == pytest.approx(1 / A.PHI)
    e = A.unit_edges(z)
    ang = np.degrees(np.angle(z[e[:, 1]] - z[e[:, 0]])) / 36
    assert np.allclose(ang, np.round(ang), atol=1e-7)


def test_task_fibonacci_chain():
    x = A.fibonacci_points(-60, 60)[:, 2]
    gaps = np.diff(x)
    long = np.isclose(gaps, A.PHI**2)
    assert np.all(long | np.isclose(gaps, A.PHI))
    assert long.sum() / (~long).sum() == pytest.approx(A.PHI, abs=0.05)
    assert not any(a and b and c for (a, b), (_, c) in pairwise(pairwise(~long)))  # SSS неможливо
    assert not any(a and b for a, b in pairwise(~long))  # і SS теж
