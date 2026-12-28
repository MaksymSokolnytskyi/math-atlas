"""Арнольд, §35: поле з компактним носієм має потік; лінійне поле на проєктивному просторі; задачі."""

import math

import numpy as np
import pytest
from hypothesis import given, settings
from hypothesis import strategies as st
from scipy.linalg import expm

from mathkit.core import complete_flow as F

T = st.floats(-2, 2)


@settings(max_examples=25, deadline=None)
@given(T, T)
def test_group_property(s, t):
    p = np.random.default_rng(0).uniform(-1.2, 1.2, (40, 2))
    one = F.flow(F.swirl, F.flow(F.swirl, p, t, 200), s, 200)
    assert np.allclose(one, F.flow(F.swirl, p, s + t, 400), atol=1e-6)
    out = np.linalg.norm(p, axis=1) >= 1
    assert np.array_equal(one[out], p[out])


def test_glued_from_small_steps():
    # п. 3: g^t = (g^{ε/2})ⁿ g^r
    p = np.array([[0.3, 0.2], [-0.5, 0.4]])
    eps, t = 0.3, 1.7
    n = int(t // (eps / 2))
    q = F.flow(F.swirl, p, t - n * eps / 2, 40)
    for _ in range(n):
        q = F.flow(F.swirl, q, eps / 2, 40)
    assert np.allclose(q, F.flow(F.swirl, p, t, 400), atol=1e-7)


def test_linear_field_at_infinity():
    rng = np.random.default_rng(1)
    a, x = rng.normal(size=(3, 3)), rng.normal(size=3)

    def chart(x):
        return np.concatenate([[1 / x[0]], x[1:] / x[0]])

    h = 1e-6
    num = (chart(expm(h * a) @ x) - chart(expm(-h * a) @ x)) / (2 * h)
    assert np.allclose(F.at_infinity(a, chart(x)), num, atol=1e-5 * (1 + abs(num).max()))
    # на нескінченно далекій площині поле дотикається до неї й нульове на власних напрямах
    s = a + a.T
    v = np.linalg.eigh(s)[1][:, 0]
    y = np.concatenate([[0.0], v[1:] / v[0]])
    assert F.at_infinity(a, np.array([0.0, 0.7, -2]))[0] == 0
    assert np.allclose(F.at_infinity(s, y), 0, atol=1e-10)


def test_task_sorting():
    x = np.array([3.0, 1.0, 5.0, 2.0, 4.0])
    h = F.sort_flow(x, np.linspace(0, 12, 60))
    assert np.allclose(np.diag(h[-1]), [5, 4, 3, 2, 1], atol=1e-4)
    for m in h[::10]:
        assert np.allclose(np.linalg.eigvalsh(m), [1, 2, 3, 4, 5], atol=1e-5)
    score = [np.trace(m @ np.diag([5, 4, 3, 2, 1.0])) for m in h]
    assert np.all(np.diff(score) > -1e-7)


def test_task_warp():
    fold = math.sqrt(math.e)
    assert F.folding(lambda p: F.push(p, 0.98 * fold, 1.0)) > 0
    assert F.folding(lambda p: F.push(p, 1.05 * fold, 1.0)) < 0
    assert F.folding(lambda p: F.push(p, 3.0, 1.0)) == pytest.approx(1 - 3 / fold, abs=1e-3)
    assert F.folding(lambda p: F.carry(p, 3.0, 1.0), 5.0) > 0.02
    assert np.allclose(F.carry(np.zeros((1, 2)), 3.0, 1.0), [[3, 0]], atol=1e-9)


def test_task_stream():
    rng = np.random.default_rng(2)
    d = 50
    lam = np.concatenate([[4.0], np.ones(d - 1)])
    q = np.linalg.qr(rng.normal(size=(d, d)))[0]
    x = rng.normal(size=(20_000, d)) * np.sqrt(lam) @ q.T
    w = F.follow(x)
    good = np.abs(w @ q[:, 0])
    assert good[0] < 0.5
    assert good[2000] > 0.85
    assert good[-1] > 0.99
    # гладка модель: ẇ = Cw − (w, Cw)w
    c = np.diag([3.0, 1.0, 0.5])
    w0 = np.array([0.1, 0.7, 0.7])
    h = 1e-5
    a, b, m = (
        F.sphere_flow(c, w0, 0.4 + h),
        F.sphere_flow(c, w0, 0.4 - h),
        F.sphere_flow(c, w0, 0.4),
    )
    assert np.allclose((a - b) / (2 * h), c @ m - (m @ c @ m) * m, atol=1e-7)


def test_task_echo():
    rng = np.random.default_rng(3)
    w = rng.normal(0, 200.0, 4000)
    t = np.array([0.0, F.half_width(200.0), 0.03, 0.05, 0.06, 0.07])
    free = F.signal(w, t)
    assert free[1] == pytest.approx(1 / math.e, abs=0.02)
    assert free[3:].max() < 0.05
    echo = F.signal(w, t, pulse=0.03, decay=10.0)
    assert echo[4] == pytest.approx(math.exp(-0.6))
    assert echo[[3, 5]].max() < 0.2
