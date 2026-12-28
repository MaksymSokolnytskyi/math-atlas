"""Арнольд, §23: стійкість за Ляпуновим, асимптотична, перше наближення, Раус — Гурвіц; задачі."""

import math

import numpy as np
import pytest
from hypothesis import given
from hypothesis import strategies as st
from scipy.integrate import solve_ivp

from mathkit.core import stability as S
from mathkit.core.topological_type import growth_bounds, lyapunov_form
from mathkit.core.trajectories import trajectory

seeds = st.integers(0, 10_000)


@given(seeds)
def test_first_approximation(seed):
    # Re λ < 0 і випадкові квадратичні члени: ln r² спадає не повільніше, ніж −γt, біля нуля
    rng = np.random.default_rng(seed)
    a = rng.normal(size=(2, 2))
    a = a - (np.linalg.eigvals(a).real.max() + 0.5) * np.eye(2)
    q = rng.normal(size=(2, 2, 2))
    p = -lyapunov_form(a)
    lo, hi = growth_bounds(a, p)
    assert lo <= hi < 0
    gamma = -hi / 2
    s = np.linspace(0, 2 * np.pi, 200)
    x = 1e-4 * np.stack([np.cos(s), np.sin(s)])
    v = a @ x + np.einsum("ijk,jm,km->im", q, x, x)
    rate = 2 * np.einsum("im,ij,jm->m", x, p, v) / np.einsum("im,ij,jm->m", x, p, x)
    assert rate.max() <= -gamma


def test_critical_cases_are_decided_by_higher_terms():
    # одна лінійна частина (центр), різні долі: доданок ±r²x
    for sign, grows in ((1, True), (-1, False)):

        def field(x, sign=sign):
            r2 = x[0] ** 2 + x[1] ** 2
            return np.stack([x[1] + sign * r2 * x[0], -x[0] + sign * r2 * x[1]])

        p = trajectory(field, [0.3, 0.0], [0.0, 4.0], 400)[:, -1]
        assert (np.hypot(*p) > 0.3) == grows


def test_author_problems():
    # с. 216, задача 2: ẋ₁ = x₂, ẋ₂ = −x₁ⁿ
    odd = trajectory(
        lambda x: np.stack([x[1], -(x[0] ** 3)]), [0.1, 0.0], np.linspace(0, 200, 2001), 6
    )
    assert np.abs(odd[0]).max() <= 0.1 + 1e-6
    assert np.abs(odd[0, -400:]).max() > 0.099  # не гасне
    even = solve_ivp(
        lambda _, x: [x[1], -(x[0] ** 2)], (0, 100), [-0.01, 0], events=lambda _, x: x[0] + 1
    )
    assert len(even.t_events[0]) >= 1
    # с. 215, задача 3: для ẍ = −x³ відношення |φ(t)|/|φ(0)| необмежене, а рівновага стійка
    ratios = []
    for v in (1e-2, 1e-4, 1e-6):
        ratios.append((2 * v * v) ** 0.25 / v)
    assert ratios[1] / ratios[0] == pytest.approx(10)


def test_attraction_without_stability():
    t = np.linspace(0, 400, 1001)
    for eps in (0.3, 0.1):
        p = trajectory(S.big_loop, [math.cos(eps), math.sin(eps)], t, 8)
        far = np.hypot(p[0] - 1, p[1])
        assert far.max() > 1.99
        assert far[-1] < 0.03


@given(st.lists(st.floats(-3, 3), min_size=2, max_size=5))
def test_hurwitz_criterion(tail):
    c = [1.0, *tail]
    top = np.roots(c).real.max() if any(tail) else 0.0
    if abs(top) > 1e-3 and np.abs(S.hurwitz_minors(c)).min() > 1e-6:
        assert S.is_stable_polynomial(c) == (top < 0)


@given(st.floats(0.05, 4), st.floats(0.05, 4), st.floats(0.05, 16))
def test_cubic_criterion(a, b, c):
    if abs(a * b - c) > 1e-3:
        assert (np.roots([1, a, b, c]).real.max() < 0) == (a * b > c)


def test_certified_region():
    a = S.jacobian(S.reversed_van_der_pol, np.zeros(2))
    p, level = S.certified_level(S.reversed_van_der_pol, a)
    assert 2.2 < level < 2.4
    w, v = np.linalg.eigh(p)
    s = np.linspace(0, 2 * np.pi, 60)
    x = 0.99 * math.sqrt(level) * v @ np.diag(w**-0.5) @ np.stack([np.cos(s), np.sin(s)])
    end = trajectory(S.reversed_van_der_pol, x, [0.0, 30.0], 1500)[..., -1]
    assert np.abs(end).max() < 1e-4


def test_task_governor():
    rest = S.governor_rest()
    assert np.allclose(S.governor(0.5, 2)(rest), 0, atol=1e-12)
    for b, j in ((0.6, 2.0), (0.2, 2.0), (0.3, 4.0), (0.5, 1.0)):
        a = S.jacobian(S.governor(b, j), rest)
        assert (np.linalg.eigvals(a).real.max() < 0) == (S.governor_number(b, j) > 1)
    assert S.governor_number(0.6, 2.0) == pytest.approx(1.70, abs=0.01)
    assert S.governor_number(0.2, 2.0) == pytest.approx(0.57, abs=0.01)
    c = np.poly(S.jacobian(S.governor(0.6, 2.0), rest))
    assert np.allclose(c, [1, 0.6, 1.5, 0.75 / math.sqrt(2)], atol=1e-6)


def test_task_write_stall():
    assert S.stall_gain(200) == pytest.approx(0.5)
    assert S.stall_gain(800) == pytest.approx(0.125)
    rest = np.array([4000.0, 4000.0, 20.0])
    for width in (200, 330, 340, 800):
        a = S.jacobian(S.write_stall(width), rest, 1e-3)
        assert (np.linalg.eigvals(a).real.max() < 0) == (S.stall_gain(width) < 0.3)
    t = np.linspace(0, 1200, 1201)
    wild = trajectory(S.write_stall(200), rest + np.array([50, 0, 0]), t, 5)
    calm = trajectory(S.write_stall(800), rest + np.array([50, 0, 0]), t, 5)
    assert np.ptp(wild[2, -160:]) > 20
    assert np.ptp(calm[2, -160:]) < 1e-3
    assert 2 * math.pi / math.sqrt(1 / 50) == pytest.approx(44.4, abs=0.1)


def test_task_stick():
    # необхідна умова a τ² < 2: при a = 1.5 стабілізувати можна, при a = 2.1 — ні
    good = [
        (p, d)
        for p in np.linspace(1.5, 1.8, 7)
        for d in np.linspace(1.5, 1.9, 9)
        if S.unstable_roots(1.5, p, d) == 0
    ]
    bad = [
        (p, d)
        for p in np.linspace(2.1, 3.3, 9)
        for d in np.linspace(1.5, 3, 11)
        if S.unstable_roots(2.1, p, d) == 0
    ]
    assert good
    assert not bad
    p, d = good[len(good) // 2]
    x = S.balance(1.5, 1.0, p, d, 200.0, 0.01)
    assert np.abs(x[-2000:]).max() < 0.02
    # рівномірна палиця: a = 3g/(2L), τ = 0.2 с
    assert 3 * 9.8 * 0.2**2 / 4 == pytest.approx(0.294)


def test_task_hopfield():
    z = S.patterns()
    w = S.memory_weights(z)
    assert np.allclose(w, w.T)
    assert np.allclose(w @ z.T, z.T)
    a = S.jacobian(S.hopfield(w), np.zeros(64))
    lam = np.linalg.eigvalsh((a + a.T) / 2)
    assert np.sum(lam > 0) == 3
    assert lam.max() == pytest.approx(3, abs=1e-5)
    rng = np.random.default_rng(4)
    good = 0
    for k in range(60):
        start = z[k % 3].copy()
        start[rng.choice(64, 13, replace=False)] *= -1
        p = trajectory(S.hopfield(w), 0.2 * start, np.linspace(0, 15, 61), 4)
        e = S.hopfield_energy(w, p)
        assert np.all(np.diff(e) < 1e-9)
        good += np.array_equal(np.sign(p[:, -1]), z[k % 3])
    assert good >= 57
    # запам'ятоване — стійкі рівноваги
    x = trajectory(S.hopfield(w), z[0], [0.0, 30.0], 600)[:, -1]
    assert np.linalg.eigvals(S.jacobian(S.hopfield(w), x)).real.max() < 0
