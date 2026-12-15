"""Шварц, гл. II §9 — зв'язність: зв'язні скінченні топології, теореми 32–34 (інтервали, образ,
проміжні значення), ε-зв'язність, лінійна зв'язність, теорема 36 (перехід через межу)."""

from __future__ import annotations

import math

import numpy as np
import pytest
from hypothesis import given, settings
from hypothesis import strategies as st

from mathkit.core import connectedness as C
from mathkit.core.topologies import all_topologies, is_hausdorff

# ── задача 1: скінченні топології ───────────────────────────────────────────────


@pytest.mark.parametrize("n,expected", [(1, 1), (2, 3), (3, 19), (4, 233)])
def test_problem_connected_topologies(n, expected):
    assert C.count_connected_topologies(n) == expected


def test_discrete_disconnected_indiscrete_connected():
    for n in (2, 3):
        for t in all_topologies(n):
            if len(t) == 2**n:
                assert not C.is_connected(t, n)  # дискретна: кожна точка відкрито-замкнена
            if len(t) == 2:
                assert C.is_connected(t, n)  # антидискретна
            if is_hausdorff(t, n):
                assert not C.is_connected(t, n)  # гаусдорфова скінченна (n ≥ 2) = дискретна


# ── задача 2: проміжні значення ─────────────────────────────────────────────────


def test_problem_ivt_root():
    c, steps = C.ivt_bisection(lambda x: x**3 + x - 1, 0.0, 1.0, 0.0, 1e-6)
    assert abs(c**3 + c - 1) < 5e-6 and steps == C.bisection_steps(1, 1e-6) == 20
    assert c == pytest.approx(0.6823278, abs=1e-6)


@given(st.floats(-0.99, 0.99), st.floats(1e-4, 1.0))
@settings(max_examples=50, deadline=None)
def test_sin_inv_takes_all_values(y, b):
    """sin(1/x) на будь-якому ]0, b[ набуває всіх значень з [−1, 1] — і все ж розривна в 0 при f(0) = 0."""
    k = math.ceil(1 / (b * 2 * math.pi)) + 1
    x = 1 / (math.asin(y) + 2 * math.pi * k)
    assert 0 < x < b and math.sin(1 / x) == pytest.approx(y, abs=1e-9)


def test_ivt_fails_on_disconnected():
    """Теорема 34: на E = [0, 1] ∪ [2, 3] індикатор [2, 3] неперервний, набуває 0 і 1, але не 1/2."""
    x = np.r_[np.linspace(0, 1, 100), np.linspace(2, 3, 100)]
    f = (x >= 2).astype(float)
    assert set(f) == {0.0, 1.0}


# ── задача 3: ε-компоненти ──────────────────────────────────────────────────────


def test_problem_two_circles():
    pts = C.two_circles(60)
    c1, c2 = C.chord(1, 60), C.chord(2, 60)
    assert C.eps_components(pts, c2 - 1e-9)[0] == 61  # внутрішнє коло вже з'єднане, зовнішнє — ні
    assert C.eps_components(pts, c2 + 1e-9)[0] == 2
    assert C.eps_components(pts, 1 - 1e-9)[0] == 2
    assert C.eps_components(pts, 1 + 1e-9)[0] == 1
    assert C.eps_components(pts, c1 - 1e-9)[0] == 120
    ms = C.merge_scales(pts)
    assert ms[-1] == pytest.approx(1.0) and ms[-2] == pytest.approx(c2)


@given(st.integers(5, 60), st.integers(0, 10**6))
@settings(max_examples=30, deadline=None)
def test_components_match_mst(n, seed):
    pts = np.random.default_rng(seed).normal(size=(n, 2))
    ms = C.merge_scales(pts)
    eps = float(np.median(ms))
    assert C.eps_components(pts, eps)[0] == 1 + int(np.sum(ms > eps))


# ── задача 4: антиподальні точки ───────────────────────────────────────────────


def test_problem_antipodal():
    f = lambda t: math.sin(t) + 0.5 * math.cos(2 * t) + 0.3 * math.sin(3 * t) + 0.2 * math.cos(t)  # noqa: E731
    th = C.antipodal_point(f)
    assert 0 <= th <= math.pi and f(th) == pytest.approx(f(th + math.pi), abs=1e-9)
    assert th == pytest.approx(3.03598, abs=1e-4)


@given(st.lists(st.floats(-2, 2), min_size=4, max_size=8))
@settings(max_examples=40, deadline=None)
def test_antipodal_any_trig(c):
    f = lambda t: sum(a * math.sin((k + 1) * t + k) for k, a in enumerate(c))  # noqa: E731
    th = C.antipodal_point(f)
    assert abs(f(th) - f(th + math.pi)) < 1e-6


# ── задача 5 і теорема 36 ──────────────────────────────────────────────────────


def test_problem_customs():
    path = lambda t: np.array([2 * t, t * t])  # noqa: E731
    t = C.boundary_crossing(path, lambda p: p @ p < 1, 0.0, 1.0)
    assert t == pytest.approx(math.sqrt(math.sqrt(5) - 2), abs=1e-10)
    assert float(np.linalg.norm(path(t))) == pytest.approx(1.0, abs=1e-9)


def test_concatenation_is_path():
    p = lambda t: np.array([t, 0.0])  # noqa: E731
    q = lambda t: np.array([1.0, t])  # noqa: E731
    r = C.concatenate(p, q)
    ts = np.linspace(0, 1, 2001)
    pts = np.array([r(t) for t in ts])
    assert (
        np.max(np.linalg.norm(np.diff(pts, axis=0), axis=1)) < 2e-3
    )  # неперервний (без стрибка в 1/2)
    assert np.allclose(r(0), [0, 0]) and np.allclose(r(1), [1, 1])


def test_lemniscate_same_image_different_paths():
    t = np.linspace(0, 2 * np.pi, 4001)
    a, b = C.lemniscate(t), C.lemniscate(t, reverse=True)
    assert not np.allclose(a, b)  # різні відображення
    assert np.allclose(np.sort(a[:, 0]), np.sort(b[:, 0]))  # той самий образ
    assert np.allclose(np.sort(a[:, 1]), np.sort(b[:, 1]))
