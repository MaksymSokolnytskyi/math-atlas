"""§08.04 Вінберга (с. 360–371): алгебра Грассмана, координати Плюккера, пфаффіан."""

from __future__ import annotations

import math
from itertools import combinations, permutations, product

import numpy as np
import pytest
from hypothesis import given, settings
from hypothesis import strategies as st

from mathkit.core import grassmann as G
from mathkit.core import symmetric as S

seeds = st.integers(0, 10_000)


def close(u, v, tol=1e-9):
    return all(abs(u.get(k, 0) - v.get(k, 0)) < tol for k in {*u, *v})


def rand(rng, n, p):
    return {k: float(rng.normal()) for k in G.basis(n, p)}


def skew(rng, n):
    a = rng.normal(size=(n, n))
    return a - a.T


def test_dimension():
    for n in range(7):
        assert sum(len(G.basis(n, p)) for p in range(n + 1)) == 2**n
        assert not G.basis(n, n + 1)


@given(seeds)
@settings(max_examples=25, deadline=None)
def test_algebra_is_associative_and_supercommutative(seed):
    rng = np.random.default_rng(seed)
    n = 5
    p, q, r = rng.integers(0, 4, size=3)
    u, v, w = rand(rng, n, p), rand(rng, n, q), rand(rng, n, r)
    assert close(G.wedge(G.wedge(u, v), w), G.wedge(u, G.wedge(v, w)))
    sgn = (-1) ** (p * q)
    assert close(G.wedge(u, v), {k: sgn * c for k, c in G.wedge(v, u).items()})


def test_even_square_need_not_vanish():
    # для векторів x ∧ x = 0, але для бівектора (e₁∧e₂ + e₃∧e₄)² = 2 e₁∧e₂∧e₃∧e₄
    a = {(0, 1): 1.0, (2, 3): 1.0}
    assert G.wedge(a, a) == {(0, 1, 2, 3): 2.0}


@given(seeds, st.integers(2, 4))
@settings(max_examples=20, deadline=None)
def test_eq57_alt_is_projector(seed, p):
    rng = np.random.default_rng(seed)
    t = G.alternate(rng.normal(size=(3,) * p))
    assert G.is_alternating(t)
    assert np.allclose(G.alternate(t), t)
    if p > 3:
        assert np.allclose(t, 0)  # Λᵖ(V) = 0 при p > n
    assert np.allclose(S.symmetrize(t), 0)


def test_prop2_basis_images():
    # Alt(e₁⊗e₂⊗e₃) має ±1/6 на перестановках і нулі там, де індекси повторюються
    t = np.zeros((3, 3, 3))
    t[0, 1, 2] = 1
    a = G.alternate(t)
    for idx in product(range(3), repeat=3):
        assert a[idx] == pytest.approx(G.sign(idx) / 6)


@given(seeds)
@settings(max_examples=20, deadline=None)
def test_eq60_61_wedge_of_functions(seed):
    rng = np.random.default_rng(seed)
    n, p, q = 4, 2, 1
    al, be = G.alternate(rng.normal(size=(n,) * p)), rng.normal(size=n)
    xs = rng.normal(size=(p + q, n))
    lhs = np.einsum("ijk,i,j,k->", G.wedge_forms(al, be), *xs)
    rhs = sum(
        G.sign(i + j) * (xs[i[0]] @ al @ xs[i[1]]) * (be @ xs[j[0]])
        for i in combinations(range(3), 2)
        for j in [tuple(set(range(3)) - set(i))]
    )
    assert lhs == pytest.approx(rhs * math.factorial(p) * math.factorial(q) / math.factorial(p + q))
    a = rng.normal(size=(3, n))
    w = G.wedge_forms(G.wedge_forms(a[0], a[1]), a[2])
    assert np.einsum("ijk,i,j,k->", w, *xs) == pytest.approx(np.linalg.det(a @ xs.T) / 6)


@given(seeds)
@settings(max_examples=25, deadline=None)
def test_thm1_dependence_and_subspaces(seed):
    rng = np.random.default_rng(seed)
    n, p = 5, 3
    a = rng.normal(size=(p, n))
    dep = np.vstack([a[:2], rng.normal(size=2) @ a[:2]])
    assert max(map(abs, G.plucker(dep).values())) < 1e-10
    c = rng.normal(size=(p, p))
    mu, nu = G.plucker(a), G.plucker(c @ a)
    d = np.linalg.det(c)
    assert close(nu, {k: d * v for k, v in mu.items()})  # той самий підпростір — множник det C
    b = np.vstack([a[:2], rng.normal(size=n)])  # інший підпростір — не пропорційні
    m = np.array([list(mu.values()), list(G.plucker(b).values())])
    assert np.linalg.matrix_rank(m) == 2


@given(seeds)
@settings(max_examples=20, deadline=None)
def test_eq63_minors(seed):
    rng = np.random.default_rng(seed)
    a = rng.normal(size=(3, 5))
    assert close(G.plucker(a), G.wedge(*map(G.vector, a)))


@given(seeds, st.sampled_from([(4, 2), (5, 2), (5, 3), (6, 3)]))
@settings(max_examples=25, deadline=None)
def test_thm2_plucker_relations(seed, shape):
    n, p = shape
    rng = np.random.default_rng(seed)
    mu = G.plucker(rng.normal(size=(p, n)))
    assert max(map(abs, G.plucker_defects(mu, n, p))) < 1e-9 * max(map(abs, mu.values())) ** 2
    back = G.plucker(G.from_plucker(mu, n, p))
    assert close(mu, back, 1e-8 * max(map(abs, mu.values())))
    # випадковий p-вектор співвідношень не задовольняє
    assert max(map(abs, G.plucker_defects(rand(rng, n, p), n, p))) > 1e-6


@given(seeds)
@settings(max_examples=25, deadline=None)
def test_ex1_single_relation(seed):
    mu = rand(np.random.default_rng(seed), 4, 2)
    q = mu[0, 1] * mu[2, 3] + mu[1, 2] * mu[0, 3] - mu[0, 2] * mu[1, 3]
    for d in G.plucker_defects(mu, 4, 2):
        assert min(abs(d), abs(abs(d) - abs(q))) < 1e-9
    a = np.zeros((4, 4))
    for (i, j), v in mu.items():
        a[i, j], a[j, i] = v, -v
    assert G.pfaffian(a) == pytest.approx(q)


@given(seeds)
@settings(max_examples=25, deadline=None)
def test_ex2_and_annihilator_criterion(seed):
    rng = np.random.default_rng(seed)
    for n in (3, 4, 5):
        w = rand(rng, n, n - 1)
        assert max(map(abs, G.plucker_defects(w, n, n - 1))) < 1e-9
        assert len(G.annihilator(w, n)) == n - 1
    a = rng.normal(size=(2, 5))
    ker = G.annihilator(G.plucker(a), 5)
    assert len(ker) == 2 and np.linalg.matrix_rank(np.vstack([a, ker]), tol=1e-8) == 2
    assert len(G.annihilator(rand(rng, 5, 2), 5)) < 2


@given(seeds, st.sampled_from([2, 4, 6]))
@settings(max_examples=25, deadline=None)
def test_thm3_pfaffian(seed, n):
    rng = np.random.default_rng(seed)
    a, c = skew(rng, n), rng.normal(size=(n, n))
    pf = G.pfaffian(a)
    assert pf == pytest.approx(G.pfaffian_sum(a))
    assert pf**2 == pytest.approx(np.linalg.det(a))
    assert G.pfaffian(c @ a @ c.T) == pytest.approx(np.linalg.det(c) * pf, rel=1e-6)


def test_eq72_power_of_bivector():
    a = skew(np.random.default_rng(3), 6)
    w = {(i, j): a[i, j] for i, j in combinations(range(6), 2)}
    assert G.wedge(w, w, w)[tuple(range(6))] == pytest.approx(6 * G.pfaffian(a))


def test_pfaffian_number_of_terms():
    assert [sum(1 for _ in G.matchings(tuple(range(2 * m)))) for m in range(5)] == [
        1,
        1,
        3,
        15,
        105,
    ]


@given(seeds)
@settings(max_examples=25, deadline=None)
def test_ex3_rank_two(seed):
    rng = np.random.default_rng(seed)
    x, y = rng.normal(size=(2, 5))
    a = np.outer(x, y) - np.outer(y, x)
    assert np.linalg.matrix_rank(a) == 2
    b = skew(rng, 4)
    w = {(i, j): b[i, j] for i, j in combinations(range(4), 2)}
    assert (abs(G.pfaffian(b)) < 1e-9) == (len(G.annihilator(w, 4)) == 2)


def test_problem1_decomposition():
    rng = np.random.default_rng(0)
    t = rng.normal(size=(3, 3))
    assert np.allclose(S.symmetrize(t) + G.alternate(t), t)
    for n, p in ((2, 3), (3, 3), (2, 4)):
        assert S.dimension(n, p) + math.comb(n, p) < n**p


@given(seeds)
@settings(max_examples=25, deadline=None)
def test_problem2_trace_and_powers(seed):
    rng = np.random.default_rng(seed)
    a, b = rng.normal(size=(2, 4, 4))
    assert np.trace(G.exterior_power(a, 2)) == pytest.approx(
        (np.trace(a) ** 2 - np.trace(a @ a)) / 2
    )
    assert G.exterior_power(a, 4)[0, 0] == pytest.approx(np.linalg.det(a))
    for p in (1, 2, 3):  # Коші — Біне: Λᵖ(𝒜ℬ) = Λᵖ𝒜 Λᵖℬ
        assert np.allclose(
            G.exterior_power(a @ b, p), G.exterior_power(a, p) @ G.exterior_power(b, p)
        )
    t = 0.7
    char = sum(t**p * np.trace(G.exterior_power(a, p)) for p in range(5))
    assert char == pytest.approx(np.linalg.det(np.eye(4) + t * a))
    # Λ і S взаємно обернені: Σ (−1)ᵖ tr Λᵖ · tr S^{q−p} = 0
    q = 3
    s = sum(
        (-1) ** p
        * np.trace(G.exterior_power(a, p))
        * (np.trace(S.symmetric_power(a, q - p)) if p < q else 1.0)
        for p in range(q + 1)
    )
    assert abs(s) < 1e-8


@given(seeds)
@settings(max_examples=20, deadline=None)
def test_gram_is_squared_length(seed):
    a = np.random.default_rng(seed).normal(size=(2, 4))
    assert sum(v**2 for v in G.plucker(a).values()) == pytest.approx(np.linalg.det(a @ a.T))


@given(seeds)
@settings(max_examples=20, deadline=None)
def test_problem3_4_interior_product(seed):
    rng = np.random.default_rng(seed)
    n, p, q = 5, 2, 3
    xs, al = rng.normal(size=(p, n)), rng.normal(size=(q, n))
    lhs = G.interior(G.plucker(xs), G.plucker(al))
    rhs: dict = {}
    for i in permutations(range(q), p):
        j = tuple(k for k in range(q) if k not in i)
        c = G.sign(i + j) * math.prod(al[a] @ x for a, x in zip(i, xs, strict=True))
        for k in range(n):
            rhs[k,] = rhs.get((k,), 0.0) + c * al[j[0], k]
    assert close(lhs, rhs, 1e-8)
    # задача 4: розкладний p-вектор переходить у розкладний — анулятор підпростору
    top = {tuple(range(n)): 1.7}
    dual = G.interior(G.plucker(xs), top)
    ker = G.annihilator(dual, n)
    assert len(ker) == n - p
    assert np.allclose(ker @ xs.T, 0, atol=1e-8)


# ── задачі ───────────────────────────────────────────────────────────────────


def line(a, b):
    """Плюккерові координати прямої через точки a, b ∈ ℝ³ (однорідна координата — нульова)."""
    return G.wedge(G.vector([1, *a]), G.vector([1, *b]))


def test_task_lines():
    # l: (0,0,0)–(1,1,0); m: (1,0,t)–(0,1,1): перетин лише при t = −1
    top = (0, 1, 2, 3)
    for t in (-2.0, -1.0, 0.0, 3.0):
        v = G.wedge(line((0, 0, 0), (1, 1, 0)), line((1, 0, t), (0, 1, 1))).get(top, 0.0)
        assert abs(v) == pytest.approx(abs(1 + t))
    # відстань між мимобіжними: |l ∧ m| / |u × v|
    a, b, c, d = np.array([[0, 0, 0], [1, 1, 0], [1, 0, 0], [0, 1, 1]], float)
    val = G.wedge(line(a, b), line(c, d))[top]
    u, v = b - a, d - c
    dist = abs((c - a) @ np.cross(u, v)) / np.linalg.norm(np.cross(u, v))
    assert (
        abs(val) / np.linalg.norm(np.cross(u, v))
        == pytest.approx(dist)
        == pytest.approx(1 / math.sqrt(6))
    )


@given(seeds)
@settings(max_examples=20, deadline=None)
def test_task_cartan_lemma(seed):
    rng = np.random.default_rng(seed)
    n, p = 6, 3
    x = rng.normal(size=(p, n))
    for sym in (True, False):
        c = rng.normal(size=(p, p))
        c = c + c.T if sym else c
        y = c @ x
        total: dict = {}
        for i in range(p):
            for k, v in G.wedge(G.vector(x[i]), G.vector(y[i])).items():
                total[k] = total.get(k, 0.0) + v
        assert (max(map(abs, total.values())) < 1e-9) == sym


def test_task_dpp():
    # схожість товарів 1 і 2 — 0,9; третій — незалежний
    k = np.array([[1, 0.9, 0], [0.9, 1, 0], [0, 0, 1]])
    z = np.linalg.det(np.eye(3) + k)
    prob = {
        s: np.linalg.det(k[np.ix_(s, s)]) / z for p in range(4) for s in combinations(range(3), p)
    }
    assert z == pytest.approx(6.38)
    assert sum(prob.values()) == pytest.approx(1)
    assert prob[0, 1] == pytest.approx(0.19 / 6.38)
    assert prob[0, 2] / prob[0, 1] == pytest.approx(1 / 0.19)
    lam = np.linalg.eigvalsh(k)
    size = sum(len(s) * v for s, v in prob.items())
    assert size == pytest.approx(np.sum(lam / (1 + lam))) == pytest.approx(1.2461, abs=1e-4)


def test_task_dominoes():
    def brute(r, c, used=frozenset()):
        free = next(((i, j) for i in range(r) for j in range(c) if (i, j) not in used), None)
        if free is None:
            return 1
        i, j = free
        return sum(
            brute(r, c, used | {free, nb})
            for nb in ((i + 1, j), (i, j + 1))
            if nb[0] < r and nb[1] < c and nb not in used
        )

    for r, c in ((2, 3), (2, 5), (3, 4), (4, 4), (4, 5)):
        assert abs(G.pfaffian(G.kasteleyn(r, c))) == pytest.approx(brute(r, c))
    assert abs(G.pfaffian(G.kasteleyn(8, 8))) == pytest.approx(12_988_816)
    # без вибору знаків пфаффіан бреше: для 2 × 2 доданки скорочуються
    k = np.zeros((4, 4))
    for i, j in ((0, 1), (2, 3), (0, 2), (1, 3)):
        k[i, j], k[j, i] = 1, -1
    assert G.pfaffian_sum(k) == 0 and abs(G.pfaffian_sum(G.kasteleyn(2, 2))) == 2


def test_task_two_fermions():
    # ⟨(x₁ − x₂)²⟩ для двох частинок у ящику [0, 1], стани n = 1, 2
    x = (np.arange(1200) + 0.5) / 1200
    f, g = (math.sqrt(2) * np.sin(k * math.pi * x) for k in (1, 2))
    d2 = (x[:, None] - x[None]) ** 2
    prod_ = np.outer(f, g)
    val = {
        "різні": np.mean(d2 * prod_**2),
        "ферміони": np.mean(d2 * (prod_ - prod_.T) ** 2 / 2),
        "бозони": np.mean(d2 * (prod_ + prod_.T) ** 2 / 2),
    }
    base, exch = 1 / 6 - 5 / (8 * math.pi**2), 512 / (81 * math.pi**4)
    assert val["різні"] == pytest.approx(base, abs=1e-5) == pytest.approx(0.1033, abs=1e-4)
    assert (
        val["ферміони"] == pytest.approx(base + exch, abs=1e-5) == pytest.approx(0.1682, abs=1e-4)
    )
    assert val["бозони"] == pytest.approx(base - exch, abs=1e-5) == pytest.approx(0.0384, abs=1e-4)


def test_dpp_sampler_matches_minors():
    k = np.array([[1, 0.9, 0], [0.9, 1, 0], [0, 0, 1]])
    rng = np.random.default_rng(1)
    count: dict = {}
    n = 6000
    for _ in range(n):
        s = tuple(G.dpp_sample(k, rng))
        count[s] = count.get(s, 0) + 1
    for p in range(4):
        for s in combinations(range(3), p):
            exact = np.linalg.det(k[np.ix_(s, s)]) / 6.38
            assert count.get(s, 0) / n == pytest.approx(exact, abs=0.025)


def test_app_electromagnetic_pfaffian():
    rng = np.random.default_rng(2)
    e, b = rng.normal(size=(2, 3))
    f = np.zeros((4, 4))
    f[0, 1:] = e
    f[1, 2], f[1, 3], f[2, 3] = b[2], -b[1], b[0]
    f -= f.T
    assert G.pfaffian(f) == pytest.approx(e @ b)
    assert np.linalg.det(f) == pytest.approx((e @ b) ** 2)
    e -= (e @ b) / (b @ b) * b  # E ⊥ B: форма розкладна, ранг 2
    f[0, 1:], f[1:, 0] = e, -e
    assert np.linalg.matrix_rank(f, tol=1e-9) == 2
