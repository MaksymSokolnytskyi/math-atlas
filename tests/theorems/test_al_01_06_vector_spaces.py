"""Вінберг, гл. 1 §6: векторні простори — аксіоми й контрприклади, наслідки, підпростори, базис."""

from __future__ import annotations

import itertools
from fractions import Fraction

import numpy as np
import pytest
from hypothesis import given, settings
from hypothesis import strategies as st

from mathkit.core import linear as L

frac = st.fractions(min_value=-9, max_value=9, max_denominator=6)
vec3 = st.tuples(frac, frac, frac)


def add(a, b):
    return tuple(x + y for x, y in zip(a, b, strict=True))


def smul(lam, a):
    return tuple(lam * x for x in a)


# ── Означення 1 і приклади 1–3 ─────────────────────────────────────────────────


@settings(max_examples=200, deadline=None)
@given(frac, frac, vec3, vec3)
def test_kn_axioms(lam, mu, a, b):
    assert smul(lam, add(a, b)) == add(smul(lam, a), smul(lam, b))
    assert smul(lam + mu, a) == add(smul(lam, a), smul(mu, a))
    assert smul(lam * mu, a) == smul(lam, smul(mu, a))
    assert smul(1, a) == a


def test_kn_axioms_checker_finds_nothing():
    scalars = [Fraction(k, 2) for k in range(-3, 4)]
    vectors = list(itertools.product([Fraction(0), Fraction(1), Fraction(-2)], repeat=2))
    assert L.axiom_violations(scalars, vectors, add, smul) == {}


def test_functions_on_finite_set_are_kn():
    """F(X, K) при |X| = n — це Kⁿ: функція — стовпчик її значень."""
    rng = np.random.default_rng(0)
    xs = np.linspace(0, 1, 7)
    f, g = rng.normal(size=7), rng.normal(size=7)
    assert np.allclose((f + g), np.array([f[i] + g[i] for i in range(7)]))
    assert np.allclose(np.sin(xs) + np.cos(xs), np.sin(xs) + np.cos(xs))


def test_complex_over_real():
    """Приклад 3/8: ℂ над ℝ з базисом {1, i}, координати — Re і Im."""
    z = complex(3, -2)
    basis = np.array([[1, 0], [0, 1]])  # 1 ↦ (1, 0), i ↦ (0, 1)
    assert np.allclose(L.coordinates(basis, [z.real, z.imag]), [3, -2])


# ── Контрприклади на кожну аксіому 3–5 і залежність комутативності ─────────────


def test_axiom_counterexamples():
    scalars = [0, 1, 2, -1, Fraction(1, 2)]
    vectors = [Fraction(0), Fraction(1), Fraction(-3)]

    def plus(a, b):
        return a + b

    # λ·a = 0: виконуються 2, 3, 4; порушена лише 5
    assert set(L.axiom_violations(scalars, vectors, plus, lambda lam, a: 0 * a)) == {5}
    # λ·a = λ²a: порушена лише 3
    assert set(L.axiom_violations(scalars, vectors, plus, lambda lam, a: lam * lam * a)) == {3}
    # ℂ над ℂ з λ·a = (Re λ)a: порушена лише 4
    cs = [0, 1, 2, 1j, 2 + 1j, -1j]
    cv = [1.0 + 0j, 1j, 2 - 1j]
    viol = L.axiom_violations(cs, cv, lambda a, b: a + b, lambda lam, a: complex(lam).real * a)
    assert set(viol) == {4}


@settings(max_examples=200, deadline=None)
@given(vec3, vec3)
def test_commutativity_derivation(a, b):
    """(1 + 1)(a + b) двома способами: a + a + b + b = a + b + a + b ⇒ a + b = b + a."""
    lhs = add(add(a, a), add(b, b))  # (1+1)a + (1+1)b
    rhs = add(add(a, b), add(a, b))  # 1(a+b) + 1(a+b)
    assert lhs == rhs


# ── Наслідки 1)–6) ─────────────────────────────────────────────────────────────


@settings(max_examples=200, deadline=None)
@given(frac, frac, vec3, vec3)
def test_consequences(lam, mu, a, b):
    zero = (0, 0, 0)
    neg = smul(-1, a)
    assert smul(lam, zero) == zero
    assert smul(lam, neg) == smul(-lam, a)
    assert smul(lam, add(a, smul(-1, b))) == add(smul(lam, a), smul(-lam, b))
    assert smul(0, a) == zero
    assert add(a, neg) == zero
    assert smul(lam - mu, a) == add(smul(lam, a), smul(-mu, a))


# ── Підпростори ────────────────────────────────────────────────────────────────


def test_subspaces_and_non_subspaces():
    rng = np.random.default_rng(1)
    vs = [*list(rng.normal(size=(30, 3))), np.array([1.0, 2, -3]), np.array([2.0, 0, -2])]
    scalars = [-2.0, -1.0, 0.0, 0.5, 3.0]

    def plane(v):  # x + y + z = 0
        return abs(v.sum()) < 1e-9

    def affine(v):  # x + y + z = 1
        return abs(v.sum() - 1) < 1e-9

    def octant(v):
        return bool(np.all(v >= -1e-12))

    def two_lines(v):  # вісь x ∪ вісь y
        return (abs(v[1]) < 1e-12 and abs(v[2]) < 1e-12) or (
            abs(v[0]) < 1e-12 and abs(v[2]) < 1e-12
        )

    pts = [*vs, np.array([1.0, 0, 0]), np.array([0, 1.0, 0]), np.array([1.0, 0, 0])]
    pts += [np.array([0.5, 0.5, 0.0])]
    assert L.is_subspace_sample(plane, pts, scalars) is None
    assert L.is_subspace_sample(affine, pts, scalars)[0] == "sum"
    assert L.is_subspace_sample(octant, pts, scalars)[0] == "scale"
    assert L.is_subspace_sample(two_lines, pts, scalars)[0] == "sum"


def test_subspaces_of_f2_cubed():
    """Підпростори 𝔽₂³: 1 нульовий, 7 прямих, 7 площин, 1 весь — 16."""
    vecs = list(itertools.product(range(2), repeat=3))

    def closed(s):
        return all(tuple((x + y) % 2 for x, y in zip(a, b, strict=True)) in s for a in s for b in s)

    subsets = (
        frozenset(c) | {(0, 0, 0)} for r in range(0, 8) for c in itertools.combinations(vecs[1:], r)
    )
    subspaces = {s for s in subsets if closed(s)}
    sizes = sorted(len(s) for s in subspaces)
    assert len(subspaces) == 16
    assert sizes.count(2) == 7 and sizes.count(4) == 7


# ── Базис і координати; пропозиція 1 ───────────────────────────────────────────


@settings(max_examples=100, deadline=None)
@given(st.integers(0, 10**6))
def test_coordinates_unique_and_linear(seed):
    rng = np.random.default_rng(seed)
    b = rng.normal(size=(3, 3)) + 3 * np.eye(3)
    a, c = rng.normal(size=3), rng.normal(size=3)
    lam = rng.normal()
    xa, xc = L.coordinates(b, a), L.coordinates(b, c)
    assert np.allclose(b @ xa, a)
    assert np.allclose(L.coordinates(b, a + c), xa + xc)  # φ(a + b) = φ(a) + φ(b)
    assert np.allclose(L.coordinates(b, lam * a), lam * xa)  # φ(λa) = λφ(a)


def test_collinear_is_not_basis():
    with pytest.raises(np.linalg.LinAlgError):
        L.coordinates(np.array([[1.0, 2.0], [2.0, 4.0]]), [1.0, 0.0])


def test_basis_conditioning():
    mono = [L.basis_condition(d, "monomial") for d in (5, 10, 15, 20)]
    cheb = [L.basis_condition(d, "chebyshev") for d in (5, 10, 15, 20)]
    assert all(b > 10 * a for a, b in itertools.pairwise(mono))  # експоненційне зростання
    assert max(cheb) < 5


# ── Задачі ─────────────────────────────────────────────────────────────────────


def test_problem_coordinates_example():
    """a = (5, 1) у базисі e₁ = (1, 1), e₂ = (1, −1): a = 3e₁ + 2e₂."""
    b = np.array([[1.0, 1.0], [1.0, -1.0]])
    assert np.allclose(L.coordinates(b, [5.0, 1.0]), [3.0, 2.0])


def test_problem_polynomials_subspace():
    """{p : p(1) = 0} — підпростір многочленів степеня ≤ 3; {p : p(1) = 1} — ні."""
    rng = np.random.default_rng(2)
    for _ in range(50):
        p, q = rng.normal(size=4), rng.normal(size=4)
        p -= np.polyval(p, 1) * np.array([0, 0, 0, 1])
        q -= np.polyval(q, 1) * np.array([0, 0, 0, 1])
        lam = rng.normal()
        assert abs(np.polyval(p + q, 1)) < 1e-9 and abs(np.polyval(lam * p, 1)) < 1e-9
    one = np.array([0, 0, 0, 1.0])
    assert np.polyval(one + one, 1) == 2


def test_problem_bases_of_f2_squared():
    """Упорядкованих базисів 𝔽₂²: (4 − 1)(4 − 2) = 6; 𝔽₃²: (9 − 1)(9 − 3) = 48."""
    for p, expected in ((2, 6), (3, 48)):
        vecs = list(itertools.product(range(p), repeat=2))
        count = sum(
            1 for u, v in itertools.product(vecs, repeat=2) if (u[0] * v[1] - u[1] * v[0]) % p
        )
        assert count == expected
