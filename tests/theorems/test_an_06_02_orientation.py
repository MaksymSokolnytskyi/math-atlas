"""§06.02 Шварца (т. 2, с. 97–110): орієнтація, теореми 10–11, векторний добуток N−1 векторів."""

from __future__ import annotations

import itertools
import math

import numpy as np
import pytest
from hypothesis import assume, given, settings
from hypothesis import strategies as st

from mathkit.core import exterior_forms as X
from mathkit.core import orientation as R

seeds = st.integers(0, 10_000)


def rnd(seed, *shape):
    return np.random.default_rng(seed).normal(size=shape)


@given(seeds, st.integers(1, 5))
@settings(max_examples=60, deadline=None)
def test_two_classes(seed, n):
    a, b, c = rnd(seed, 3, n, n)
    s = R.orientation
    assume(min(abs(np.linalg.det(m)) for m in (a, b, c)) > 1e-3)
    assert s(a, a) == 1 and s(a, b) == s(b, a) and s(a, c) == s(a, b) * s(b, c)
    assert (s(a, c) == 1) or (s(b, c) == 1) or s(a, b) == 1  # третього класу немає


def test_remark2_permutation():
    from mathkit.core.groups import sign

    for p in itertools.permutations(range(4)):
        assert R.orientation(np.eye(4)[list(p)]) == sign(p)


def test_eq2_forms_and_bases():
    e2 = rnd(1, 3, 3)
    delta = np.linalg.det(e2)
    dual = np.linalg.inv(e2).T  # рядки — координатні форми нового базису
    assert np.linalg.det(dual @ e2.T) == pytest.approx(1)
    assert np.linalg.det(dual) == pytest.approx(1 / delta)


@given(seeds, st.integers(1, 4))
@settings(max_examples=60, deadline=None)
def test_thm10_complex_orientation(seed, n):
    r = np.random.default_rng(seed)
    a = r.normal(size=(n, n)) + 1j * r.normal(size=(n, n))
    assert np.linalg.det(R.realification(a)) == pytest.approx(abs(np.linalg.det(a)) ** 2, rel=1e-6)


def test_conjugation_reverses():
    # антилінійне z ↦ z̄ на ℂⁿ: знак (−1)ⁿ
    for n in range(1, 5):
        assert np.linalg.det(np.diag([1, -1] * n)) == (-1) ** n


def test_eq9_11_alpha():
    n = 5
    e = np.eye(n)
    for p in range(n + 1):
        for j in itertools.combinations(range(n), p):
            k = tuple(i for i in range(n) if i not in j)
            a = R.alpha(e[list(j)], n)
            assert a.pop(k) == pytest.approx(R.alpha_sign(j, n))
            assert all(abs(v) < 1e-12 for v in a.values())
    for j in range(n):
        assert R.alpha_sign([j], n) == (-1) ** (n - 1 - j)  # (11₂), j від нуля


@given(seeds, st.integers(2, 6))
@settings(max_examples=60, deadline=None)
def test_thm11_vector_product(seed, n):
    xs = rnd(seed, n - 1, n)
    z = R.vector_product(*xs)
    y = rnd(seed + 1, n)
    assert R.mixed(y, *xs) == pytest.approx(z @ y, abs=1e-8)  # (12)–(13)
    assert np.allclose(xs @ z, 0, atol=1e-8)
    assert np.linalg.norm(z) == pytest.approx(R.parallelepiped(xs), rel=1e-6)
    assert R.mixed(z, *xs) > 0  # базис (Z, X₁, …) додатний
    w = xs.copy()
    w[-1] = w[:-1].sum(axis=0) if n > 2 else 0 * w[-1]
    assert np.allclose(R.vector_product(*w), 0, atol=1e-8)


def test_remark_dimension_2_and_3():
    assert np.allclose(R.vector_product([1, 0]), [0, -1])  # поворот на −π/2
    a, b = rnd(3, 2, 3)
    assert np.allclose(R.vector_product(a, b), np.cross(a, b))


def test_sign_shift():
    # ξ(X₁, …, X_N) = (−1)^{N−1} ([X₁ … X_{N−1}] | X_N)
    for n in range(2, 7):
        xs = rnd(n, n, n)
        assert R.mixed(*xs) == pytest.approx((-1) ** (n - 1) * R.vector_product(*xs[:-1]) @ xs[-1])


# ── вправи й задачі ────────────────────────────────────────────────────────────


def test_ex_polynomial_flip():
    for n in range(8):
        assert math.prod((-1) ** k for k in range(n + 1)) == (-1) ** (n * (n + 1) // 2)
    from mathkit.core.linear_operators import transpose_matrix

    for n in range(1, 5):
        assert round(np.linalg.det(transpose_matrix(n))) == (-1) ** (n * (n - 1) // 2)


def test_task_four_dimensional():
    xs = [[1, 0, 0, 1], [0, 1, 0, 1], [0, 0, 1, 1]]
    z = R.vector_product(*xs)
    assert np.allclose(z, [1, 1, 1, -1])
    assert np.linalg.norm(z) / 6 == pytest.approx(1 / 3)


@given(seeds)
@settings(max_examples=40, deadline=None)
def test_task_normals(seed):
    a = rnd(seed, 3, 3)
    assume(abs(np.linalg.det(a)) > 0.05)
    u, v = rnd(seed + 1, 2, 3)
    assert np.allclose(np.cross(a @ u, a @ v), R.cofactor(a) @ np.cross(u, v))
    q = np.linalg.qr(a)[0]
    assert np.allclose(np.cross(q @ u, q @ v), np.linalg.det(q) * q @ np.cross(u, v))


def test_task_mirror_lorentz():
    m = R.mirror([0.3, -1.0, 2.0])
    e, b, v = rnd(8, 3, 3)
    force = e + np.cross(v, b)
    b_mirror = np.linalg.det(m) * m @ b
    assert np.allclose(m @ e + np.cross(m @ v, b_mirror), m @ force)
    assert (m @ e) @ b_mirror == pytest.approx(-(e @ b))  # E·B — псевдоскаляр
    f = X.fields(X.faraday(e, b))
    assert np.allclose(f[0], e) and np.allclose(f[1], b)


def test_task_chirality():
    # відстані не бачать різниці, мішаний добуток бачить
    atoms = np.array([[0, 0, 1.0], [1.3, 0, -0.4], [-0.7, 1.5, -0.3], [-0.6, -1.1, -0.5]])
    other = atoms @ R.mirror([1, 0, 0]).T
    d = lambda p: np.linalg.norm(p[:, None] - p[None], axis=-1)  # noqa: E731
    assert np.allclose(d(atoms), d(other))
    chi = lambda p: R.mixed(*(p[1:] - p[0]))  # noqa: E731
    assert chi(other) == pytest.approx(-chi(atoms)) and abs(chi(atoms)) > 1


def test_task_conformal_area():
    # f(z) = z + z²/2 на одиничному крузі: площа 3π/2
    r = (np.arange(400) + 0.5) / 400
    t = 2 * np.pi * np.arange(400) / 400
    z = r[:, None] * np.exp(1j * t)
    area = (np.abs(1 + z) ** 2 * r[:, None]).sum() / 400 * 2 * np.pi / 400
    assert area == pytest.approx(1.5 * math.pi, rel=1e-5)
    b = np.exp(1j * t) + np.exp(2j * t) / 2
    shoelace = 0.5 * np.sum((np.conj(b) * np.roll(b, -1)).imag)
    assert shoelace == pytest.approx(1.5 * math.pi, rel=1e-3)
