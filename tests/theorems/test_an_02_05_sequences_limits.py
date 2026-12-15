"""Шварц, гл. II §5 — послідовності, границі, збіжність: ε–n₀, подвійні границі, границя вздовж множини,
теореми 14–16 (єдиність, замикання й неперервність через послідовності)."""

from __future__ import annotations

import itertools
import math

import numpy as np
import pytest
from hypothesis import given, settings
from hypothesis import strategies as st

from mathkit.core import sequences as S

# ── 1°: ε–n₀ і незалежність від порядку ──────────────────────────────────────


def test_tail_index_definition():
    x = 1 + (-1.0) ** np.arange(1, 2001) / np.arange(1, 2001)
    n0 = S.tail_index(x, 1.0, 0.01)
    assert np.all(np.abs(x[n0:] - 1) <= 0.01) and abs(x[n0 - 1] - 1) > 0.01


@given(st.integers(0, 50))
@settings(max_examples=30)
def test_reorder_same_limit(seed):
    """Виноска 1: переставлена послідовність збігається до тієї самої границі."""
    rng = np.random.default_rng(seed)
    n = 3000
    x = 1 / np.arange(1, n + 1)
    perm = np.arange(n)
    blocks = perm.reshape(
        -1, 30
    )  # перестановка всередині блоків — бієкція ℕ, що «майже» зберігає порядок
    for b in blocks:
        rng.shuffle(b)
    y = S.reorder(list(x), list(blocks.ravel()))
    assert max(abs(v) for v in y[-30:]) < 2 / (n - 30)


def test_problem_e_index():
    n0 = S.e_index(1e-3)
    assert n0 == 1359
    assert math.e - S.compound(n0) <= 1e-3 < math.e - S.compound(n0 - 1)
    tail = S.compound(np.arange(n0, n0 + 10**5))
    assert np.all(math.e - tail <= 1e-3) and np.all(np.diff(tail) > 0)
    assert S.e_index(1e-4) == 13591  # ≈ e/(2ε): помилка e − x_n ~ e/(2n)


# ── 2°–3°: подвійні послідовності ─────────────────────────────────────────────


@pytest.mark.parametrize(
    "name,and_ok,or_ok",
    [
        ("1/(m+n)", True, True),
        ("1/m+1/n", True, False),
        ("(-1)^m/n", True, False),
        ("m/(m+n)", False, False),
    ],
)
def test_problem_double_sequences(name, and_ok, or_ok):
    f = S.DOUBLE[name]
    assert (S.double_index(f, 0.0, 0.01, "and") is not None) == and_ok
    assert (S.double_index(f, 0.0, 0.01, "or") is not None) == or_ok


def test_double_or_implies_and():
    for f in S.DOUBLE.values():
        k_or = S.double_index(f, 0.0, 0.02, "or")
        if k_or is not None:
            assert S.double_index(f, 0.0, 0.02, "and") <= k_or


def test_iterated_limits_differ():
    a, b = S.iterated_limits(S.DOUBLE["m/(m+n)"])
    assert a < 1e-5 and b > 1 - 1e-5
    a, b = S.iterated_limits(S.DOUBLE["1/m+1/n"])
    assert a < 1e-3 and b < 1e-3


# ── загальне означення: границя вздовж множини ───────────────────────────────


def test_problem_limit_along_set():
    full = np.r_[np.linspace(-1, 1, 200001), 0.0]
    punct = full[full != 0]
    for delta in (0.1, 0.01, 0.001):
        assert S.oscillation_near(S.bump, 0.0, full, delta) == 1.0  # a ∈ A: границі немає
        assert S.oscillation_near(S.bump, 0.0, punct, delta) == 0.0  # A = ℝ ∖ {0}: границя 0
    right = full[full > 0]
    step = lambda x: 1.0 if x > 0 else -1.0  # noqa: E731
    assert S.oscillation_near(step, 0.0, right, 0.01) == 0.0  # справа: границя 1
    assert S.oscillation_near(step, 0.0, full, 0.01) == 2.0


# ── теорема 15 ────────────────────────────────────────────────────────────────


def test_theorem15_witness_sequence():
    rng = np.random.default_rng(0)
    pts = rng.uniform(-1, 1, (200000, 2))
    disc = pts[np.linalg.norm(pts, axis=1) < 1]  # A — відкритий круг; a = (1, 0) на межі, a ∈ Ā ∖ A
    a = np.array([1.0, 0.0])
    xs = S.witness_sequence(a, disc, 25)
    d = np.linalg.norm(xs - a, axis=1)
    assert np.all(d <= 1 / np.arange(1, 26)) and np.all(np.linalg.norm(xs, axis=1) < 1)


def test_problem_sin_dense():
    n = S.sin_hit(0.5, 1e-3)
    assert n == 3783 and abs(math.sin(n) - 0.5) < 1e-3
    assert all(abs(math.sin(k) - 0.5) >= 1e-3 for k in range(1, n))
    sub = S.sin_subsequence(0.5, 8)
    assert all(a < b for a, b in itertools.pairwise(sub))
    assert all(abs(math.sin(k) - 0.5) < 1 / j**2 for j, k in enumerate(sub, 1))


# ── теорема 16 ────────────────────────────────────────────────────────────────


@pytest.mark.parametrize("k", [-3.0, -1.0, 0.5, 2.0, 10.0])
def test_problem_parabola_lines(k):
    t = np.geomspace(1e-1, 1e-8, 30)
    assert abs(S.parabola_fn(t, k * t)[-1]) < 1e-6  # на прямій y = kx → 0
    assert np.allclose(S.angle_fn(t, k * t), 2 * k / (1 + k * k))  # 2xy/(x²+y²) стала на прямій


def test_problem_parabola_sequence():
    n = np.arange(1, 1000)
    x, y = 1 / n, 1 / n**2
    assert np.allclose(S.parabola_fn(x, y), 0.5)  # (1/n, 1/n²) → 0, а f → 1/2 ≠ f(0) = 0
    assert S.parabola_fn(0.0, 0.0) == 0.0


# ── застосування ────────────────────────────────────────────────────────────────


def test_magnet_iterated_limits():
    assert S.magnet(1e12, 1e-6) > 0.999 and S.magnet(10, 1e-12) < 1e-9


def test_gibbs():
    assert math.isclose(S.gibbs_limit(), 1.17898, abs_tol=1e-5)
    for n in (50, 200, 1000):
        assert math.isclose(
            float(S.square_partial(np.array([np.pi / (2 * n)]), n)[0]),
            S.gibbs_limit(),
            abs_tol=2e-3,
        )
    assert abs(float(S.square_partial(np.array([0.5]), 2000)[0]) - 1) < 2e-3  # поточково → 1


def test_running_mean_n0():
    rng = np.random.default_rng(1)
    m = S.running_mean(rng.standard_normal(200000))
    n0 = S.tail_index(m, 0.0, 0.01)
    assert n0 is not None and 1000 < n0 < 200000  # n₀ ~ 1/ε² — порядку 10⁴
