"""Шварц, гл. II §2 — відкриті й замкнені множини, внутрішність, замикання, межа, підпростори."""

from __future__ import annotations

import math

import numpy as np
import pytest
from hypothesis import given
from hypothesis import strategies as st

from mathkit.core import point_sets as ps
from mathkit.core.point_sets import EMPTY, FULL, IRR, RAT, LineSet

BREAKS = (0.0, 1.0, 2.0)
states = st.sampled_from((EMPTY, FULL, RAT, IRR))
line_sets = st.builds(
    LineSet,
    st.just(BREAKS),
    st.tuples(st.booleans(), st.booleans(), st.booleans()),
    st.tuples(states, states, states, states),
)


def _iv(lo_closed: bool, hi_closed: bool) -> LineSet:
    """Проміжок з кінцями 0 і 1 на розбитті BREAKS."""
    return LineSet(BREAKS, (lo_closed, hi_closed, False), (EMPTY, FULL, EMPTY, EMPTY))


# ── відкриті й замкнені (II, 2; 1), (II, 2; 2) ──────────────────────────────────


def test_intervals():
    assert _iv(False, False).is_open() and not _iv(False, False).is_closed()
    assert _iv(True, True).is_closed() and not _iv(True, True).is_open()
    half = _iv(True, False)
    assert not half.is_open() and not half.is_closed()  # зауваження 2°


@given(line_sets, line_sets)
def test_open_sets_closed_under_finite_ops(a, b):
    """(II, 2; 1) b), c) і (II, 2; 2) b'), c') на моделі."""
    oa, ob = a.interior(), b.interior()
    assert (oa & ob).is_open() and (oa | ob).is_open()
    ca, cb = a.closure(), b.closure()
    assert (ca | cb).is_closed() and (ca & cb).is_closed()


@given(line_sets)
def test_complement_duality(a):
    """A відкрита ⇔ ∁A замкнена; зовнішність = ∁Ā (теорема 4)."""
    assert a.interior().complement() == a.complement().closure()
    assert a.interior().is_open() and a.closure().is_closed()


@given(line_sets)
def test_interior_boundary_exterior_partition(a):
    """Теорема 3: Å, межа, зовнішність попарно не перетинаються й дають ℝ."""
    i, b, e = a.interior(), a.boundary(), a.complement().interior()
    assert (i & b).is_empty() and (i & e).is_empty() and (b & e).is_empty()
    assert (i | b | e).complement().is_empty()
    assert a.closure() == i | b  # теорема 4
    assert b.is_closed()


@given(line_sets)
def test_closure_and_interior_are_idempotent_and_monotone(a):
    assert a.closure().closure() == a.closure()
    assert a.interior().interior() == a.interior()
    assert (a.interior() & a) == a.interior()
    assert (a.closure() & a) == a


# ── ℚ: Å = ∅, Ā = межа = ℝ (с. 50) ──────────────────────────────────────────────


def test_rationals():
    q = LineSet(BREAKS, (True, True, True), (RAT, RAT, RAT, RAT))
    assert q.interior().is_empty()
    assert q.is_dense() and q.boundary() == q.closure()
    assert q.complement().is_dense()  # ірраціональні теж щільні


# ── задача 1: Куратовський ────────────────────────────────────────────────────


def test_problem_kuratowski_14():
    orbit = ps.kuratowski_orbit(ps.kuratowski_example())
    assert len(orbit) == 14


@given(line_sets)
def test_kuratowski_at_most_14(a):
    assert len(ps.kuratowski_orbit(a)) <= 14


@given(line_sets)
def test_kuratowski_kckckck_identity(a):
    """k c k c k c k = k c k (k — замикання, c — доповнення): звідси межа 14."""

    def k(s):
        return s.closure()

    def c(s):
        return s.complement()

    assert k(c(k(c(k(c(k(a))))))) == k(c(k(a)))


# ── задача 3: ε-околи канторової множини ────────────────────────────────────────


@pytest.mark.parametrize("k", range(0, 9))
def test_problem_cantor_eps(k):
    eps = 3.0**-k / 2
    assert math.isclose(ps.cantor_eps_measure(eps), ps.cantor_eps_formula(k), rel_tol=1e-9)


def test_problem_cantor_minkowski_dimension():
    """|C_ε| ≈ c ε^{1−d}, d = log 2/log 3: нахил у лог-шкалі → 1 − d."""
    e1, e2 = 3.0**-6 / 2, 3.0**-9 / 2
    slope = math.log(ps.cantor_eps_measure(e1) / ps.cantor_eps_measure(e2)) / math.log(e1 / e2)
    assert math.isclose(slope, 1 - math.log(2) / math.log(3), rel_tol=1e-9)


def test_union_length():
    assert ps.union_length([(0, 1), (0.5, 2), (3, 4)]) == 3


# ── задача 2: синусоїда тополога ───────────────────────────────────────────────


@pytest.mark.parametrize("y", [-1.0, -0.3, 0.0, 0.7, 1.0])
def test_problem_sine_curve_closure(y):
    """(0, y) з y ∈ [−1, 1] — точки дотику графіка sin(1/x): d((0, y), A) = 0."""
    assert ps.sine_curve_distance((0.0, y)) < 1e-4


def test_problem_sine_curve_not_closure_outside():
    assert ps.sine_curve_distance((0.0, 1.5)) > 0.49


# ── задача 4: підпростори ─────────────────────────────────────────────────────


def test_problem_subspace():
    """F = [0, 1[ ∪ {2} ∪ (ℚ ∩ ]3, 4[) з розбиттям 0, 1, 2, 3, 4, 1/2."""
    br = (0.0, 0.5, 1.0, 2.0, 3.0, 4.0)
    f = LineSet(
        br, (True, True, False, True, False, False), (EMPTY, FULL, FULL, EMPTY, EMPTY, RAT, EMPTY)
    )
    left_half = LineSet(
        br,
        (True, False, False, False, False, False),
        (EMPTY, FULL, EMPTY, EMPTY, EMPTY, EMPTY, EMPTY),
    )
    two = LineSet(br, (False, False, False, True, False, False), (EMPTY,) * 7)
    qpart = LineSet(br, (False,) * 6, (EMPTY, EMPTY, EMPTY, EMPTY, EMPTY, RAT, EMPTY))
    right = LineSet(
        br,
        (False, True, False, False, False, False),
        (EMPTY, EMPTY, FULL, EMPTY, EMPTY, EMPTY, EMPTY),
    )
    assert ps.open_in(left_half, f) and not left_half.is_open()  # [0, 1/2[ відкрита в F, але не в ℝ
    assert ps.open_in(two, f) and ps.closed_in(two, f)  # {2} — відкрито-замкнена в F
    assert ps.open_in(qpart, f) and ps.closed_in(qpart, f)
    assert ps.closed_in(right, f) and not right.is_closed()  # [1/2, 1[ замкнена в F, не в ℝ
    assert ps.open_in(f, f) and ps.closed_in(f, f)


# ── задача 5: ℓ^∞ не сепарабельний ────────────────────────────────────────────


@pytest.mark.parametrize("n", [1, 3, 6])
def test_problem_linf_zero_one(n):
    assert ps.zero_one_sup_distances(n) == {1}


# ── застосування: морфологія, об'єднання куль ────────────────────────────────────


def test_erosion_dilation_sandwich():
    yy, xx = np.mgrid[:60, :60]
    mask = (xx - 30) ** 2 + (yy - 30) ** 2 < 20**2
    assert np.all(ps.erode(mask, 3) <= mask) and np.all(mask <= ps.dilate(mask, 3))


def test_union_of_balls_components():
    pts = [(0, 0), (1, 0), (5, 0)]
    assert ps.components_of_balls(pts, 0.4) == 3
    assert ps.components_of_balls(pts, 0.5) == 2
    assert ps.components_of_balls(pts, 2.0) == 1
