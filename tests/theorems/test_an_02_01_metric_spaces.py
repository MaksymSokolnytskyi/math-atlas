"""Шварц, гл. II §1 — метричні простори: аксіоми, приклади 1°–4°, норми, КБШ, задачі параграфа."""

from __future__ import annotations

import itertools
import math

import numpy as np
import pytest
from hypothesis import given
from hypothesis import strategies as st

from mathkit.core import metrics as m

reals = st.floats(-1e3, 1e3, allow_nan=False)
vec = st.lists(st.floats(-100, 100, allow_nan=False), min_size=1, max_size=6)

# ── (II, 1; 1)–(II, 1; 3) ──────────────────────────────────────────────────────


@given(reals, reals, reals)
def test_reverse_triangle(x, y, z):
    """(II, 1; 2): d(x, z) ≥ |d(x, y) − d(y, z)| для d = |·|."""
    assert abs(x - z) >= abs(abs(x - y) - abs(y - z)) - 1e-9


@given(st.lists(reals, min_size=2, max_size=8))
def test_polygon_inequality(xs):
    """(II, 1; 3): d(x₁, xₙ) ≤ Σ d(xᵢ, xᵢ₊₁)."""
    assert abs(xs[0] - xs[-1]) <= sum(abs(a - b) for a, b in itertools.pairwise(xs)) + 1e-9


# ── приклади 1°–4° ─────────────────────────────────────────────────────────────

PTS = [-3.0, -1.0, -0.5, 0.0, 0.2, 1.0, 2.5, 7.0]


def test_examples_are_metrics():
    assert m.metric_violation(PTS, lambda x, y: abs(x - y)) is None
    assert m.metric_violation(PTS, m.transport_metric(math.atan)) is None
    assert m.metric_violation(PTS, m.transport_metric(lambda t: t**3)) is None
    assert m.metric_violation(PTS, m.discrete) is None


def test_transport_metric_needs_injectivity():
    """Без строгої монотонності: F = x² склеює ±1 — порушена додатність."""
    kind, _ = m.metric_violation(PTS, m.transport_metric(lambda t: t * t))
    assert kind == "positivity"


def test_arctan_metric_makes_r_bounded():
    """У метриці |arctan x − arctan y| уся ℝ лежить у кулі B(0, π/2)."""
    d = m.transport_metric(math.atan)
    assert all(d(0.0, x) < math.pi / 2 for x in (-1e9, -5.0, 3.0, 1e12))


def test_discrete_spheres_and_balls():
    """Сфера радіуса 2 порожня (і однакова для всіх центрів); куля < 1 — центр; ≥ 1 — усе."""
    pts = list("abcde")
    assert all(m.sphere(pts, m.discrete, a, 2) == [] for a in pts)
    assert m.open_ball(pts, m.discrete, "a", 0.5) == ["a"]
    assert m.closed_ball(pts, m.discrete, "c", 1) == pts
    assert m.open_ball(pts, m.discrete, "c", 1) == ["c"]  # B₀(c, 1) ≠ B(c, 1)


# ── норми (II, 1; 4)–(II, 1; 7) ─────────────────────────────────────────────────


@given(vec, st.data())
def test_norm_axioms(x, data):
    y = data.draw(st.lists(st.floats(-100, 100, allow_nan=False), min_size=len(x), max_size=len(x)))
    lam = data.draw(st.floats(-10, 10, allow_nan=False))
    for p in (1, 2, 3, math.inf):
        nx, ny = m.lp_norm(x, p), m.lp_norm(y, p)
        assert m.lp_norm(np.add(x, y), p) <= nx + ny + 1e-7
        assert math.isclose(
            m.lp_norm(np.multiply(lam, x), p), abs(lam) * nx, rel_tol=1e-9, abs_tol=1e-9
        )
        assert abs(nx - ny) <= m.lp_norm(np.subtract(x, y), p) + 1e-7  # (II, 1; 6)


@given(
    st.lists(st.tuples(st.floats(-5, 5), st.floats(-5, 5)), min_size=2, max_size=2), st.floats(0, 1)
)
def test_balls_are_convex(pair, t):
    """(II, 1; 7): ‖x‖, ‖y‖ ≤ R ⇒ ‖tx + (1 − t)y‖ ≤ R."""
    x, y = map(np.array, pair)
    for p in (1, 2, math.inf):
        r = max(m.lp_norm(x, p), m.lp_norm(y, p))
        assert m.lp_norm(t * x + (1 - t) * y, p) <= r + 1e-9


def test_p_below_one_is_not_a_norm():
    assert m.lp_triangle_defect(0.5) == 2.0
    assert m.lp_triangle_defect(1) == 0 and m.lp_triangle_defect(2) < 0


# ── Коші — Буняковський — Шварц (II, 1; 10) ───────────────────────────────────


@given(vec, st.data())
def test_cauchy_schwarz_via_lagrange(a, data):
    b = data.draw(st.lists(st.floats(-100, 100, allow_nan=False), min_size=len(a), max_size=len(a)))
    lhs = (
        sum(x * x for x in a) * sum(y * y for y in b)
        - sum(x * y for x, y in zip(a, b, strict=True)) ** 2
    )
    gap = m.lagrange_gap(a, b)
    assert gap >= 0
    assert math.isclose(lhs, gap, rel_tol=1e-6, abs_tol=1e-3)


def test_cauchy_schwarz_equality_iff_proportional():
    assert m.lagrange_gap([1, 2, 3], [2, 4, 6]) == 0
    assert m.lagrange_gap([1, 2, 3], [2, 4, 7]) > 0


# ── задача 1: які φ(|x − y|) — метрики ───────────────────────────────────────

GRID = [k / 4 for k in range(-12, 13)]


@pytest.mark.parametrize(
    ("phi", "ok"),
    [
        (lambda t: t / (1 + t), True),
        (math.sqrt, True),
        (lambda t: min(t, 1.0), True),
        (lambda t: math.log1p(t), True),
        (lambda t: t * t, False),
        (lambda t: math.sin(t), False),
    ],
)
def test_problem_phi_metrics(phi, ok):
    assert (m.metric_violation(GRID, m.phi_metric(phi), tol=1e-12) is None) == ok


def test_problem_square_counterexample():
    d = m.phi_metric(lambda t: t * t)
    assert d(0, 2) == 4 > d(0, 1) + d(1, 2) == 2


def test_problem_x_squared_transport_fails():
    d = m.transport_metric(lambda t: t * t)
    assert d(-1, 1) == 0


# ── задача 2: кулі ℓᵖ ─────────────────────────────────────────────────────────


@pytest.mark.parametrize("p", [0.5, 1, 1.5, 2, 3, 8])
def test_problem_lp_area(p):
    assert math.isclose(m.lp_ball_area(p), m.lp_ball_area_quad(p), rel_tol=1e-4)


def test_problem_lp_area_values():
    assert math.isclose(m.lp_ball_area(1), 2)
    assert math.isclose(m.lp_ball_area(2), math.pi)
    assert math.isclose(m.lp_ball_area(0.5), 2 / 3)
    assert m.lp_ball_area(64) < 4 and m.lp_ball_area(math.inf) == 4


# ── задача 3: сталі еквівалентності ────────────────────────────────────────────


@pytest.mark.parametrize(
    ("p", "q"), [(1, 2), (2, math.inf), (1, math.inf), (2, 1), (math.inf, 1), (1.5, 4)]
)
@pytest.mark.parametrize("n", [1, 3, 10])
def test_problem_equivalence_constants(p, q, n):
    c, cc = m.equivalence_constants(p, q, n)
    rng = np.random.default_rng(0)
    for x in rng.normal(size=(200, n)):
        r = m.lp_norm(x, p) / m.lp_norm(x, q)
        assert c - 1e-9 <= r <= cc + 1e-9
    e1, ones = np.eye(n)[0], np.ones(n)
    ratios = {m.lp_norm(e1, p) / m.lp_norm(e1, q), m.lp_norm(ones, p) / m.lp_norm(ones, q)}
    assert any(math.isclose(r, c) for r in ratios) and any(math.isclose(r, cc) for r in ratios)


# ── задача 4: мінімум квадратичної форми на площині ───────────────────────────


def test_problem_weighted_min():
    val, x = m.weighted_min_on_hyperplane([1, 2, 3])
    assert math.isclose(val, 6 / 11)
    assert np.allclose(x, [6 / 11, 3 / 11, 2 / 11])


@given(st.floats(-3, 3), st.floats(-3, 3))
def test_problem_weighted_min_is_minimum(y, z):
    x = 1 - y - z
    assert x * x + 2 * y * y + 3 * z * z >= 6 / 11 - 1e-12


# ── задача 5: код Геммінга ─────────────────────────────────────────────────────


def test_problem_hamming_code():
    code = m.hamming_74()
    assert len(code) == 16
    assert m.min_distance(code) == 3
    assert len(code) * m.hamming_ball_volume(7, 1) == 2**7  # досконалий код
    cube = list(itertools.product((0, 1), repeat=7))
    balls = [sum(m.hamming(c, w) <= 1 for c in code) for w in cube]
    assert set(balls) == {1}  # кулі радіуса 1 — розбиття куба


@given(st.integers(0, 15), st.integers(0, 6))
def test_problem_hamming_corrects_one_error(k, pos):
    code = m.hamming_74()
    c = list(code[k])
    c[pos] ^= 1
    assert m.decode_nearest(code, c) == code[k]


@given(st.lists(st.integers(0, 1), min_size=5, max_size=5), st.data())
def test_hamming_is_metric(u, data):
    v = data.draw(st.lists(st.integers(0, 1), min_size=5, max_size=5))
    w = data.draw(st.lists(st.integers(0, 1), min_size=5, max_size=5))
    assert m.hamming(u, w) <= m.hamming(u, v) + m.hamming(v, w)


# ── застосування: pivot pruning ніколи не губить відповідь ───────────────────────


def test_pivot_pruning_is_exact():
    rng = np.random.default_rng(1)
    objs = rng.random((500, 2))
    cand, hits = m.pivot_survivors(np.array([0.4, 0.6]), 0.1, np.array([0.0, 0.0]), objs)
    assert not np.any(hits & ~cand)
    assert cand.sum() < 500


def test_distance_contrast_shrinks():
    rng = np.random.default_rng(2)
    assert m.distance_contrast(1000, 200, rng) < m.distance_contrast(2, 200, rng)
