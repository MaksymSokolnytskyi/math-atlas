"""al.05.01: підпростори — сума, перетин, узгоджений базис, пряма сума (Вінберг, гл. 5 §1)."""

import itertools
from fractions import Fraction

import numpy as np
import pytest
from hypothesis import given, settings
from hypothesis import strategies as st

from mathkit.core import bases as B
from mathkit.core import subspaces as S

vecs = st.lists(st.integers(-3, 3), min_size=4, max_size=4)
systems = st.lists(vecs, min_size=0, max_size=3)

# ── означення 2, наслідок теореми 1 ───────────────────────────────────────────


@settings(max_examples=120, deadline=None)
@given(systems, systems)
def test_grassmann_formula_rationals(u, w):
    a, b = S.grassmann(u, w)
    assert a == b


@settings(max_examples=80, deadline=None)
@given(systems, systems, st.sampled_from([2, 3, 5]))
def test_grassmann_formula_finite_fields(u, w, p):
    a, b = S.grassmann(u, w, p)
    assert a == b


@settings(max_examples=60, deadline=None)
@given(systems, systems)
def test_intersection_is_largest_common_sum_smallest_containing(u, w):
    cap, cup = S.intersection_basis(u, w), S.sum_basis(u, w)
    assert all(S.contains(u, x) and S.contains(w, x) for x in cap)
    assert all(S.contains(cup, x) for x in [*u, *w])
    assert len(cup) <= len(S.span_basis(u)) + len(S.span_basis(w))


# ── теорема 1 ────────────────────────────────────────────────────────────────


@settings(max_examples=100, deadline=None)
@given(systems, systems, st.sampled_from([None, 2, 3]))
def test_theorem1_compatible_basis(u, w, p):
    basis, marks = S.compatible_basis(u, w, 4, p)
    assert len(basis) == 4 and B.is_independent(basis, p)
    assert S.is_compatible(basis, u, p) and S.is_compatible(basis, w, p)
    # перші p векторів — базис U ∩ W, перші k+l−p — базис U + W
    assert marks["p"] == len(S.intersection_basis(u, w, p))
    assert marks["k+l-p"] == S.dim(S.sum_basis(u, w, p), p)


def test_theorem1_fails_for_three_subspaces_lines_in_plane():
    """Задача 1: три різні прямі в K² — жоден базис не узгоджений з усіма трьома."""
    lines = [[[1, 0]], [[0, 1]], [[1, 1]]]
    p = 2  # перебір усіх базисів 𝔽₂²
    vectors = [v for v in itertools.product(range(2), repeat=2) if any(v)]
    bases_ = [list(b) for b in itertools.permutations(vectors, 2) if B.is_independent(b, p)]
    assert bases_
    assert not any(all(S.is_compatible(b, ln, p) for ln in lines) for b in bases_)
    # але для кожної пари — є
    for a, c in itertools.combinations(lines, 2):
        basis, _ = S.compatible_basis(a, c, 2, p)
        assert S.is_compatible(basis, a, p) and S.is_compatible(basis, c, p)


def test_three_subspace_dimension_formula_fails():
    """Аналог «включень-виключень» для трьох підпросторів хибний: три прямі в площині."""
    lines = [[[1, 0]], [[0, 1]], [[1, 1]]]
    total = S.dim([v for ln in lines for v in ln])
    incl_excl = 3 - 0 - 0 - 0 + 0
    assert (total, incl_excl) == (2, 3)


def test_modular_not_distributive():
    """U ∩ (W₁ + W₂) ≠ U ∩ W₁ + U ∩ W₂ — ґратка підпросторів не дистрибутивна."""
    u, w1, w2 = [[1, 1]], [[1, 0]], [[0, 1]]
    left = S.intersection_basis(u, S.sum_basis(w1, w2))
    right = S.sum_basis(S.intersection_basis(u, w1), S.intersection_basis(u, w2))
    assert (len(left), len(right)) == (1, 0)


# ── означення 3–5, пропозиція 1 ──────────────────────────────────────────────


@settings(max_examples=80, deadline=None)
@given(st.lists(systems, min_size=1, max_size=4))
def test_proposition1_equivalences(spaces):
    union = [v for s in spaces for v in S.span_basis(s)]
    by_union = B.is_independent(union) if union else True
    by_dim = S.independent_subspaces(spaces)
    assert by_union == by_dim


def test_task2_pairwise_trivial_but_dependent():
    lines = [[[1, 0]], [[0, 1]], [[1, 1]]]
    assert S.pairwise_trivial(lines) and not S.independent_subspaces(lines)


def test_two_subspaces_independent_iff_trivial_intersection():
    for u, w in [([[1, 0, 0]], [[0, 1, 0], [0, 0, 1]]), ([[1, 1, 0]], [[1, 0, 0], [0, 1, 0]])]:
        assert S.independent_subspaces([u, w]) == (not S.intersection_basis(u, w))


def test_projection_depends_on_complement():
    """Проєкція на U залежить від другого доданка W: та сама U, різні W — різні проєкції."""
    u = [[1, 0]]
    v = [3, 2]
    p1 = S.decompose([u, [[0, 1]]], v)[0]
    p2 = S.decompose([u, [[1, 1]]], v)[0]
    assert p1 == [3, 0] and p2 == [1, 0]


@settings(max_examples=60, deadline=None)
@given(st.lists(st.integers(-5, 5), min_size=3, max_size=3))
def test_decomposition_unique_and_sums_back(v):
    spaces = [[[1, 1, 0]], [[0, 1, 1]], [[1, 0, 1]]]  # ℚ³ = ⊕ трьох прямих
    parts = S.decompose(spaces, v)
    assert [sum(c) for c in zip(*parts, strict=True)] == v
    for part, sp in zip(parts, spaces, strict=True):
        assert S.contains(sp, part)


def test_oblique_projection_idempotent():
    u = np.array([[1.0, 0, 0], [0, 1, 0]]).T
    w = np.array([[1.0, 2, 3]]).T
    P = S.projection_matrix(u, w)
    assert np.allclose(P @ P, P)
    assert np.allclose(P @ u, u) and np.allclose(P @ w, 0)
    assert not np.allclose(P, P.T)  # коса, не ортогональна


# ── приклади ─────────────────────────────────────────────────────────────────


@settings(max_examples=60, deadline=None)
@given(
    st.lists(st.lists(st.integers(-9, 9), min_size=3, max_size=3), min_size=3, max_size=3),
    st.sampled_from([None, 3, 5, 7]),
)
def test_example1_sym_plus_skew(a, p):
    s, k = S.sym_skew(a, p)
    n = 3
    norm = (lambda x: Fraction(x)) if p is None else (lambda x: x % p)
    assert all(norm(s[i][j] + k[i][j]) == norm(a[i][j]) for i in range(n) for j in range(n))
    assert all(s[i][j] == s[j][i] for i in range(n) for j in range(n))
    assert all(norm(k[i][j] + k[j][i]) == 0 for i in range(n) for j in range(n))


def test_example1_dimensions_and_char2():
    for n in (2, 3, 4):
        sym, skew = S.matrix_space_basis(n, "sym"), S.matrix_space_basis(n, "skew")
        assert len(sym) == n * (n + 1) // 2 and len(skew) == n * (n - 1) // 2
        assert S.independent_subspaces([sym, skew])  # над ℚ: Lₙ = Lₙ⁺ ⊕ Lₙ⁻
        # над 𝔽₂ кососиметричні (з нулями на діагоналі) ⊂ симетричних: суми немає
        assert not S.independent_subspaces([sym, skew], 2)
    with pytest.raises(ZeroDivisionError):
        S.sym_skew([[0, 1], [0, 0]], 2)


def test_example2_even_odd():
    x = np.linspace(-2, 2, 101)
    e, o = S.even_odd(np.exp, x)
    assert np.allclose(e, np.cosh(x)) and np.allclose(o, np.sinh(x))
    assert np.allclose(e, e[::-1]) and np.allclose(o, -o[::-1])


def test_example4_homogeneous_grading():
    f = {(2, 0): 3, (1, 1): -1, (1, 0): 5, (0, 0): 7, (0, 3): 2}
    parts = S.homogeneous_parts(f)
    assert sorted(parts) == [0, 1, 2, 3]
    assert parts[2] == {(2, 0): 3, (1, 1): -1}


def test_task3_matrix_grading():
    n = 4
    for i, j, k, m in itertools.product(range(n), repeat=4):
        prod = S.unit_product(i, j, k, m)
        if prod is not None:
            assert S.matrix_degree(*prod) == S.matrix_degree(i, j) + S.matrix_degree(k, m)
    sizes = {d: sum(1 for i in range(n) for j in range(n) if j - i == d) for d in range(-n, n + 1)}
    assert sizes[0] == n and sizes[n] == 0 and sizes[-n] == 0 and sum(sizes.values()) == n * n


# ── задачі ───────────────────────────────────────────────────────────────────


def test_task_pairs_of_planes_in_f2_4():
    prof = S.intersection_profile(4, 2, 2, 2)
    assert prof == {0: 560, 1: 630, 2: 35}
    for d, cnt in prof.items():
        assert S.pairs_with_intersection(4, 2, 2, d, 2) == cnt


@pytest.mark.parametrize("n,k,m,q", [(3, 1, 2, 2), (4, 1, 3, 2), (3, 2, 2, 3), (4, 2, 3, 2)])
def test_pairs_formula_matches_brute(n, k, m, q):
    prof = S.intersection_profile(n, k, m, q)
    for d in range(0, min(k, m) + 1):
        assert S.pairs_with_intersection(n, k, m, d, q) == prof.get(d, 0)


def test_task_concrete_sum_intersection():
    u = [[1, 0, 1, 0, 1], [0, 1, 1, 0, 0], [1, 1, 0, 1, 1]]
    w = [[1, 1, 1, 0, 1], [0, 0, 1, 1, 0], [2, 1, 3, 0, 2]]
    cap = S.intersection_basis(u, w)
    assert [[3 * x for x in v] for v in cap] == [[3, 0, 5, -1, 3], [0, 3, -1, 2, 0]]
    assert all(S.contains(u, x) and S.contains(w, x) for x in cap)
    assert S.dim(S.sum_basis(u, w)) == 4  # 3 + 3 − 2
    _basis, marks = S.compatible_basis(u, w, 5)
    assert marks == {"p": 2, "k": 3, "k+l-p": 4}


def test_task_velocity_gradient_strain_spin():
    """Фізика: градієнт швидкості L = D + W (швидкість деформації + обертання)."""
    gamma = 2.0
    L = [[0, gamma, 0], [0, 0, 0], [0, 0, 0]]  # простий зсув u = (γy, 0, 0)
    D, W = S.sym_skew(L)
    assert D[0][1] == D[1][0] == 1 and W[0][1] == 1 and W[1][0] == -1


def test_task2_oblique_projection_matrix():
    u = np.array([[1.0, 0, 0], [0, 1, 0]]).T
    w = np.array([[1.0, 2, 3]]).T
    P = S.projection_matrix(u, w)
    assert np.allclose(P, [[1, 0, -1 / 3], [0, 1, -2 / 3], [0, 0, 0]])


def test_task3_three_lines_direct_sum_q_not_f2():
    spaces = [[[1, 1, 0]], [[0, 1, 1]], [[1, 0, 1]]]
    a, b, c = 5, -1, 4
    parts = S.decompose(spaces, [a, b, c])
    al, be, ga = Fraction(a + b - c, 2), Fraction(b + c - a, 2), Fraction(a + c - b, 2)
    assert parts == [[al, al, 0], [0, be, be], [ga, 0, ga]]
    assert S.independent_subspaces(spaces) and not S.independent_subspaces(spaces, 2)
