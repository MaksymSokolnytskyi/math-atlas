"""Шабат, ч. 1, §10: принцип аргументу, теорема Руше, відкритість, локальне обернення, ряд Бюрмана — Лагранжа,
максимум модуля, лема Шварца; вібрація верстата, округлення фільтра, розміри спалахів, екстраполяція."""

import math

import numpy as np
import pytest
from hypothesis import assume, given, settings
from hypothesis import strategies as st
from scipy import signal
from scipy.integrate import solve_ivp

from mathkit.core import geometric_principles as G

part = st.floats(-1.5, 1.5)
points = st.builds(complex, part, part)
ring = np.exp(2j * np.pi * np.arange(720) / 720)


# ── П. 33 ───────────────────────────────────────────────────────────────────────────────────


@given(st.lists(points, min_size=1, max_size=5), st.lists(points, max_size=3), points)
def test_argument_principle(zeros, poles, a):
    assume(all(abs(abs(q) - 1) > 0.05 for q in zeros + poles))
    assume(all(abs(p - q) > 1e-3 for p in zeros for q in poles))

    def f(z):
        return np.prod([z - q for q in zeros], axis=0) / np.prod(
            [z - q for q in poles] or [np.ones_like(z)], axis=0
        )

    inside = sum(abs(q) < 1 for q in zeros) - sum(abs(q) < 1 for q in poles)
    assert G.count_zeros(f) == inside
    if not poles:  # a-точки: індекс образу відносно a
        roots = np.roots(np.poly(zeros) - a * np.eye(len(zeros) + 1)[-1])
        assume(all(abs(abs(q) - 1) > 0.05 for q in roots))
        assert G.count_zeros(lambda z: f(z) - a) == sum(np.abs(roots) < 1)


def test_multiplicity_and_topology():
    assert G.count_zeros(lambda z: z**3 * np.exp(z) / (z - 0.5) ** 2) == 1
    assert (
        G.count_zeros(lambda z: z**2 + 0.3 * z.conj()) == 2
    )  # оберти мають зміст і без голоморфності
    assert G.count_zeros(np.conj) == -1  # але «нуль» тут рахується з мінусом


@given(
    st.lists(points, min_size=3, max_size=6),
    st.lists(points, min_size=1, max_size=6),
    st.floats(0.1, 0.95),
)
def test_rouche(a, b, share):
    f = lambda z: np.polynomial.polynomial.polyval(z, a)  # noqa: E731
    g = lambda z: np.polynomial.polynomial.polyval(z, b)  # noqa: E731
    assume(np.abs(f(ring)).min() > 0.1 and np.abs(g(ring)).max() > 1e-3)
    scale = share / G.leash_ratio(f, g)
    assert G.count_zeros(f) == G.count_zeros(lambda z: f(z) + scale * g(z))


def test_rouche_needs_strict_inequality():
    f, g = (lambda z: z), (lambda z: -z + 1e-9)
    assert G.leash_ratio(f, g) == pytest.approx(1, abs=1e-6)
    assert G.count_zeros(f) == 1 and G.count_zeros(lambda z: f(z) + g(z)) == 0


# ── П. 34 ───────────────────────────────────────────────────────────────────────────────────


@given(points, st.floats(0.1, 0.9), st.floats(0, 6.28))
def test_image_is_open(z0, share, t):
    f = lambda z: z**3 - z  # noqa: E731
    w0, r = f(z0), 0.3
    mu = np.abs(f(z0 + r * ring) - w0).min()
    assume(mu > 1e-3)
    roots = np.roots([1, 0, -1, -(w0 + share * mu * np.exp(1j * t))])
    assert np.abs(roots - z0).min() < r


def test_smooth_map_folds():
    x, _ = np.meshgrid(np.linspace(-0.7, 0.7, 51), np.linspace(-0.7, 0.7, 51))
    assert (x**2).min() == pytest.approx(0, abs=1e-12)  # i·y лежить на краю образу
    assert (
        len({round(v**3, 9) for v in np.linspace(-1, 1, 101)}) == 101
    )  # x³ + iy ін'єктивне, хоча якобіан у нулі 0


def test_p_different_preimages():
    f = lambda z: z**3 * (1 + z)  # noqa: E731
    for w in 0.001 * ring[::90]:
        roots = np.roots([1, 1, 0, 0, -w])
        near = roots[np.abs(roots) < 0.4]
        assert (
            len(near) == 3
            and min(abs(near[0] - near[1]), abs(near[1] - near[2]), abs(near[0] - near[2])) > 0.05
        )
        assert np.allclose(f(near), w)


@given(st.floats(0.2, 2))
def test_lagrange_series_of_the_book(a):
    d = G.inverse_series(lambda z: z * np.exp(-a * z), 0, 8, 0.6 / a)
    assert np.allclose(
        d[1:], [(a * n) ** (n - 1) / math.factorial(n) for n in range(1, 8)], rtol=1e-6
    )


def test_lagrange_series_inverts():
    d = G.inverse_series(np.sin, 0.3, 25, 0.5)
    w = 0.1 + 0.05j
    assert np.polynomial.polynomial.polyval(w, d) == pytest.approx(
        np.arcsin(math.sin(0.3) + w), abs=1e-9
    )


# ── П. 35 ───────────────────────────────────────────────────────────────────────────────────


@given(st.lists(points, min_size=2, max_size=6), st.floats(0, 0.99), st.floats(0, 6.28))
def test_maximum_modulus(c, r, t):
    f = lambda z: np.polynomial.polynomial.polyval(z, c)  # noqa: E731
    top = np.abs(f(ring)).max()
    assert abs(f(r * np.exp(1j * t))) <= top * (1 + 1e-3) + 1e-9
    if np.abs(f(ring)).min() > 0.05 and G.count_zeros(f) == 0:
        assert abs(f(r * np.exp(1j * t))) >= np.abs(f(ring)).min() * (1 - 2e-2)


def test_modulus_derivative_has_a_conjugate():
    f, df = (lambda z: z**3 - z + 0.5), (lambda z: 3 * z * z - 1)
    z, h = 0.4 + 0.7j, 1e-6
    dx = (abs(f(z + h)) - abs(f(z - h))) / (2 * h)
    dy = (abs(f(z + 1j * h)) - abs(f(z - 1j * h))) / (2 * h)
    assert (dx - 1j * dy) / 2 == pytest.approx(np.conj(f(z)) * df(z) / (2 * abs(f(z))), abs=1e-8)


def test_unbounded_domain_breaks_the_principle():
    y = np.linspace(0, 20, 50)
    assert np.allclose(np.abs(np.exp(-1j * np.linspace(-9, 9, 40))), 1)
    assert np.abs(np.exp(-1j * (1j * y))).max() > 1e8


@given(
    st.lists(st.builds(complex, st.floats(-0.6, 0.6), st.floats(-0.6, 0.6)), max_size=4),
    st.floats(0.01, 0.99),
    st.floats(0, 6.28),
)
def test_schwarz_lemma(zeros, r, t):
    z = r * np.exp(1j * t)
    w = z * np.prod([(z - a) / (1 - a.conjugate() * z) for a in zeros])
    assert abs(w) <= abs(z) + 1e-12
    if zeros:
        assert abs(w) < abs(z)


# ── Задачі ──────────────────────────────────────────────────────────────────────────────────


def _newton_roots(damping, cut, delay):
    found = []
    for a in np.linspace(0.001, 0.6, 8):
        for b in np.linspace(0.5, 2, 16):
            s = a + 1j * b
            for _ in range(50):
                slope = 2 * s + 2 * damping + cut * delay * np.exp(-s * delay)
                s = s - G.chatter(s, damping, cut, delay) / slope
                if abs(s) > 50:
                    break
            if (
                abs(s) < 50
                and s.real > 1e-7
                and s.imag > 0
                and abs(G.chatter(s, damping, cut, delay)) < 1e-9
            ):
                if all(abs(s - q) > 1e-6 for q in found):
                    found.append(s)
    return 2 * len(found)


@given(st.floats(0.01, 0.6), st.floats(0.4, 4))
@settings(max_examples=15, deadline=None)
def test_task_chatter_counts(cut, turns):
    delay = 2 * np.pi * turns
    w = np.linspace(1.0002, 3, 20000)
    level, phase = G.border(0.03, w)
    gap = np.abs((w * delay - phase + np.pi) % (2 * np.pi) - np.pi)
    crossings = level[gap < 0.02]
    assume(crossings.size == 0 or np.abs(crossings - cut).min() > 0.01)
    assert G.unstable_roots(0.03, cut, delay) == _newton_roots(0.03, cut, delay)


def test_task_chatter_numbers():
    w = np.linspace(1.0002, 1.5, 100001)
    level, _ = G.border(0.03, w)
    assert level.min() == pytest.approx(2 * 0.03 * 1.03, abs=1e-6)
    assert all(G.unstable_roots(0.03, 0.06, 2 * np.pi * t) == 0 for t in np.linspace(0.4, 4, 25))
    depth = lambda mm: mm / 2 * 0.0618  # noqa: E731
    turn = lambda rpm: 2 * np.pi * 15000 / rpm  # noqa: E731
    assert G.unstable_roots(0.03, depth(6), turn(15000)) == 0
    assert G.unstable_roots(0.03, depth(6), turn(10000)) == 2

    def swing(rpm):
        step, lag = 0.02, round(turn(rpm) / 0.02)
        x, v = [0.0] * (lag + 1), 1.0
        for _ in range(12000):
            force = -0.06 * v - x[-1] - depth(6) * (x[-1] - x[-1 - lag])
            v += step * force
            x.append(x[-1] + step * v)
        return max(map(abs, x[-1000:])) / max(map(abs, x[1000:2000]))

    assert swing(15000) < 1 < swing(10000)


def test_task_rounding():
    a = signal.butter(6, 0.04)[1]
    parts = signal.butter(6, 0.04, output="sos")[:, 3:]
    assert G.denominator_floor(a) == pytest.approx(3.1e-6, rel=0.02)
    assert G.safe_bits(a) == 20 and max(G.safe_bits(q) for q in parts) == 8
    assert not G.is_stable(G.rounded(a, 16)) and G.is_stable(G.rounded(a, 20))
    assert all(G.is_stable(G.rounded(q, b)) for q in parts for b in range(8, 25))
    assert all(G.is_stable(G.rounded(a, b)) for b in range(20, 40))


@given(st.floats(0.1, 0.95))
def test_task_outbreak(rate):
    n = np.arange(1, 6000)
    p = G.outbreak(rate, n)
    if rate < 0.9:
        assert p.sum() == pytest.approx(1, abs=1e-6)
        assert (n * p).sum() == pytest.approx(1 / (1 - rate), rel=1e-3)
    d = G.inverse_series(lambda z: z * np.exp(-rate * z), 0, 7, 0.6)
    assert np.allclose(d[1:] * np.exp(-rate * n[:6]), p[:6], rtol=1e-6)


def test_task_outbreak_numbers():
    n = np.arange(1, 6000)
    p = G.outbreak(0.75, n)
    assert p[0] == pytest.approx(0.472, abs=0.001) and p[n > 50].sum() == pytest.approx(
        0.0036, abs=1e-4
    )
    assert 1 - (1 - p[n > 50].sum()) ** 100 == pytest.approx(0.30, abs=0.01)
    assert G.outbreak(0.9, n)[n > 50].sum() == pytest.approx(0.042, abs=0.001)
    s = G.simulate_outbreaks(0.75, 40000, 10**5, np.random.default_rng(1))
    assert (s == 1).mean() == pytest.approx(p[0], abs=0.01) and 1 - 1 / s.mean() == pytest.approx(
        0.75, abs=0.01
    )
    dying = G.outbreak(1.5, n).sum()
    assert dying == pytest.approx(math.exp(1.5 * (dying - 1))) and dying == pytest.approx(
        0.417, abs=0.001
    )


@given(st.lists(st.floats(-1, 1), min_size=2, max_size=9), st.floats(-2, 2), st.floats(-1, 1))
def test_task_forecast_bound(c, x, y):
    p = np.polynomial.Chebyshev(c)
    top = np.abs(p(np.cos(np.linspace(0, np.pi, 2001)))).max()
    assume(top > 1e-3)
    z = complex(x, y)
    assert abs(p(z)) <= 1.001 * top * G.walsh_bound(len(c) - 1, z)
    assert abs(p(1.4)) <= 1.001 * top * G.growth(len(c) - 1, 1.4)


def test_task_forecast_numbers():
    assert [float(G.growth(n, 1.4)) for n in (1, 2, 3, 8)] == pytest.approx(
        [1.4, 2.92, 6.78, 514.4], abs=0.1
    )
    assert float(G.walsh_bound(1, 1.4)) == pytest.approx(2.38, abs=0.005)
    assert np.allclose(
        G.growth(5, np.array([1.1, 2.0])), np.polynomial.Chebyshev.basis(5)(np.array([1.1, 2.0]))
    )


def test_exercises():
    assert G.count_zeros(lambda z: z**7 - 5 * z**4 + z**2 - 2) == 4
    assert G.count_zeros(lambda z: z**7 - 5 * z**4 + z**2 - 2, radius=2) == 7
    assert G.count_zeros(lambda z: np.exp(z) - 4 * z**3) == 3
    top = np.abs(np.sin(np.pi * np.array([0.5 + 1j, 0.5]))).max()
    assert top == pytest.approx(math.cosh(math.pi))
    d = G.inverse_series(lambda z: z - z * z, 0, 7, 0.4)
    assert np.allclose(d[1:], [1, 1, 2, 5, 14, 42])
    s = solve_ivp(lambda t, y: [y[1], -y[0]], (0, 1), [0, 1], rtol=1e-9)
    assert s.y[0, -1] == pytest.approx(math.sin(1), abs=1e-6)
