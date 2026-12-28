"""Арнольд, §28: відображення за період, слід монодромії, параметричний резонанс, маятник Капіци; задачі."""

import math

import numpy as np
import pytest
from hypothesis import assume, given, settings
from hypothesis import strategies as st

from mathkit.core import periodic_coefficients as P
from mathkit.core.variable_coefficients import swing, transition


@settings(max_examples=20)
@given(st.integers(0, 10_000))
def test_shift_by_the_period(seed):
    # леми 1, 2: g_0^{T+s} = g_0^s·A, g_0^{nT} = Aⁿ
    a, b = np.random.default_rng(seed).normal(size=(2, 2, 2))

    def field(t):
        return a + b * math.sin(2 * math.pi * t)

    t = np.linspace(0, 3, 601)
    g = transition(field, t)
    one = P.monodromy(field, 1.0, 200)
    assert np.allclose(g[600], np.linalg.matrix_power(one, 3), rtol=1e-6, atol=1e-6)
    assert np.allclose(g[270], g[70] @ one, rtol=1e-6, atol=1e-6)


@settings(max_examples=60)
@given(st.floats(-3, 3), st.floats(-3, 3), st.floats(0.2, 3), st.sampled_from([-1, 1]))
def test_trace_decides(a, d, b, sign):
    b = sign * b
    m = np.array([[a, b], [(a * d - 1) / b, d]])
    tr = a + d
    assume(abs(abs(tr) - 2) > 0.05)
    w = np.linalg.eigvals(m)
    if abs(tr) < 2:
        assert np.allclose(abs(w), 1)
        # еліпси c·x² + (d − a)·xy − b·y² переходять у себе
        form = np.array([[m[1, 0], (d - a) / 2], [(d - a) / 2, -b]])
        assert np.allclose(m.T @ form @ m, form, atol=1e-6)
        assert np.linalg.det(form) > 0
    else:
        assert max(abs(w)) > 1
        assert min(abs(w)) < 1


def test_border_is_undecided():
    # |tr A| = 2: A = E стійке, жорданова клітина — ні
    assert np.linalg.norm(np.linalg.matrix_power(np.array([[1, 1], [0, 1]]), 50)) > 49


def test_constant_swing():
    # задача 1, с. 264
    w = 0.8
    want = np.array(
        [
            [math.cos(2 * math.pi * w), math.sin(2 * math.pi * w) / w],
            [-w * math.sin(2 * math.pi * w), math.cos(2 * math.pi * w)],
        ]
    )
    assert np.allclose(P.monodromy(swing(lambda t: w * w), 2 * math.pi), want, atol=1e-7)
    assert np.allclose(P.rotation(w, 2 * math.pi), want)
    for k in range(1, 6):
        assert abs(P.square_trace(k / 2, 0.0)) == pytest.approx(2)


def test_tongues_of_the_square_swing():
    # с. 266: межі ω = κ ± ε/(πκ) біля напівцілих і k ± ε²/k біля цілих
    for e in (0.01, 0.02):
        for kappa in (0.5, 1.5):
            w = np.linspace(kappa - 0.03, kappa + 0.03, 60_001)
            bad = w[abs(P.square_trace(w, e)) > 2 + 1e-12]
            assert bad.max() - kappa == pytest.approx(e / (math.pi * kappa), rel=0.05)
            assert kappa - bad.min() == pytest.approx(e / (math.pi * kappa), rel=0.05)
    for k in (1, 2):
        e = 0.05
        w = np.linspace(k - 0.004, k + 0.004, 80_001)
        bad = w[abs(P.square_trace(w, e)) > 2 + 1e-12]
        assert bad.max() - k == pytest.approx(e * e / k, rel=0.03)
        assert k - bad.min() == pytest.approx(e * e / k, rel=0.03)


def test_mathieu_tongues_and_friction():
    w = np.linspace(0.05, 1.6, 400)
    free = P.mathieu_map(w, 0.02)
    assert np.allclose(free[0, 0] * free[1, 1] - free[0, 1] * free[1, 0], 1, atol=1e-5)
    away = np.min(abs(w[:, None] - np.array([0.5, 1, 1.5])), axis=1) > 0.02
    assert np.all(P.radius(free)[away] < 1 + 1e-6)
    # перша зона: показник зростання ≈ εω/4 за одиницю часу
    assert math.log(P.radius(P.mathieu_map(0.5, 0.1))) == pytest.approx(
        2 * math.pi * 0.1 * 0.5 / 4, rel=0.03
    )
    # тертя 0,02 піднімає пороги: 0,16; 0,40; 0,55
    for k, want in ((0.5, 0.16), (1.0, 0.40), (1.5, 0.545)):
        near = np.linspace(k - 0.1, k + 0.1, 401)
        assert P.radius(P.mathieu_map(near, want - 0.015, 0.02)).max() < 1
        assert P.radius(P.mathieu_map(near, want + 0.015, 0.02)).max() > 1


def test_kapitza():
    # с. 267: l = 20 см, a = 1 см → N > 30 коливань за секунду
    exact = P.kapitza_threshold(0.2, 0.01)
    assert exact == pytest.approx(math.sqrt(3) / 8 * math.sqrt(9.8 / 0.2) * 20, rel=2e-3)
    assert exact == pytest.approx(30.3, abs=0.1)
    assert abs(P.kapitza_trace(0.2, 0.01, 50)) < 2
    assert P.kapitza_trace(0.2, 0.01, 25) > 2
    _, up = P.kapitza_run(0.6, 0.2, 0.01, 40, 3, 1.5, steps=60)
    assert np.abs(up[-600:]).max() < 0.2
    _, falls = P.kapitza_run(0.1, 0.2, 0.01, 20, 3, 1.5, steps=60)
    assert np.abs(falls).max() > 2


def test_task_ion_trap():
    q = np.linspace(0.85, 0.95, 101)
    assert q[P.ion_kept(0 * q, q)].max() == pytest.approx(0.908, abs=2e-3)
    # вершина трикутника
    assert P.ion_kept(0.236, 0.706)
    assert not P.ion_kept(0.238, 0.706)
    v = 0.706 * 100 * P.ATOMIC * (4e-3 * 2 * math.pi * 1.5e6) ** 2 / (4 * P.CHARGE)
    assert v == pytest.approx(260, abs=0.5)
    masses = np.arange(80, 131)
    sharp = masses[P.ion_kept(*P.filter_point(masses, 0.1675 * v, v, 4e-3, 1.5e6))]
    assert list(sharp) == [100]
    blunt = masses[P.ion_kept(*P.filter_point(masses, 0.16 * v, v, 4e-3, 1.5e6))]
    assert (blunt.min(), blunt.max()) == (99, 105)


@settings(max_examples=30)
@given(st.floats(0.1, 3))
def test_task_strong_focusing(focus):
    m = P.cell(1.0, focus)
    assert np.trace(m) == pytest.approx(2 - 1 / focus**2)
    assert np.linalg.det(m) == pytest.approx(1)
    if abs(focus - 0.5) > 0.01:
        far = P.beam(1.0, focus, 200, np.array([[1.0], [0]]))
        assert (np.abs(far).max() < 100) == (focus > 0.5)


def test_task_swing():
    r = 2.575 / 2.425
    m = P.pump(r)
    assert np.allclose(m, np.diag([-(r**1.5), -(r**-1.5)]))
    assert r**1.5 == pytest.approx(1.094, abs=1e-3)
    assert math.log(2) / math.log(r**1.5) == pytest.approx(7.7, abs=0.05)
    assert abs(np.trace(P.pump(r, math.pi / 2 * 1.028))) > 2
    assert abs(np.trace(P.pump(r, math.pi / 2 * 1.03))) < 2


def test_task_flapping():
    for active in (0, 1):
        assert np.allclose(np.linalg.eigvals(P.mode(3, active)), -1, atol=1e-6)
    hold = P.safe_hold(3)
    assert hold == pytest.approx(1.622, abs=1e-3)
    assert P.flap_growth(3, hold) == pytest.approx(1)
    assert P.flap_growth(3, 1.0) == pytest.approx(1.476, abs=1e-3)
    assert P.flap_growth(3, 3.0) < 0.21
    # звірка з прямим розв'язуванням
    m = P.monodromy(lambda t: P.mode(3, 0 if t < 1 else 1), 2.0, 2000)
    assert max(abs(np.linalg.eigvals(m))) == pytest.approx(P.flap_growth(3, 1.0), rel=1e-2)


def test_crystal_bands():
    k = np.linspace(0.01, 3.3 * math.pi, 40_000)
    inside = abs(P.crystal_trace(k, 3.0)) < 1
    edges = k[np.flatnonzero(np.diff(inside.astype(int)))]
    # верхні краї дозволених зон — точно πn
    assert np.allclose(edges[1::2][:3], np.pi * np.arange(1, 4), atol=1e-3)
    assert np.all(abs(P.crystal_trace(k, 0.0)) <= 1)
