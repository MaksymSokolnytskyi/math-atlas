"""Вінберг, гл. 3 §3: основна теорема алгебри (теорема 1), леми 1–6, наслідки 1–2; контрприклади
на кожен інгредієнт доведення (ℝ, ℚ, eᶻ, скінченні поля); задачі (межа Коші, 𝔽ₚ, обертання)."""

from __future__ import annotations

import cmath

import numpy as np
import pytest
from hypothesis import assume, given, settings
from hypothesis import strategies as st

from mathkit.core import polynomials as P

re = st.floats(-3, 3, allow_nan=False, allow_infinity=False)
cx = st.builds(complex, re, re)
cpoly = st.lists(cx, min_size=2, max_size=7).filter(lambda f: abs(f[-1]) > 0.1)


@settings(max_examples=150, deadline=None)
@given(cpoly)
def test_theorem1_and_corollaries(f):
    roots = np.roots(f[::-1])
    assert len(roots) == len(f) - 1  # наслідок 2: n коренів з кратностями
    scale = sum(abs(a) for a in f) * (1 + max(abs(r) for r in roots)) ** len(f)
    for r in roots:
        assert abs(P.c_eval(f, r)) <= 1e-7 * scale
    # наслідок 1: f = a_n Π (z − c_i)
    back = f[-1] * np.poly(roots)[::-1]
    assert np.allclose(back, f, atol=1e-6 * scale)


@settings(max_examples=200, deadline=None)
@given(cx, cx)
def test_lemma2_and_triangle(z, w):
    assert abs(z + w) <= abs(z) + abs(w) + 1e-12
    assert abs(abs(z) - abs(w)) <= abs(z - w) + 1e-12


def test_lemma1_componentwise():
    zk = [complex(1 + 1 / k, (-1) ** k / k) for k in range(1, 2000)]
    assert abs(zk[-1] - 1) < 1e-3
    assert max(abs(z.real - 1) for z in zk[-10:]) <= max(abs(z - 1) for z in zk[-10:])


@settings(max_examples=100, deadline=None)
@given(cpoly)
def test_lemma5_growth(f):
    r = 10 * P.cauchy_bound(f)
    vals = [abs(P.c_eval(f, r * cmath.exp(1j * t))) for t in np.linspace(0, 6.28, 50)]
    assert min(vals) > abs(f[0])  # далеко від нуля |f| більше за |f(0)|


@settings(max_examples=200, deadline=None)
@given(cpoly, cx)
def test_lemma6_dalembert(f, z0):
    v = abs(P.c_eval(f, z0))
    assume(v > 1e-6)
    s = P.dalembert_step(f, z0)
    assert s["t"] < 1 / s["A"] if s["A"] else True
    # гарантія 1 − tᵖ(1 − At) < 1 точна, але при майже нульовому c_p крок t мізерний
    # і tᵖ губиться в округленні — такі випадки чисельно нічого не перевіряють
    assume(1 - s["bound"] > 1e-9)
    # ratio = |f(z₁)|/|f(z₀)|: абсолютна похибка чисельника ~1e-16 ділиться на v (знайдено
    # hypothesis: f = 1 + iz, z₀ = 0.99999i, v = 1e-5 — ratio перевищує bound на 5.5e-12)
    assert s["ratio"] <= s["bound"] + 1e-12 * (1 + 1 / v)


def test_lemma6_at_critical_point():
    # z³ − 3z + 3 у z0 = 1: f'(1) = 0, тож p = 2 і крок іде вздовж уявної осі
    f = [3, -3, 0, 1]
    s = P.dalembert_step(f, 1)
    assert s["p"] == 2
    assert abs(s["z1"].real) < 1e-12
    assert s["ratio"] < 1


def test_counterexample_reals():
    # над ℝ: inf |x² + 1| = 1 досягається в 0, але лема Д'Аламбера не працює — потрібен напрям ±i
    xs = np.linspace(-5, 5, 10001)
    assert np.min(np.abs(xs**2 + 1)) == pytest.approx(1)
    s = P.dalembert_step([1, 0, 1], 0)
    assert abs(s["z1"].real) < 1e-12  # спуск — лише з дійсної осі


def test_counterexample_rationals():
    # над ℚ inf |x² − 2| = 0 не досягається: потрібна повнота (Больцано — Вейєрштрасс)
    from fractions import Fraction

    best = min(abs(Fraction(p, q) ** 2 - 2) for q in range(1, 200) for p in range(q, 2 * q))
    assert 0 < best < Fraction(1, 1000)


def test_counterexample_exp():
    # eᶻ: Д'Аламбер працює (функція голоморфна, не стала), але inf|eᶻ| = 0 не досягається —
    # немає леми 5 (|e^{z_k}| ↛ ∞ при z_k → ∞ уздовж від'ємної осі)
    vals = [abs(cmath.exp(-k)) for k in range(1, 40)]
    assert vals[-1] < 1e-16 and min(vals) > 0


@pytest.mark.parametrize("p", [2, 3, 5, 7, 11])
def test_problem2_finite_field_not_closed(p):
    f = P.rootless_over_fp(p)
    assert f == P.norm([1, -1] + [0] * (p - 2) + [1], p)  # xᵖ − x + 1
    assert P.roots_fp(f, p) == []


@settings(max_examples=150, deadline=None)
@given(cpoly)
def test_problem1_cauchy_bound(f):
    b = P.cauchy_bound(f)
    assert all(abs(r) < b + 1e-9 for r in np.roots(f[::-1]))


def test_problem1_bound_is_sharp():
    # zⁿ − M: корені на колі |z| = M^{1/n}, межа 1 + M; для n = 1 майже точна
    assert P.cauchy_bound([-5, 1]) == 6 and abs(np.roots([1, -5])[0]) == 5


@settings(max_examples=80, deadline=None)
@given(cpoly, st.floats(0.2, 6))
def test_problem3_winding_counts_roots(f, r):
    roots = np.roots(f[::-1])
    assume(all(abs(abs(z) - r) > 0.05 for z in roots))
    assert P.winding_number(f, r, m=20000) == sum(abs(z) < r for z in roots)


def test_durand_kerner():
    f = [3, -3, 0, 1]
    z, hist = P.durand_kerner(f)
    assert len(hist) < 100
    assert np.allclose(
        sorted(z, key=lambda w: (w.real, w.imag)),
        sorted(np.roots(f[::-1]), key=lambda w: (w.real, w.imag)),
    )
