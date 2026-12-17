"""al.05.04 (Вінберг, гл. 5 §4): білінійні й квадратичні функції — матриця і заміна базису, ядро,
поляризація, ортогональне доповнення (пропозиції 1–2), ортогональний базис (теорема 1), Грам — Шмідт
і Якобі (теореми 2, 4), закон інерції (теорема 3), Сильвестр, 𝔽ₚ (лема 1, теорема 5), симплектичний
базис (теорема 6); контрприклади до кожної умови."""

from fractions import Fraction

import numpy as np
import pytest
from hypothesis import given, settings
from hypothesis import strategies as st

from mathkit.core import bilinear as B
from mathkit.core import determinants as D
from mathkit.core import gauss as G

small = st.integers(-3, 3)


def square(n):
    return st.lists(st.lists(small, min_size=n, max_size=n), min_size=n, max_size=n)


@st.composite
def symmetric(draw, n=None):
    n = n or draw(st.integers(1, 4))
    a = draw(square(n))
    return [[a[min(i, j)][max(i, j)] for j in range(n)] for i in range(n)]


@st.composite
def skew(draw):
    n = draw(st.integers(1, 5))
    a = draw(square(n))
    return [[(a[i][j] if i < j else -a[j][i] if i > j else 0) for j in range(n)] for i in range(n)]


def vec(n):
    return st.lists(small, min_size=n, max_size=n)


# ── формули (8)–(11) ──────────────────────────────────────────────────────────


@given(square(3), vec(3), vec(3), vec(3), small)
def test_bilinearity(a, x, y, z, c):
    xz = [s + t for s, t in zip(x, z, strict=True)]
    assert B.value(a, xz, y) == B.value(a, x, y) + B.value(a, z, y)
    assert B.value(a, x, [c * t for t in y]) == c * B.value(a, x, y)


@given(square(3), square(3), vec(3), vec(3))
def test_change_of_basis_formula_10(a, c, x1, y1):
    """X = CX′ ⇒ α(x, y) = X′ᵀ(CᵀAC)Y′."""
    x = [sum(c[i][j] * x1[j] for j in range(3)) for i in range(3)]
    y = [sum(c[i][j] * y1[j] for j in range(3)) for i in range(3)]
    assert B.value(a, x, y) == B.value(B.change_basis(a, c), x1, y1)


@given(square(4))
def test_kernel_dimension_formula_11(a):
    assert len(B.kernel(a)) == 4 - B.rank(a)
    for y in B.kernel(a):
        assert all(B.value(a, e, y) == 0 for e in np.eye(4, dtype=int).tolist())


@given(square(3), square(3))
def test_rank_independent_of_basis(a, c):
    if D.det_gauss(c) != 0:
        assert B.rank(B.change_basis(a, c)) == B.rank(a)


def test_examples_3_4_nondegenerate():
    """Задача 1: tr XY на Lₙ і det на K² невироджені; tr XY симетрична, det — кососиметрична."""
    for n in (1, 2, 3):
        t = B.trace_form(n)
        assert B.rank(t) == n * n and B.is_symmetric(t)
    assert B.rank(B.DET2) == 2 and B.is_skew(B.DET2)


def test_trace_form_matches_definition():
    rng = np.random.default_rng(0)
    x, y = rng.integers(-3, 4, (2, 3, 3))
    assert B.value(B.trace_form(3), x.ravel().tolist(), y.ravel().tolist()) == np.trace(x @ y)


# ── поляризація (13) ──────────────────────────────────────────────────────────


@given(symmetric(3), vec(3), vec(3))
def test_polarization_13(a, x, y):
    assert B.polarize(lambda v: B.quadratic(a, v), x, y) == B.value(a, x, y)


def test_quadratic_matrix_from_polynomial():
    """q = x₁x₂ (приклад 5) — матриця ((0, ½), (½, 0))."""
    a = B.matrix_of_quadratic({(0, 1): 1}, 2)
    assert a == [[0, Fraction(1, 2)], [Fraction(1, 2), 0]]
    assert B.quadratic(a, [3, 5]) == 15


def test_char2_counterexample():
    """Без char K ≠ 2: над 𝔽₂ симетрична A = ((0,1),(1,0)) ≠ 0, але q(x) = 2x₁x₂ ≡ 0 —
    q не відновлює α, і ортогонального базису немає (теорема 1 хибна)."""
    a = [[0, 1], [1, 0]]
    assert all(B.quadratic(a, [x, y], 2) == 0 for x in range(2) for y in range(2))
    for basis in ([[1, 0], [0, 1]], [[1, 0], [1, 1]], [[0, 1], [1, 1]]):
        m = B.restrict(a, basis, 2)
        assert m[0][1] != 0  # жоден базис 𝔽₂² не ортогональний


# ── пропозиції 1–2 ────────────────────────────────────────────────────────────


@settings(max_examples=60)
@given(symmetric(4), st.lists(vec(4), min_size=1, max_size=3))
def test_prop1_dimension_and_double_complement(a, u):
    u = [v for v in u if any(v)]
    if D.det_gauss(a) == 0 or not u:
        return
    u = [u[i] for i in G.column_basis(B.columns(u))]
    w = B.orth_complement(a, u)
    assert len(w) == 4 - len(u)
    ww = B.orth_complement(a, w)
    assert G.rank(ww + [list(map(Fraction, v)) for v in u]) == len(u) == len(ww)


def test_prop1_needs_nondegenerate():
    """α = 0: U^⊥ = V для будь-якого U."""
    zero = [[0] * 3 for _ in range(3)]
    assert len(B.orth_complement(zero, [[1, 0, 0]])) == 3


@settings(max_examples=60)
@given(symmetric(3), vec(3))
def test_prop2_direct_sum_iff_nondegenerate(a, u):
    if not any(u):
        return
    assert B.spans_direct_sum(a, [u]) == B.is_nondegenerate_subspace(a, [u])


def test_prop2_isotropic_line():
    """Мінковський x₁² − x₂²: U = ⟨(1, 1)⟩ ізотропна, U^⊥ = U, V ≠ U ⊕ U^⊥."""
    m = [[1, 0], [0, -1]]
    w = B.orth_complement(m, [[1, 1]])
    assert len(w) == 1 and G.rank([[1, 1], w[0]]) == 1
    assert not B.spans_direct_sum(m, [[1, 1]])
    assert B.spans_direct_sum(m, [[2, 1]])


# ── теорема 1 ─────────────────────────────────────────────────────────────────


@settings(max_examples=80)
@given(symmetric())
def test_thm1_orthogonal_basis_rational(a):
    assert B.is_orthogonal_basis(a, B.orthogonal_basis(a))


@settings(max_examples=40)
@given(symmetric(3), st.sampled_from([3, 5, 7]))
def test_thm1_orthogonal_basis_mod_p(a, p):
    assert B.is_orthogonal_basis(a, B.orthogonal_basis(a, p), p)


def test_thm1_zero_diagonal_needs_sum():
    """q = x₁x₂: q(e₁) = q(e₂) = 0, але q(e₁ + e₂) ≠ 0 — саме цей випадок доведення."""
    a = B.matrix_of_quadratic({(0, 1): 1}, 2)
    b = B.orthogonal_basis(a)
    assert B.is_orthogonal_basis(a, b) and sorted(B.diagonal(a, b)) == [
        Fraction(-1, 4),
        Fraction(1),
    ]


def test_thm1_needs_symmetric():
    """Кососиметрична det ≠ 0: q ≡ 0, отже діагональна матриця була б нульовою — базису немає."""
    assert all(B.quadratic(B.DET2, v) == 0 for v in ([1, 0], [2, 3], [-1, 5]))


# ── теореми 2 і 4 ─────────────────────────────────────────────────────────────


@settings(max_examples=80)
@given(symmetric())
def test_thm2_jacobi_basis(a):
    d = B.corner_minors(a)
    if any(x == 0 for x in d):
        return
    f = B.jacobi_basis(a)
    assert B.is_orthogonal_basis(a, f)
    n = len(a)
    for k in range(n):  # fₖ ∈ eₖ + V_{k−1}: верхньотрикутна з одиницями
        assert f[k][k] == 1 and all(f[k][i] == 0 for i in range(k + 1, n))
        assert B.quadratic(a, f[k]) == d[k + 1] / d[k]  # (18)


def test_thm2_needs_nonzero_minors():
    """q = x₁x₂, δ₁ = 0: f₂ = e₂ + λe₁ завжди має α(f₂, e₁) = ½ ≠ 0."""
    a = B.matrix_of_quadratic({(0, 1): 1}, 2)
    assert B.corner_minors(a)[1] == 0
    with pytest.raises(ValueError):
        B.jacobi_basis(a)


@settings(max_examples=80)
@given(symmetric())
def test_thm4_jacobi_inertia(a):
    if any(x == 0 for x in B.corner_minors(a)):
        return
    assert B.jacobi_inertia(a) == B.inertia(a) == B.inertia_numeric(a)


def test_thm4_two_zero_minors_ambiguous():
    """Дві нульові поспіль: δ = (1, 0, 0) в обох матрицях, а сигнатури (1, 0) і (0, 1)."""
    a, b = [[0, 0], [0, 1]], [[0, 0], [0, -1]]
    assert B.corner_minors(a) == B.corner_minors(b)
    assert B.inertia(a) != B.inertia(b)


# ── теорема 3, закон інерції, Сильвестр ───────────────────────────────────────


@settings(max_examples=60)
@given(symmetric(), st.data())
def test_law_of_inertia(a, data):
    n = len(a)
    c = data.draw(square(n))
    if D.det_gauss(c) != 0:
        assert B.inertia(B.change_basis(a, c)) == B.inertia(a)


@settings(max_examples=60)
@given(symmetric(3))
def test_thm3_positive_subspace(a):
    u = B.positive_subspace(a)
    assert len(u) == B.inertia(a)[0]
    if u:  # q > 0 на U \ {0}: матриця обмеження додатно визначена
        assert B.is_positive_definite_sylvester(B.restrict(a, u))


@settings(max_examples=80)
@given(symmetric())
def test_sylvester_criterion(a):
    k, _ = B.inertia(a)
    assert B.is_positive_definite_sylvester(a) == (k == len(a))


def test_sylvester_nonnegative_minors_not_enough():
    """δₖ ≥ 0 не дає q ≥ 0: ((0,0),(0,−1)) має δ₁ = δ₂ = 0, але q(e₂) = −1."""
    a = [[0, 0], [0, -1]]
    assert all(x >= 0 for x in B.corner_minors(a)) and B.quadratic(a, [0, 1]) < 0


def test_example5_signature():
    """Приклад 5: q = x₁x₂ має сигнатуру (1, 1)."""
    assert B.inertia(B.matrix_of_quadratic({(0, 1): 1}, 2)) == (1, 1)


@settings(max_examples=40)
@given(symmetric())
def test_normal_form_real(a):
    c, m = B.normal_form_real(a)
    k, l_ = B.inertia(a)
    n = len(a)
    expected = np.diag([1.0] * k + [-1.0] * l_ + [0.0] * (n - k - l_))
    assert np.allclose(m, expected) and abs(np.linalg.det(c)) > 1e-9


def test_complex_has_no_inertia():
    """Над ℂ x² і −x² еквівалентні (x ↦ ix): закон інерції — суто дійсний."""
    assert (1j) ** 2 * (-1) == 1


# ── задача 2: tr XY ───────────────────────────────────────────────────────────


@pytest.mark.parametrize("n", [1, 2, 3])
def test_task2_trace_form_signature(n):
    assert B.inertia(B.trace_form(n)) == B.trace_form_signature(n)


# ── 𝔽ₚ: лема 1, теорема 5 ─────────────────────────────────────────────────────


@pytest.mark.parametrize("p", [3, 5, 7, 11, 13])
def test_lemma1_represents_one(p):
    for a1 in range(1, p):
        for a2 in range(1, p):
            x1, x2 = B.represent_one(a1, a2, p)
            assert (a1 * x1 * x1 + a2 * x2 * x2) % p == 1


@settings(max_examples=60)
@given(symmetric(3), st.sampled_from([3, 5, 7, 11]))
def test_thm5_normal_form_mod_p(a, p):
    vs, ds = B.normal_form_mod_p(a, p)
    m = B.restrict(a, vs, p)
    n = len(a)
    assert G.rank(B.columns(vs), p) == n
    assert m == [[ds[i] if i == j else 0 for j in range(n)] for i in range(n)]
    r = B.rank(a, p)
    assert ds[r:] == [0] * (n - r) and all(x == 1 for x in ds[: max(r - 1, 0)])
    if r:
        assert ds[r - 1] in (1, B.nonresidue(p))


@settings(max_examples=40)
@given(symmetric(3), square(3), st.sampled_from([5, 7]))
def test_thm5_class_is_invariant(a, c, p):
    if D.det_gauss(c, p) != 0 and B.rank(a, p):
        assert B.discriminant_class(B.change_basis(a, c, p), p) == B.discriminant_class(a, p)


@pytest.mark.parametrize("p", [5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47])
def test_task3_eisenstein_form(p):
    """x² + xy + y² ~ x² + y² над 𝔽ₚ ⇔ 3 — квадрат ⇔ p ≡ ±1 (mod 12); |{q = 1}| = p − (−3/p)."""
    a = B.matrix_of_quadratic({(0, 0): 1, (0, 1): 1, (1, 1): 1}, 2, p)
    assert (B.discriminant_class(a, p) == "square") == (p % 12 in (1, 11))
    legendre = 1 if p % 3 == 1 else -1
    assert B.count_values(a, 1, p) == p - legendre


# ── теорема 6 ─────────────────────────────────────────────────────────────────


@settings(max_examples=80)
@given(skew())
def test_thm6_symplectic_basis(a):
    b = B.symplectic_basis(a)
    n = len(a)
    assert G.rank(B.columns(b), None) == n
    r = B.rank(a)
    assert r % 2 == 0  # наслідок: ранг кососиметричної — парний
    assert B.restrict(a, b) == B.symplectic_canonical(n, r // 2)


@settings(max_examples=60)
@given(skew())
def test_pfaffian_squared_is_det(a):
    assert B.pfaffian(a) ** 2 == D.det_gauss(a)


def test_thm6_needs_skew():
    """Симетрична E: у симплектичному базисі α(e₁, e₁) = 0, а тут q > 0 — такого базису немає."""
    e = [[1, 0], [0, 1]]
    assert all(B.quadratic(e, v) > 0 for v in ([1, 0], [1, 1], [2, -3]))


# ── задача 1: Сильвестр з параметром ──────────────────────────────────────────


@pytest.mark.parametrize(
    ("lam", "expected"),
    [(3, (3, 0)), (Fraction(5, 2), (3, 0)), (2, (2, 0)), (1, (2, 1)), (-4, (2, 1))],
)
def test_task1_sylvester_parameter(lam, expected):
    a = [[5, 2, -1], [2, 1, -1], [-1, -1, lam]]
    assert B.corner_minors(a) == [1, 5, 1, lam - 2]
    assert B.is_positive_definite_sylvester(a) == (lam > 2)
    assert B.inertia(a) == B.inertia_numeric(a) == expected


def test_exercise3_cyclic_form():
    """q = x₁x₂ + x₂x₃ + x₃x₁: δ₁ = 0, сигнатура (1, 2); після заміни e₁ ± e₂ — Якобі."""
    a = B.matrix_of_quadratic({(0, 1): 1, (1, 2): 1, (0, 2): 1}, 3)
    assert B.corner_minors(a)[1] == 0 and B.inertia(a) == (1, 2)
    c = [[1, 1, 0], [1, -1, 0], [0, 0, 1]]
    a2 = B.change_basis(a, c)
    assert a2 == [[1, 0, 1], [0, -1, 0], [1, 0, 0]]
    assert B.jacobi_inertia(a2) == (1, 2)
