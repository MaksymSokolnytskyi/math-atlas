"""Вінберг, гл. 6 §4 (с. 258–265) — жорданова форма: кореневі вектори й підпростори (означення 1,
приклад 1), пропозиції 1–2 і теорема 1 (розклад у пряму суму кореневих), нільпотентні оператори
(означення 2–3, пропозиції 3–4, теорема 2), теорема 3 і наслідок, задачі 1–3; контрприклади на
умови, нестійкість жорданової форми і задачі (exp(tJ), критичне згасання, рекурентність з
кратним коренем, класифікація нільпотентних 3×3)."""

from __future__ import annotations

import itertools
import random
from fractions import Fraction

import numpy as np
import pytest
from hypothesis import given, settings
from hypothesis import strategies as st

from mathkit.core import linear_operators as L

# Жорданова структура: до трьох різних λ, у кожного 1–3 клітини розміру 1–3; n ≤ 8.
lam_st = st.integers(-3, 3)
blocks_st = st.lists(st.tuples(lam_st, st.integers(1, 3)), min_size=1, max_size=4).filter(
    lambda bs: sum(m for _, m in bs) <= 8
)


def _random_similar(blocks, seed):
    """A = CJC⁻¹ з випадковою цілою оборотною C."""
    rng = random.Random(seed)
    j = L.jordan_matrix(blocks)
    n = len(j)
    while True:
        c = [[rng.randint(-2, 2) for _ in range(n)] for _ in range(n)]
        if L.det_frac(c) != 0:
            break
    return L.mul(L.mul(c, j), L.inverse(c)), j


def _expected(blocks):
    out: dict = {}
    for lam, m in blocks:
        out.setdefault(lam, []).append(m)
    return {lam: sorted(ms, reverse=True) for lam, ms in out.items()}


# ── Кореневі вектори (означення 1, приклад 1, с. 258–259) ─────────────────────────


@settings(max_examples=30, deadline=None)
@given(blocks_st, st.integers(0, 10**6))
def test_def1_root_vectors(blocks, seed):
    """Власні вектори — кореневі висоти 1; якщо e висоти m > 0, то (𝒜 − λℰ)^{m−1}e — власний."""
    a, _ = _random_similar(blocks, seed)
    for lam in {lam for lam, _ in blocks}:
        nm = L.sub_scalar(a, lam)
        for v in L.kernel_basis(L.mat_pow(nm, len(a))):
            m = L.root_height(a, lam, v)
            assert m is not None and m >= 1
            f = L.apply(L.mat_pow(nm, m - 1), v)
            assert any(f) and not any(L.apply(nm, f))
        assert L.root_height(a, lam, [0] * len(a)) == 0


def test_example1_quasi_polynomials():
    """Приклад 1: d/dx у базисі xᵏ/k!·e^{λx} — це J(λ); p(x)e^{λx} — кореневий висоти deg p + 1."""
    lam, m = Fraction(3, 2), 5
    d = L.quasi_poly_derivative(lam, m)
    rng = random.Random(0)
    for _ in range(10):
        c = [Fraction(rng.randint(-4, 4)) for _ in range(m)]
        # q(x) = Σ cₖxᵏ/k!; (q e^{λx})′ = (q′ + λq)e^{λx}; q′ має коефіцієнти cₖ₊₁ у тому ж базисі.
        expected = [(c[k + 1] if k + 1 < m else 0) + lam * c[k] for k in range(m)]
        assert L.apply(d, c) == expected
        deg = max((k for k in range(m) if c[k] != 0), default=-1)
        assert L.root_height(d, lam, c) == deg + 1


@settings(max_examples=30, deadline=None)
@given(blocks_st, st.integers(0, 10**6))
def test_root_subspace_chain_stabilizes(blocks, seed):
    """Ker(𝒜 − λℰ) ⊂ Ker(𝒜 − λℰ)² ⊂ … стабілізується на V^λ; V^λ ⊃ V_λ."""
    a, _ = _random_similar(blocks, seed)
    for lam in {lam for lam, _ in blocks}:
        d = L.kernel_chain(a, lam)
        assert all(x <= y for x, y in itertools.pairwise(d))
        k0 = next(k for k in range(len(d)) if d[k] == d[-1])
        assert all(x < y for x, y in itertools.pairwise(d[: k0 + 1]))
        assert all(x == d[k0] for x in d[k0:])
        assert d[1] <= d[-1]


# ── Пропозиції 1–2, теорема 1 (с. 260–261) ───────────────────────────────────────


@settings(max_examples=30, deadline=None)
@given(blocks_st, st.integers(0, 10**6))
def test_prop1_dim_equals_multiplicity(blocks, seed):
    """dim V^λ(𝒜) = кратність λ як кореня f_𝒜."""
    a, _ = _random_similar(blocks, seed)
    p = L.char_poly(a)
    for lam in {lam for lam, _ in blocks}:
        assert L.root_subspace_dim(a, lam) == L.multiplicity(p, lam)


@settings(max_examples=30, deadline=None)
@given(blocks_st, st.integers(0, 10**6))
def test_prop2_thm1_direct_sum(blocks, seed):
    """Кореневі підпростори незалежні (пропозиція 2) і в сумі дають V (теорема 1)."""
    a, _ = _random_similar(blocks, seed)
    n = len(a)
    vecs = []
    for lam in {lam for lam, _ in blocks}:
        vecs += L.kernel_basis(L.mat_pow(L.sub_scalar(a, lam), n))
    assert len(vecs) == n
    assert L.rank_frac(vecs) == n


def test_thm1_needs_split_polynomial():
    """Без розкладу f_𝒜 на лінійні множники: поворот на 90° над ℝ — f = t² + 1, кореневих
    підпросторів немає, ⊕V^λ = 0 ≠ V."""
    a = [[0, -1], [1, 0]]
    assert L.char_poly(a) == [1, 0, 1]
    for lam in range(-5, 6):
        assert L.root_subspace_dim(a, lam) == 0


# ── Нільпотентні оператори (означення 2–3, пропозиції 3–4, теорема 2) ────────────────


def test_example2_derivative_nilpotent():
    """Приклад 2: d/dx на многочленах степеня ≤ n — нільпотентний висоти n + 1."""
    for n in range(1, 7):
        d = L.derivative_monomial(n)
        assert L.nilpotent_height(d) == n + 1


@settings(max_examples=30, deadline=None)
@given(st.lists(st.integers(1, 4), min_size=1, max_size=3), st.integers(0, 10**6))
def test_prop3_cyclic_independent(sizes, seed):
    """Пропозиція 3: якщо ht e = m, то e, Ne, …, N^{m−1}e лінійно незалежні; комбінація з першим
    ненульовим коефіцієнтом λₖ має висоту m − k."""
    a, _ = _random_similar([(0, s) for s in sizes], seed)
    rng = random.Random(seed)
    for _ in range(5):
        e = [Fraction(rng.randint(-3, 3)) for _ in range(len(a))]
        m = L.root_height(a, 0, e)
        vs = L.cyclic_vectors(a, e) if m else []
        assert len(vs) == m
        if m:
            assert L.rank_frac(vs) == m
            k = rng.randrange(m)
            coeffs = (
                [0] * k + [rng.choice([1, -2, 3])] + [rng.randint(-2, 2) for _ in range(m - k - 1)]
            )
            u = [sum(c * v[i] for c, v in zip(coeffs, vs, strict=True)) for i in range(len(a))]
            assert L.root_height(a, 0, u) == m - k


@settings(max_examples=30, deadline=None)
@given(st.lists(st.integers(1, 4), min_size=1, max_size=4), st.integers(0, 10**6))
def test_thm2_number_of_cyclic_summands(sizes, seed):
    """Теорема 2: V — пряма сума циклічних підпросторів, їх кількість = dim Ker N."""
    a, _ = _random_similar([(0, s) for s in sizes], seed)
    chains = L.jordan_chains(a, 0)
    assert sorted(len(c) for c in chains) == sorted(sizes)
    assert len(chains) == len(L.kernel_basis(a))
    assert L.rank_frac([v for c in chains for v in c]) == len(a)


def test_prop4_needs_maximal_height():
    """Пропозиція 4 вимагає вектора максимальної висоти. N = J(0)₂ ⊕ J(0)₁ (Ne₂ = e₁, Ne₁ = Ne₃ = 0),
    e = e₁ — висота 1 < 2: циклічне ⟨e₁⟩ не має інваріантного доповнення. Будь-яка інваріантна
    площина з вектором, що має e₂-компоненту, містить N(·) = e₁; решта — це ⟨e₁, e₃⟩ ∋ e₁.
    Перевіряємо перебором площин ⟨u, v⟩ з малими цілими координатами."""
    n = L.jordan_matrix([(0, 2), (0, 1)])

    def has_invariant_complement(e):
        rng = random.Random(0)
        for _ in range(4000):
            u = [Fraction(rng.randint(-2, 2)) for _ in range(3)]
            v = [Fraction(rng.randint(-2, 2)) for _ in range(3)]
            if L.rank_frac([u, v]) < 2:
                continue
            inv = all(L.rank_frac([u, v, L.apply(n, w)]) == 2 for w in (u, v))
            if inv and L.rank_frac([u, v, e]) == 3:
                return True
        return False

    assert L.root_height(n, 0, [1, 0, 0]) == 1
    assert not has_invariant_complement([Fraction(1), Fraction(0), Fraction(0)])
    # Для вектора максимальної висоти e₂ циклічне ⟨e₂, e₁⟩ має доповнення ⟨e₃⟩.
    assert L.root_height(n, 0, [0, 1, 0]) == 2
    u = L.cyclic_vectors(n, [0, 1, 0])
    assert L.rank_frac([*u, [0, 0, 1]]) == 3 and not any(L.apply(n, [0, 0, 1]))


# ── Теорема 3, наслідок, задачі 1–3 (с. 264–265) ───────────────────────────────────


@settings(max_examples=40, deadline=None)
@given(blocks_st, st.integers(0, 10**6))
def test_thm3_jordan_basis(blocks, seed):
    """Теорема 3: C⁻¹AC = J; структура J збігається з вихідною (єдиність з точністю до
    перестановки клітин)."""
    a, _ = _random_similar(blocks, seed)
    lams = sorted({lam for lam, _ in blocks})
    c, j = L.jordan_basis(a, lams)
    assert L.mul(L.mul(L.inverse(c), a), c) == j
    assert L.jordan_structure(a, lams) == _expected(blocks)


@settings(max_examples=30, deadline=None)
@given(blocks_st, st.integers(0, 10**6))
def test_block_counts(blocks, seed):
    """Сума порядків клітин з λ = dim V^λ = кратність; кількість клітин = dim V_λ."""
    a, _ = _random_similar(blocks, seed)
    struct = L.jordan_structure(a, sorted({lam for lam, _ in blocks}))
    for lam, sizes in struct.items():
        assert sum(sizes) == L.root_subspace_dim(a, lam)
        assert len(sizes) == L.eigenspace_dim(a, lam)


@settings(max_examples=30, deadline=None)
@given(blocks_st, st.integers(0, 10**6))
def test_problem1_problem2_heights(blocks, seed):
    """Задача 1: висота кореневого вектора ≤ dim V^λ. Задача 2: найбільша клітина з λ = висота
    N = (𝒜 − λℰ)|_{V^λ}."""
    a, _ = _random_similar(blocks, seed)
    for lam, sizes in _expected(blocks).items():
        dim = L.root_subspace_dim(a, lam)
        d = L.kernel_chain(a, lam)
        height = next(k for k in range(len(d)) if d[k] == dim)
        assert height == max(sizes) <= dim
        for v in L.kernel_basis(L.mat_pow(L.sub_scalar(a, lam), len(a))):
            assert L.root_height(a, lam, v) <= dim


@settings(max_examples=25, deadline=None)
@given(blocks_st, st.integers(0, 10**6))
def test_problem3_similar_to_transpose(blocks, seed):
    """Задача 3: A подібна Aᵀ; S = CPCᵀ."""
    a, _ = _random_similar(blocks, seed)
    s = L.transpose_similarity(a, sorted({lam for lam, _ in blocks}))
    at = [list(r) for r in zip(*a, strict=True)]
    assert L.mul(L.mul(L.inverse(s), a), s) == at


def test_same_char_poly_not_similar():
    """Характеристичний многочлен не визначає форму: J(0)₂ і 0₂ мають f = t², але не подібні
    (ранги 1 і 0); так само J(0)₂ ⊕ J(0)₂ і J(0)₃ ⊕ J(0)₁ — однакові f і dim Ker (= 2), різні
    висоти."""
    a, b = L.jordan_matrix([(0, 2)]), [[0, 0], [0, 0]]
    assert L.char_poly(a) == L.char_poly(b)
    assert L.rank_frac(a) != L.rank_frac(b)
    c, d = L.jordan_matrix([(0, 2), (0, 2)]), L.jordan_matrix([(0, 3), (0, 1)])
    assert L.char_poly(c) == L.char_poly(d)
    assert L.kernel_chain(c, 0)[1] == L.kernel_chain(d, 0)[1] == 2
    assert L.nilpotent_height(c) == 2 != L.nilpotent_height(d)


@pytest.mark.parametrize(("n", "eps"), [(4, 1e-8), (8, 1e-8), (10, 1e-10), (16, 1e-16)])
def test_jordan_form_unstable(n, eps):
    """Збурення ε в куті J_n(0) розсуває n-кратне 0 на коло радіуса ε^{1/n}: при n = 16 і
    ε = 10⁻¹⁶ (машинна точність) — радіус 0,1."""
    eigs = L.perturbed_block_eigs(n, eps)
    assert np.allclose(np.abs(eigs), eps ** (1 / n), rtol=1e-3)


# ── Задачі ───────────────────────────────────────────────────────────────────────


@pytest.mark.parametrize(("lam", "m", "t"), [(-1.0, 2, 1.5), (0.5, 3, 2.0), (2.0, 4, -0.7)])
def test_task_exp_jordan(lam, m, t):
    """Задача 4: exp(tJ(λ)) = e^{λt}Σ tᵏNᵏ/k!."""
    from scipy.linalg import expm

    j = np.array(L.jordan_block(lam, m), dtype=float)
    assert np.allclose(L.exp_jordan_block(lam, m, t), expm(t * j))


def test_task_critical_damping():
    """Задача 5: при ζ = 1 матриця [[0, 1], [−1, −2]] має f = (t + 1)², dim Ker = 1 — подібна
    J(−1), і x(t) = (1 + t)e^{−t} для x(0) = 1, x′(0) = 0."""
    a = [[0, 1], [-1, -2]]
    assert L.jordan_structure(a, [-1]) == {-1: [2]}
    t = np.linspace(0, 6, 25)
    assert np.allclose(L.damped_solution(1.0, t), (1 + t) * np.exp(-t))


@pytest.mark.parametrize("r", [2.0, -0.5, 1.0])
def test_task_recurrence_double_root(r):
    """Задача 6: aₖ = 2r·aₖ₋₁ − r²·aₖ₋₂ ⇒ aₖ = (a₀ + (a₁/r − a₀)k)rᵏ."""
    a0, a1 = 3.0, -1.0
    seq = L.recurrence_double_root(r, a0, a1, 15)
    closed = [(a0 + (a1 / r - a0) * k) * r**k for k in range(15)]
    assert np.allclose(seq, closed)
    comp = [[0, 1], [-r * r, 2 * r]]
    assert L.jordan_structure([[Fraction(x) for x in row] for row in comp], [Fraction(r)]) == {
        Fraction(r): [2]
    }


def test_task_nilpotent_3x3_classes():
    """Задача 7: нільпотентні 3×3 з точністю до подібності — рівно три класи (розбиття 3, 2+1,
    1+1+1), їх розрізняє ланцюжок (dim Ker N, dim Ker N²)."""
    samples = [
        [[0, 1, 2], [0, 0, 3], [0, 0, 0]],
        [[0, 0, 1], [0, 0, 0], [0, 0, 0]],
        [[0] * 3] * 3,
        [[1, 1, 0], [-1, -1, 0], [0, 0, 0]],
        [[2, -4, 0], [1, -2, 0], [3, -6, 0]],
    ]
    seen = {}
    for s in samples:
        assert L.nilpotent_height(s) is not None
        key = tuple(L.kernel_chain(s, 0)[1:3])
        seen.setdefault(key, []).append(tuple(L.jordan_structure(s, [0])[0]))
    assert set(seen) <= {(1, 2), (2, 3), (3, 3)}
    for structs in seen.values():
        assert len(set(structs)) == 1
    assert {s[0] for s in seen.values()} == {(3,), (2, 1), (1, 1, 1)}
