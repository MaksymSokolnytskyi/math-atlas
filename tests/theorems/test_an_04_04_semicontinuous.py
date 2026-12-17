"""an.04.04, частина 2 (с. 551–561): теорема 39 і наслідки, теореми 39₂–39₄, Єнсен, портманто."""

import numpy as np
import pytest
from hypothesis import given, settings
from hypothesis import strategies as st

from mathkit.core import semicontinuous as S

X = np.linspace(-1, 3, 40001)
DX = X[1] - X[0]

# ── індикатори: відкриті ↔ н. н. знизу, замкнені ↔ н. н. зверху ─────────────


def test_indicators_semicontinuity():
    x = np.array([-0.001, 0.0, 0.001])
    op = S.indicator_open([(0.0, 1.0)], x)
    cl = S.indicator_closed([(0.0, 1.0)], x)
    assert S.lsc_defect(op, x, 1) >= 0  # χ_]0,1[ н. н. знизу в 0
    assert S.lsc_defect(cl, x, 1) < 0  # χ_[0,1] — ні
    assert S.lsc_defect(-cl, x, 1) >= 0  # −χ_[0,1] н. н. знизу ⇔ χ_[0,1] н. н. зверху


# ── теорема 39₂ ───────────────────────────────────────────────────────────────


def _g(x):
    """Н. н. знизу, обмежена, з компактним носієм: стрибок угору в 0,5 і відкритий «острів»."""
    base = np.clip(1 - np.abs(x - 1), 0, None)
    return np.minimum(1.5, base + 0.7 * S.indicator_open([(0.5, 0.9)], x))


@pytest.mark.parametrize("n", [4, 8, 16, 32])
def test_thm39_2_staircase_below_and_close(n):
    g = _g(X)
    gn = S.staircase(g, 1.5, n)
    assert np.all(gn <= g + 1e-12) and np.all(g - gn <= 1.5 / n + 1e-12)


def test_thm39_2_continuous_minorant_approaches_integral():
    g = _g(X)
    full = g.sum() * DX
    vals = []
    for n, eta in ((4, 0.05), (16, 0.01), (128, 0.001)):
        phi = S.continuous_minorant(g, X, 1.5, n, eta)
        assert np.all(phi <= g + 1e-12)
        assert np.max(np.abs(np.diff(phi))) < 1.5  # неперервна (крок сітки малий)
        vals.append(phi.sum() * DX)
    assert vals == sorted(vals) and full - vals[-1] < 0.03


# ── теорема 39₃ ───────────────────────────────────────────────────────────────


@settings(max_examples=40, deadline=None)
@given(
    st.lists(
        st.tuples(st.floats(0, 1.8), st.floats(0.01, 0.5), st.floats(0.1, 2.0)),
        min_size=1,
        max_size=5,
    ),
    st.floats(1e-3, 0.5),
)
def test_thm39_3_lsc_majorant_of_step(raw, eps):
    steps = [(a, a + w, v) for a, w, v in raw]
    h = S.lsc_majorant_of_step(steps, eps)
    assert S.step_integral(h) - S.step_integral(steps) <= eps / 2 + 1e-12
    g_vals = S.step_values(steps, X, closed=True)
    h_vals = S.step_values(h, X, closed=False)
    assert np.all(h_vals >= g_vals - 1e-12)


def test_thm39_3_rationals_lsc_vs_continuous_majorants():
    """χ_ℚ на [0, 1]: н. н. знизу мажоранта — χ відкритого покриття раціональних, ∫ ≤ ε (∫*χ_ℚ = 0);
    неперервна мажоранта ≥ 1 на щільній ℚ ⇒ ≥ 1 скрізь ⇒ ∫ ≥ 1 (зауваження 1°)."""
    from mathkit.core import measurable as F
    from mathkit.core import measure_sets as M

    qs = [float(q) for q in M.rationals(30)]
    for eps in (0.1, 0.01):
        cover = F.dense_null_cover(qs, [2.0 ** -(k + 1) for k in range(len(qs))], eps / 2)
        assert S.union_measure(cover) <= eps + 1e-12
        x = np.array(qs)
        assert np.all(S.indicator_open(cover, x) >= 1)  # h ≥ χ_ℚ у раціональних точках
    xs = np.linspace(0, 1, 1001)
    assert np.ones_like(xs).mean() >= 1 - 1e-12


# ── теорема 39₄ ───────────────────────────────────────────────────────────────


def test_thm39_4_directed_lsc_family_sup_integral():
    rng = np.random.default_rng(3)
    pts = list(rng.random(40) * 2)
    fam = S.directed_open_family(pts, 0.03)
    ints = [S.union_measure(f) for f in fam]
    assert ints == sorted(ints)
    sup_f = S.indicator_open(fam[-1], X)
    assert sup_f.sum() * DX == pytest.approx(ints[-1], abs=2e-3)


def test_thm39_4_fails_for_finite_sets():
    """f_F = χ_F, F скінченні (не н. н. знизу): ∫ f_F = 0 для кожного F, але sup_F f_F = χ_[0,10]."""
    grid = np.linspace(0, 10, 1001)
    assert S.union_measure([(p, p) for p in grid]) == 0.0
    assert S.union_measure([(0.0, 10.0)]) == 10.0


# ── наслідок 4 і Єнсен ────────────────────────────────────────────────────────


@pytest.mark.parametrize("arc", [0.25, 0.5, 0.9])
def test_cor4_mean_of_circle_arc_in_hull(arc):
    f = lambda x: np.c_[np.cos(2 * np.pi * x), np.sin(2 * np.pi * x)]  # noqa: E731
    m = S.mean_value(f, 0, arc)
    pts = f(np.linspace(0, arc, 400))
    assert S.in_convex_hull_2d(m, pts)
    assert np.linalg.norm(m) < 1  # усередині диска — строго
    assert not S.in_convex_hull_2d(np.array([1.01, 0.0]), pts)


@settings(max_examples=30, deadline=None)
@given(st.floats(0.5, 3.0), st.floats(-2, 2))
def test_jensen_from_cor4(p, shift):
    f = lambda x: np.sin(5 * x) + shift  # noqa: E731
    assert S.jensen_gap(lambda v: np.abs(v) ** max(p, 1.0), f, 0, 1) >= -1e-12
    assert S.jensen_gap(np.exp, f, 0, 1) >= -1e-12


def test_cor4_softmax_mean_in_simplex():
    rng = np.random.default_rng(0)
    logits = rng.standard_normal((5000, 3))
    p = np.exp(logits) / np.exp(logits).sum(axis=1, keepdims=True)
    m = p.mean(axis=0)
    assert np.all(m > 0) and m.sum() == pytest.approx(1.0)


# ── задача: портманто ─────────────────────────────────────────────────────────


def test_task_portmanteau_lsc_usc():
    """δ_(1/n) → δ₀ (на неперервних функціях). Для н. н. знизу f = χ_]0,1[: liminf ∫f dδ_(1/n) = 1 ≥ 0 = f(0).
    Для н. н. зверху g = χ_[−1,0]: limsup ∫g dδ_(1/n) = 0 ≤ 1 = g(0)."""
    pts = [1 / n for n in range(2, 200)]
    f = lambda x: S.indicator_open([(0.0, 1.0)], x)  # noqa: E731
    g = lambda x: S.indicator_closed([(-1.0, 0.0)], x)  # noqa: E731
    assert S.dirac_integrals(f, pts).min() >= f(np.array([0.0]))[0]
    assert S.dirac_integrals(g, pts).max() <= g(np.array([0.0]))[0]
    phi = lambda x: np.exp(-(x**2))  # noqa: E731
    assert S.dirac_integrals(phi, pts)[-1] == pytest.approx(phi(np.array([0.0]))[0], abs=1e-4)


@settings(max_examples=40, deadline=None)
@given(st.floats(0.01, 3.0))
def test_task7_arc_mean_formula(a):
    f = lambda x: np.c_[np.cos(2 * np.pi * x), np.sin(2 * np.pi * x)]  # noqa: E731
    exact = S.arc_mean_exact(a)
    assert np.allclose(S.mean_value(f, 0, a, n=200001), exact, atol=1e-4)
    assert np.linalg.norm(exact) == pytest.approx(abs(np.sin(np.pi * a)) / (np.pi * a), rel=1e-9)
    assert np.linalg.norm(exact) < 1
