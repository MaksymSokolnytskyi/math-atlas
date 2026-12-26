"""Вінберг, гл. 8 §3 (с. 353–360) як тести: симетричний степінь, симетрування (42)–(46), поляризація
(47)–(49), перманент (50)–(51), симетричний степінь оператора (52)–(53), зауваження про додатну
характеристику й задачі нотатки."""

from __future__ import annotations

import math
from itertools import combinations, permutations, product

import numpy as np
import pytest
from hypothesis import given, settings
from hypothesis import strategies as st

from mathkit.core import symmetric as S

SEEDS = st.integers(0, 10_000)
FAST = settings(max_examples=20, deadline=None)


def _outer(*xs):
    t = np.array(1.0)
    for x in xs:
        t = np.multiply.outer(t, x)
    return t


@given(SEEDS)
@FAST
def test_eq43_permutation_action(seed):
    """(43): (T^σ)^τ = T^{στ} для (x₁⊗…⊗x_p)^σ = x_{σ(1)}⊗…⊗x_{σ(p)}."""
    rng = np.random.default_rng(seed)
    t = rng.normal(size=(2, 2, 2))
    s, u = rng.permutation(3), rng.permutation(3)
    xs = rng.normal(size=(3, 2))
    assert np.allclose(np.transpose(_outer(*xs), s), _outer(*xs[s]))
    assert np.allclose(np.transpose(np.transpose(t, s), u), np.transpose(t, s[u]))


@given(SEEDS)
@FAST
def test_eq44_projector(seed):
    rng = np.random.default_rng(seed)
    t = rng.normal(size=(3, 3, 3))
    s = S.symmetrize(t)
    assert S.is_symmetric(s) and np.allclose(S.symmetrize(s), s)


@pytest.mark.parametrize(("n", "p"), [(2, 2), (2, 4), (3, 2), (3, 3), (4, 2)])
def test_prop2_dimension(n, p):
    """Ранг проєктора Sym дорівнює числу одночленів C(n + p − 1, p)."""
    basis = [S.symmetrize(_outer(*np.eye(n)[list(i)])).ravel() for i in product(range(n), repeat=p)]
    rank = np.linalg.matrix_rank(np.array(basis))
    assert rank == S.dimension(n, p) == len(S.monomials(n, p))


@given(SEEDS)
@FAST
def test_eq46_algebra(seed):
    """T ∨ U = Sym(T ⊗ U): комутативне, асоціативне, відповідає множенню многочленів."""
    rng = np.random.default_rng(seed)
    t, u, w = S.symmetrize(rng.normal(size=(2, 2))), rng.normal(size=2), rng.normal(size=2)
    assert np.allclose(S.vee(t, u), S.vee(u, t))
    assert np.allclose(S.vee(S.vee(t, u), w), S.vee(t, S.vee(u, w)))
    x = rng.normal(size=2)
    lhs = S.evaluate_poly(S.restitution(S.vee(t, u)), x)
    assert lhs == pytest.approx(x @ t @ x * (u @ x), abs=1e-9)


def test_symmetric_tensors_not_subalgebra():
    e1, e2 = np.eye(2)
    assert not S.is_symmetric(np.multiply.outer(e1, e2))


@given(SEEDS)
@FAST
def test_prop3_polarization_is_inverse(seed):
    rng = np.random.default_rng(seed)
    alpha = S.symmetrize(rng.normal(size=(3, 3, 3)))
    assert np.allclose(S.polarize(S.restitution(alpha)), alpha)
    f = {a: float(rng.normal()) for a in product(range(4), repeat=3) if sum(a) == 3}
    back = S.restitution(S.polarize(f))
    assert all(back[a] == pytest.approx(f[a]) for a in f)


@given(SEEDS)
@FAST
def test_polarization_by_differences(seed):
    rng = np.random.default_rng(seed)
    alpha = S.symmetrize(rng.normal(size=(2, 2, 2)))
    f = S.restitution(alpha)
    xs = rng.normal(size=(3, 2))
    got = S.polarize_by_differences(lambda x: S.evaluate_poly(f, x), xs)
    assert got == pytest.approx(np.einsum("ijk,i,j,k", alpha, *xs), abs=1e-9)


@given(SEEDS)
@FAST
def test_example1(seed):
    """Поляризація x₁³ + x₂²x₃."""
    x, y, z = np.random.default_rng(seed).normal(size=(3, 3))
    alpha = S.polarize({(3, 0, 0): 1.0, (0, 2, 1): 1.0})
    want = x[0] * y[0] * z[0] + (x[2] * y[1] * z[1] + x[1] * y[2] * z[1] + x[1] * y[1] * z[2]) / 3
    assert np.einsum("ijk,i,j,k", alpha, x, y, z) == pytest.approx(want)


def test_remark1_characteristic_two():
    """char 2: x₁y₂ + x₂y₁ ↦ 2x₁x₂ = 0; многочлен x₁x₂ не є f_α для жодної симетричної α."""
    images = set()
    for a, b, c in product(
        range(2), repeat=3
    ):  # α = (a b; b c) над 𝔽₂, f = a x₁² + 2b x₁x₂ + c x₂²
        images.add((a, 2 * b % 2, c))
    assert (0, 1, 0) not in images and len(images) == 4


def test_remark2_dimension_one():
    """T_p(V) → S_p(V) не ін'єктивне при p, n > 1, а при n = 1 — ізоморфізм."""
    skew = np.array([[0.0, 1.0], [-1.0, 0.0]])
    assert S.restitution(skew) == {}
    assert S.restitution(np.full((1, 1, 1), 5.0)) == {(3,): 5.0}


@given(SEEDS)
@FAST
def test_eq50_shuffle_formula(seed):
    rng = np.random.default_rng(seed)
    a, b = S.symmetrize(rng.normal(size=(2, 2))), rng.normal(size=2)
    xs = rng.normal(size=(3, 2))
    total = 0.0
    for i, j in combinations(range(3), 2):
        k = 3 - i - j
        total += (xs[i] @ a @ xs[j]) * (b @ xs[k])
    want = math.factorial(2) * 1 / math.factorial(3) * total
    assert np.einsum("ijk,i,j,k", S.vee(a, b), *xs) == pytest.approx(want, abs=1e-9)


@given(SEEDS)
@FAST
def test_eq51_permanent(seed):
    rng = np.random.default_rng(seed)
    al, xs = rng.normal(size=(3, 3)), rng.normal(size=(3, 3))
    m = al @ xs.T
    brute = sum(math.prod(m[i, s[i]] for i in range(3)) for s in permutations(range(3)))
    assert S.permanent(m) == pytest.approx(brute, abs=1e-9)
    val = np.einsum("ijk,i,j,k", S.symmetrize(_outer(*al)), *xs)
    assert val == pytest.approx(brute / 6, abs=1e-9)


def test_remark3_divided_powers():
    """Без коефіцієнта в (50) p-й степінь лінійної функції дорівнює p!·x₁…x_p, тобто 0 у char p."""

    def shuffle_power(p):  # значення α·…·α (p разів) на (e, …, e), α(e) = 1
        value = 1
        for k in range(2, p + 1):
            value *= math.comb(k, 1)
        return value

    assert [shuffle_power(p) % p for p in (2, 3, 5, 7)] == [0, 0, 0, 0]


@given(SEEDS)
@FAST
def test_eq52_53_symmetric_power(seed):
    rng = np.random.default_rng(seed)
    a, b = rng.normal(size=(2, 3, 3))
    s2 = S.symmetric_power(a, 2)
    assert np.trace(s2) == pytest.approx((np.trace(a) ** 2 + np.trace(a @ a)) / 2)
    assert np.allclose(S.symmetric_power(a @ b, 2), s2 @ S.symmetric_power(b, 2))
    for p in (2, 3):
        assert np.trace(S.symmetric_power(a, p)) == pytest.approx(S.newton_identity(a, p), abs=1e-8)


def test_problem1_eigenvalues():
    """Задача 1 Вінберга: власні числа S²𝒜 — λᵢλⱼ, i ≤ j."""
    lam = np.array([1.0, 2.0, 5.0])
    c = np.array([[1.0, 2, 0], [0, 1, 3], [1, 0, 1]])
    a = c @ np.diag(lam) @ np.linalg.inv(c)
    got = np.sort(np.linalg.eigvals(S.symmetric_power(a, 2)).real)
    want = sorted(lam[i] * lam[j] for i in range(3) for j in range(i, 3))
    assert got == pytest.approx(want, abs=1e-8)


# ── Вправи й задачі ────────────────────────────────────────────────────────────────────────


def test_ex_dimensions():
    assert S.dimension(3, 2) == 6 and S.dimension(3, 4) == 15 and S.dimension(10, 3) == 220
    assert 3**4 == 81


def test_ex_permanent_ones():
    assert S.permanent(np.ones((5, 5))) == pytest.approx(math.factorial(5))


def test_task_polarize():
    """f = x²y: α = ⅓(x₁x₂y₃ + x₁y₂x₃ + y₁x₂x₃); α((1,0),(1,1),(0,1)) = 1/3."""
    alpha = S.polarize({(2, 1): 1.0})
    assert np.einsum("ijk,i,j,k", alpha, [1, 0], [1, 1], [0, 1]) == pytest.approx(1 / 3)


def test_task_matchings():
    """Перманент 0-1 матриці — число досконалих паросполучень; J − E порядку 4 дає 9 безладів."""
    assert S.permanent(np.ones((4, 4)) - np.eye(4)) == pytest.approx(9)


def test_task_symmetric_square_of_rotation():
    """S² повороту на φ: власні числа 1, e^{±2iφ}; слід 1 + 2cos 2φ."""
    phi = 0.4
    r = np.array([[math.cos(phi), -math.sin(phi)], [math.sin(phi), math.cos(phi)]])
    assert np.trace(S.symmetric_power(r, 2)) == pytest.approx(1 + 2 * math.cos(2 * phi))


def test_task_max_on_sphere():
    """Банах: max |α(x, y, z)| на одиничних векторах = max |f(x)|; f = x²y — 2/(3√3)."""
    alpha = S.polarize({(2, 1): 1.0})
    th = np.linspace(0, 2 * math.pi, 181)
    u = np.stack([np.cos(th), np.sin(th)], 1)
    tri = np.abs(np.einsum("ijk,ai,bj,ck->abc", alpha, u, u, u)).max()
    diag = np.abs(np.einsum("ijk,ai,aj,ak->a", alpha, u, u, u)).max()
    assert tri == pytest.approx(diag, abs=1e-3)
    assert diag == pytest.approx(2 / (3 * math.sqrt(3)), abs=1e-3)


def test_task_generating_function():
    """Σ tr S^p𝒜 t^p = 1/det(E − t𝒜)."""
    a, t = np.array([[1.0, 2], [0, 3]]), 0.1
    s = sum(S.newton_identity(a, p) * t**p for p in range(40))
    assert s == pytest.approx(1 / np.linalg.det(np.eye(2) - t * a))
    assert [round(S.newton_identity(a, p)) for p in range(4)] == [1, 4, 13, 40]
