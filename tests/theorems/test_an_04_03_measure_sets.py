"""an.04.03 (частина 1): зовнішня й внутрішня міри, псевдовимірність, теорема 19, σ-алгебри.

Шварц I, с. 489–506. Висновки — на мірах p dx + Σ cᵥδ на ℝ; контрприклади — на кожну умову.
"""

import itertools
import math

import numpy as np
import pytest
from hypothesis import given, settings
from hypothesis import strategies as st

from mathkit.core import measure_sets as M
from mathkit.core import radon as R

DX = R.lebesgue()
P = R.lebesgue(lambda x: 1 + x * x)  # p(x) = 1 + x², ∫_a^b p = b − a + (b³ − a³)/3


def _int_p(a, b):
    return b - a + (b**3 - a**3) / 3


# ── означення: μ*(O) і μ_*(K) як sup / inf ───────────────────────────────────


def test_outer_open_is_sup_of_plateaus_iv_3_5():
    deltas = [0.2, 0.1, 0.05, 0.01, 0.001]
    vals = M.outer_open_approx(P, -1.0, 2.0, deltas)
    assert all(x <= y + 1e-12 for x, y in itertools.pairwise(vals))  # зростають
    assert vals[-1] <= M.outer_open(P, [(-1.0, 2.0)]) + 1e-9  # ≤ sup
    assert M.outer_open(P, [(-1.0, 2.0)]) == pytest.approx(_int_p(-1, 2))
    assert vals[-1] == pytest.approx(_int_p(-1, 2), abs=0.03)


def test_inner_compact_is_inf_of_plateaus_iv_3_54():
    deltas = [0.2, 0.1, 0.05, 0.01, 0.001]
    vals = M.inner_compact_approx(P, -1.0, 2.0, deltas)
    assert all(x >= y - 1e-12 for x, y in itertools.pairwise(vals))  # спадають
    assert vals[-1] >= M.inner_compact(P, [(-1.0, 2.0)]) - 1e-9
    assert vals[-1] == pytest.approx(_int_p(-1, 2), abs=0.03)


def test_atom_on_boundary_open_vs_compact_iv_3_4_and_52():
    mu = R.dirac(0.0) + R.dirac(1.0, 2.0) + R.dirac(0.5, 3.0)
    assert M.outer_open(mu, [(0.0, 1.0)]) == 3.0  # ]0, 1[ бачить лише атом 0.5
    assert M.inner_compact(mu, [(0.0, 1.0)]) == 6.0  # [0, 1] — усі три
    # sup з середини не «дотягується» до кінців: φ(0) = φ(1) = 0 для φ з носієм у ]0, 1[
    assert max(M.outer_open_approx(mu, 0.0, 1.0, [0.1, 0.01])) == pytest.approx(3.0)
    # inf ззовні «чіпляє» кінці: φ = 1 в околі [0, 1]
    assert min(M.inner_compact_approx(mu, 0.0, 1.0, [0.1, 0.01])) == pytest.approx(6.0)


def test_inner_compact_le_outer_open_when_contained():
    mu = R.dirac(0.3, 2.0) + P
    k, o = [(0.0, 1.0)], [(-0.1, 1.2)]
    assert M.inner_compact(mu, k) <= M.outer_open(mu, o)


# ── 1°, 2° (с. 491): неперервність знизу й зліченна підадитивність відкритих ──


def test_increasing_open_union_iv_3_1():
    seq = [M.outer_open(P, [(-1 + 1 / n, 2 - 1 / n)]) for n in (2, 4, 16, 256, 10**5)]
    assert all(x <= y for x, y in itertools.pairwise(seq))
    assert seq[-1] == pytest.approx(M.outer_open(P, [(-1, 2)]), abs=1e-3)


@given(
    st.lists(
        st.tuples(st.floats(-3, 3), st.floats(0.01, 2)).map(lambda t: (t[0], t[0] + t[1])),
        min_size=1,
        max_size=6,
    )
)
@settings(max_examples=60, deadline=None)
def test_countable_subadditivity_open_iv_3_2(ivs):
    mu = P + R.dirac(0.0, 1.5) + R.dirac(1.0, 0.5)
    lhs = M.outer_open(mu, ivs)
    rhs = sum(M.outer_open(mu, [iv]) for iv in ivs)
    assert lhs <= rhs + 1e-9


def test_open_union_drops_common_endpoint():
    mu = R.dirac(1.0)
    assert M.outer_open(mu, [(0, 1), (1, 2)]) == 0.0  # точка 1 не в ]0,1[ ∪ ]1,2[
    assert M.outer_open(mu, [(0, 1.5), (1, 2)]) == 1.0


def test_partition_of_unity_split_reconstructs_phi_iv_3_3():
    xs = np.linspace(-1, 2, 3001)
    phi = R.plateau(0.0, 1.0, 0.2)
    cover = [(-0.1, 0.45), (0.3, 0.8), (0.65, 1.1)]
    parts = M.subadditivity_split(phi, cover, xs)
    assert np.allclose(np.sum(parts, axis=0), phi(xs), atol=1e-12)
    for (a, b), part in zip(cover, parts, strict=True):
        assert np.all(part[(xs <= a) | (xs >= b)] == 0)  # носій αᵢφ у ]aᵢ, bᵢ[
        assert np.all(part >= 0) and np.all(part <= phi(xs) + 1e-12)


# ── (IV, 3; 6), (IV, 3; 7₂), псевдовимірність 3°–6° ───────────────────────────


@given(st.lists(st.floats(0, 1), min_size=1, max_size=40), st.floats(1e-4, 1))
@settings(max_examples=60, deadline=None)
def test_countable_set_has_outer_measure_below_eps(points, eps):
    cover = M.countable_cover(points, eps)
    assert M.union_length(cover) < eps  # μ*(зліченна) ≤ Σ ε/2ⁿ⁺¹ < ε


def test_rationals_lebesgue_zero_but_jordan_one():
    qs = M.rationals(400)
    assert len(set(qs)) == 400 and all(0 <= q <= 1 for q in qs)
    assert M.union_length(M.countable_cover(qs, 1e-3)) < 1e-3
    # жорданова «зовнішня міра» на сітці з 50 клітинок — уже 1: кожна клітинка має раціональне
    assert M.jordan_outer(qs, 50) == pytest.approx(1.0)


def test_disjoint_union_additive_for_intervals_iv_3_73():
    mu = P + R.dirac(0.25, 2.0)
    pieces = [(0.0, 0.5), (0.5, 1.0)]  # [0, ½[ і [½, 1] — проміжки міри p dx: кінці міри 0
    total = M.inner_compact(mu, [(0.0, 1.0)])
    assert total == pytest.approx(sum(M.inner_compact(mu, [p]) for p in pieces))


def test_difference_formula_needs_finite_measure():
    # 2°: μ(A − B) = μ(A) − μ(B) — лише коли не обидві нескінченні: inf − inf не визначено
    assert math.isnan(math.inf - math.inf)
    a, b = M.outer_open(DX, [(0, 3)]), M.inner_compact(DX, [(1, 2)])
    assert M.outer_open(DX, [(0, 1), (2, 3)]) == pytest.approx(a - b)


# ── теорема 19, 4°–5° і контрприклад ───────────────────────────────────────────


def test_continuity_from_below_and_above_finite():
    up = [M.inner_compact(P, [(-1 + 1 / n, 1 - 1 / n)]) for n in (2, 10, 100, 10**4)]
    assert up[-1] == pytest.approx(M.outer_open(P, [(-1, 1)]), abs=1e-3)
    down = [M.outer_open(P, [(-1 / n, 1 / n)]) for n in (1, 10, 100, 10**4)]
    assert all(x >= y for x, y in itertools.pairwise(down))
    assert down[-1] == pytest.approx(0.0, abs=1e-3)  # ∩ ]−1/n, 1/n[ = {0}, μ{0} = 0


def test_continuity_from_above_fails_infinite_measure():
    # Bₙ = {|x| ≥ n}: μ(Bₙ) ≥ μ([n, n + L]) = L для будь-якого L — нескінченна; ∩ Bₙ = ∅
    for n in (1, 10, 100):
        assert all(M.inner_compact(DX, [(n, n + big)]) == pytest.approx(big) for big in (10, 1e3))


def test_cdf_jumps_are_atoms_and_right_continuity():
    mu = R.lebesgue(lambda x: 0.5 if 0 <= x <= 1 else 0.0, kinks=(0, 1)) + R.dirac(0.5, 0.5)
    assert M.cdf_from_measure(mu, 1.0, 0.0) == pytest.approx(1.0)
    jump = M.cdf_from_measure(mu, 0.5, 0.0) - M.cdf_left(mu, 0.5, 0.0)
    assert jump == pytest.approx(0.5)
    right = [M.cdf_from_measure(mu, 0.5 + 1 / n, 0.0) for n in (10, 100, 10**4)]
    assert right[-1] == pytest.approx(M.cdf_from_measure(mu, 0.5, 0.0), abs=1e-3)


# ── Віталі (с. 503–505) ───────────────────────────────────────────────────────


def test_irrational_rotation_orbit_is_dense_rational_is_not():
    alpha = math.sqrt(2)
    gaps = [M.min_gap(M.rotation_orbit(0.0, alpha, n)) for n in (10, 100, 1000)]
    assert gaps[0] > gaps[1] > gaps[2] and gaps[2] < 0.01  # найбільша дірка → 0
    per = M.rotation_orbit(0.0, 2 * np.pi / 6, 100)  # α сумірне з π: орбіта скінченна
    assert len(np.unique(np.round(per, 9) % round(2 * np.pi, 9))) == 6


# ── σ-алгебри (с. 505–506) ────────────────────────────────────────────────────


def test_generated_sigma_algebra_has_2_to_atoms_sets():
    x = range(6)
    s = M.sigma_algebra(x, [{0, 1}, {1, 2, 3}])
    at = M.atoms(s)
    assert {frozenset(a) for a in at} == {
        frozenset({0}),
        frozenset({1}),
        frozenset({2, 3}),
        frozenset({4, 5}),
    }
    assert len(s) == 2 ** len(at) == 16
    assert M.is_sigma_algebra(x, s)


def test_intersection_of_sigma_algebras_is_sigma_algebra():
    x = range(5)
    s1 = M.sigma_algebra(x, [{0, 1}])
    s2 = M.sigma_algebra(x, [{0, 1, 2}])
    both = s1 & s2
    assert M.is_sigma_algebra(x, both) and both == {frozenset(), frozenset(x)}
    union = s1 | s2
    assert not M.is_sigma_algebra(x, union)  # об'єднання σ-алгебр — загалом ні


def test_borel_of_finite_topology_and_atomic_measure_iv_3_10():
    pts = "abcd"
    opens = [set(), {"a"}, {"a", "b"}, {"c"}, {"a", "c"}, {"a", "b", "c"}, set(pts)]
    b = M.borel_finite(pts, opens)
    assert {frozenset(a) for a in M.atoms(b)} == {frozenset(c) for c in ("a", "b", "c", "d")}
    w = {"a": 1.0, "b": 0.5, "c": 2.0}
    for s in b:  # для атомарної міри всі множини вимірні, міра адитивна
        assert M.finite_measure_of(w, s) + M.finite_measure_of(w, set(pts) - s) == 3.5


def test_empty_family_vacuous_sigma_algebra_gap():
    # Шварц: «порожня σ-алгебра» задовольняє a), b) формально; сучасне означення вимагає X ∈ 𝒯
    assert M.is_sigma_algebra(range(3), [])
    assert M.sigma_algebra(range(3), []) == {frozenset(), frozenset(range(3))}
