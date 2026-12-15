"""Шварц, гл. II §10 — компоненти зв'язності (теореми 36₂–36₇), критерії негомеоморфності, обернена
до строго монотонної (теорема 37), метрики на ℝ̄ (теорема 38)."""

from __future__ import annotations

import itertools
import math

import numpy as np
import pytest
from hypothesis import given, settings
from hypothesis import strategies as st

from mathkit.core import connectedness as C
from mathkit.core.topologies import all_topologies

# ── компоненти ────────────────────────────────────────────────────────────────


@pytest.mark.parametrize("n", [2, 3, 4])
def test_components_partition_and_clopen(n):
    """Компоненти розбивають простір; у скінченному (локально зв'язному) просторі кожна відкрито-замкнена."""
    full = frozenset(range(n))
    for t in all_topologies(n):
        comps = C.finite_components(t, n)
        assert frozenset().union(*comps) == full and sum(map(len, comps)) == n
        for k in comps:
            assert k in t and (full - k) in t  # теорема 36₆
        assert (len(comps) == 1) == C.is_connected(t, n)


def test_problem_level_set_components():
    f = lambda x, y: np.sin(np.pi * x) * np.sin(np.pi * y)  # noqa: E731
    box = (0.0, 4.0, 0.0, 3.0)
    assert C.level_components(f, box, 0.5) == 6  # додатні клітинки шахівниці 4 × 3
    assert C.level_components(f, box, 0.0) == 6
    assert C.level_components(f, box, -0.3) == 1  # лінії нулів з'єднують усе
    assert C.level_components(f, box, 1.0) == 0


# ── критерії негомеоморфності ─────────────────────────────────────────────────


def test_problem_letters():
    classes = C.homeomorphism_classes_letters()
    assert ["T", "Y"] in classes
    assert sum(len(c) for c in classes) == len(C.LETTERS) and len(classes) == len(C.LETTERS) - 1


def test_cut_numbers():
    assert C.cut_signature(C.LETTERS["I"]) == ((1, 1), (2,))  # відрізок: внутрішня точка розрізає
    assert C.cut_signature(C.LETTERS["O"]) == ((1,), (1,))  # коло: жодна точка не розрізає
    assert max(C.cut_signature(C.LETTERS["X"])[0]) == 4


def test_comb_path():
    p, q = (2.5, 1 / 3), (-1.0, 0.75)
    path = C.comb_path(p, q)
    assert np.allclose(path[0], p) and np.allclose(path[-1], q)
    for a, b in itertools.pairwise(path):
        assert a[0] == b[0] == 0.0 or a[1] == b[1]  # кожен відрізок — на осі Oy або горизонтальний


# ── теорема 37 ─────────────────────────────────────────────────────────────────


@given(st.floats(-50, 50))
@settings(max_examples=60, deadline=None)
def test_monotone_inverse(y):
    f = lambda x: x + math.sin(x)  # noqa: E731  — строго зростає (f' = 1 + cos x ≥ 0, нулі ізольовані)
    x = C.monotone_inverse(f, y, -60, 60)
    assert f(x) == pytest.approx(y, abs=1e-9)


def test_problem_kepler():
    e_anom = C.kepler_E(1.0, 0.5)
    assert e_anom - 0.5 * math.sin(e_anom) == pytest.approx(1.0, abs=1e-12)
    assert e_anom == pytest.approx(1.498701, abs=1e-6)
    ms = np.linspace(0, 6.2, 200)
    es = [C.kepler_E(m, 0.9) for m in ms]
    assert all(np.diff(es) > 0)  # обернена теж строго зростає
    assert max(np.abs(np.diff(es))) < 0.3  # і неперервна (без стрибків на дрібній сітці)


def test_continuous_injection_is_monotone():
    x = np.linspace(-3, 3, 10001)
    for f in (np.arctan, lambda t: t**3 + t, lambda t: -np.exp(t)):
        d = np.diff(f(x))
        assert np.all(d > 0) or np.all(d < 0)


# ── теорема 38 і задача 4 ──────────────────────────────────────────────────────


def test_problem_balls_at_infinity():
    assert C.ball_at_infinity("arctg", 0.01) == pytest.approx(math.tan(math.pi / 2 - 0.01))
    assert C.ball_at_infinity("th", 0.01) == pytest.approx(math.atanh(0.99))
    assert C.ball_at_infinity("x/(1+|x|)", 0.01) == pytest.approx(99.0)
    assert C.ball_at_infinity("th", 0.01) < 3 < 99 < C.ball_at_infinity("arctg", 0.01)


@pytest.mark.parametrize("name", list(C.SQUASH))
def test_ext_metric_axioms(name):
    rng = np.random.default_rng(1)
    pts = np.r_[rng.normal(scale=1.5, size=40), np.inf, -np.inf]
    d = C.squash_metric(name, pts[:, None], pts[None, :])
    assert np.allclose(d, d.T) and np.allclose(np.diag(d), 0)
    assert np.all(d[~np.eye(len(pts), dtype=bool)] > 0)
    assert np.all(
        d[:, None, :] <= d[:, :, None] + d[None, :, :] + 1e-12
    )  # d(i,k) ≤ d(i,j) + d(j,k)


@pytest.mark.parametrize("name", list(C.SQUASH))
def test_metrics_equivalent_on_sequences(name):
    """n → +∞ у кожній метриці (вони задають одну топологію), хоча швидкість різна."""
    n = np.array([1.0, 3.0, 10.0, 1e5])
    d = C.squash_metric(name, n, np.inf)
    assert np.all(np.diff(d) <= 0) and d[0] > d[-1] and d[-1] < 1e-4


@pytest.mark.parametrize("n", [1, 2, 5, 8])
def test_problem_checkerboard(n):
    board = C.checkerboard(n)
    assert C.pixel_components(board, diagonal=False) == (n * n + 1) // 2  # кожна клітинка окремо
    assert C.pixel_components(board, diagonal=True) == 1  # кути з'єднують усе
