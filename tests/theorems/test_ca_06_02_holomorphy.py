"""Шабат, ч. 2, §2: комплексна диференційовність, кратна формула Коші, ряди, плюригармонічність, теорема Гартогса;
розподіл місць, форми ліній, відновлення таблиці, два регулятори."""

import math

import numpy as np
import pytest
from hypothesis import given, settings
from hypothesis import strategies as st

from mathkit.core import several as S

small = st.builds(lambda r, t: r * np.exp(1j * t), st.floats(0, 0.6), st.floats(0, 6.28))


def _f(a, b):
    return np.exp(a * b) / (3 - a - b)


def _vector(f):
    return lambda z: f(z[0], z[1])


# ── П. 3 ────────────────────────────────────────────────────────────────────────────────────


@given(small, small)
def test_derivatives(a, b):
    d, bar = S.wirtinger(_vector(_f), [a, b])
    assert np.abs(bar).max() < 1e-8
    exact = [_f(a, b) * (b + 1 / (3 - a - b)), _f(a, b) * (a + 1 / (3 - a - b))]
    assert np.allclose(d, exact, atol=1e-7)
    d, bar = S.wirtinger(lambda z: z[0] * np.conj(z[1]), [a, b])
    assert abs(bar[1] - a) < 1e-8 and abs(bar[0]) < 1e-8


@given(small, small)
def test_cauchy_integral_over_skeleton(a, b):
    assert S.cauchy(_f, (a, b), (1, 1), 96) == pytest.approx(_f(a, b), abs=1e-9)


def test_power_series():
    c = S.coefficients(_f, (1, 1), 64)
    pairs = [(j, k) for j in range(4) for k in range(4)]
    for j, k in pairs:  # Σ (ab)^m/m! · Σ C(p+q, p) a^p b^q / 3^{p+q+1}
        exact = sum(
            math.comb(j + k - 2 * m, j - m) / 3 ** (j + k - 2 * m + 1) / math.factorial(m)
            for m in range(min(j, k) + 1)
        )
        assert c[j, k] == pytest.approx(exact, abs=1e-12)
    for r in (0.5, 1.0, 1.3):  # нерівності Коші
        top = np.abs(_f(*S.skeleton((r, r), 200))).max()
        assert all(abs(c[j, k]) <= top / r ** (j + k) + 1e-12 for j, k in pairs)


def test_separate_smoothness_is_not_enough():
    f = lambda x, y: x * y / (x**2 + y**2)  # noqa: E731
    t = np.geomspace(1e-9, 1, 20)
    assert (f(t, 0 * t) == 0).all() and (f(0 * t, t) == 0).all() and np.allclose(f(t, t), 0.5)
    slope = [
        (f(h, y) - 0) / h for y in (1e-1, 1e-2, 1e-3) for h in (1e-8,)
    ]  # ∂f/∂x(0, y) = 1/y → ∞
    assert slope == pytest.approx([10, 100, 1000], rel=1e-3)


def test_all_derivatives_and_still_a_jump():
    flat = lambda t: np.exp(-1 / t**2)  # noqa: E731
    g = lambda x, y: flat(x) * flat(y) / (flat(x) ** 2 + flat(y) ** 2)  # noqa: E731
    assert g(0.1, 0.1) == pytest.approx(0.5) and g(0.1, 0.4) < 1e-35


@given(small, small, small)
def test_lines_through_zero(a, b, t):
    if abs(a) + abs(b) > 0.05 and abs(t) > 0.01:
        f = lambda z: z[0] ** 2 * np.conj(z[1]) / (abs(z[0]) ** 2 + abs(z[1]) ** 2)  # noqa: E731
        assert f((t * a, t * b)) == pytest.approx(t * f((a, b)), abs=1e-9)
    _, bar = S.wirtinger(
        lambda z: z[0] ** 2 * np.conj(z[1]) / (abs(z[0]) ** 2 + abs(z[1]) ** 2), [0.5, 0.3]
    )
    assert abs(bar[1]) > 0.1


# ── П. 4 ────────────────────────────────────────────────────────────────────────────────────


@given(small, small)
def test_pluriharmonic(a, b):
    z = np.array([a, b])
    assert np.abs(S.mixed_hessian(lambda q: _f(q[0], q[1]).real, z)).max() < 1e-4
    u = lambda q: (q[0] * np.conj(q[1])).real  # noqa: E731
    m = S.mixed_hessian(u, z)
    assert (
        abs(np.trace(m)) < 1e-6 and abs(m[0, 1] - 0.5) < 1e-6
    )  # гармонічна, але не плюригармонічна


@given(small, small, st.integers(-3, 3), st.integers(-3, 3))
def test_poisson_over_skeleton(a, b, j, k):
    t = 2 * np.pi * np.arange(96) / 96
    data = np.cos(np.add.outer(j * t, k * t))
    power = lambda w, m: w**m if m >= 0 else np.conj(w) ** (-m)  # noqa: E731
    assert S.poisson(data, (a, b)) == pytest.approx((power(a, j) * power(b, k)).real, abs=1e-9)
    share = S.quadrant_share(data + 1e-3)
    if (j, k) != (0, 0):
        assert share == pytest.approx(1.0 if j * k < 0 else 0.0, abs=1e-9)


# ── П. 5 ────────────────────────────────────────────────────────────────────────────────────


@given(small, small, st.floats(1, 3))
def test_schwarz_with_a_zero(z0, z, r):
    """Нерівність (1): функція з нулем у z₀."""
    z0, z = r * z0, r * z
    f = lambda w: (np.exp(w) - np.exp(z0)) / 2  # noqa: E731
    top = np.abs(f(r * np.exp(1j * np.linspace(0, 2 * np.pi, 400)))).max() * 1.001
    assert abs(f(z)) <= top * r * abs(z - z0) / abs(r * r - np.conj(z0) * z) + 1e-9


@given(small, small, small, small)
def test_bounded_implies_continuous(a, b, c, d):
    """Лема 1 для бікруга радіуса 1, M/2 ≥ |f|."""
    top = 2 * np.abs(_f(*S.skeleton((1, 1), 120))).max() * 1.001
    rate = lambda z, w: abs(z - w) / abs(1 - np.conj(w) * z)  # noqa: E731
    assert abs(_f(a, b) - _f(c, d)) <= top * (rate(a, c) + rate(b, d)) + 1e-9


def test_radii_of_the_proof():
    """Круг радіуса 2R/3 навколо будь-якої точки круга R/3 містить нуль і лежить у крузі R."""
    a = np.random.default_rng(0).uniform(-1, 1, (1000, 2)) @ [1, 1j]
    a = a[np.abs(a) < 1] / 3
    assert (np.abs(a) < 2 / 3).all() and (np.abs(a) + 2 / 3 < 1).all()


# ── Задачі ──────────────────────────────────────────────────────────────────────────────────


def test_task_seats():
    small_case = S.seats([0.5, 0.3], [0.2, 0.6])
    assert small_case[1, 1] == pytest.approx(0.5 * 0.6 + 0.2 * 0.3) and small_case[
        2, 0
    ] == pytest.approx(0.15)
    margins = np.random.default_rng(7).normal(0.32, 1.1, 199)
    p, q = S.district_chances(margins)
    alone = S.seats(p, q)
    assert alone.sum() == pytest.approx(1) and abs(alone.min()) < 1e-12
    assert (np.arange(200) * alone.sum(1)).sum() == pytest.approx(p.sum())
    assert alone.sum(1)[100:].sum() == pytest.approx(0.189, abs=0.002)
    assert alone.sum(0)[100:].sum() == pytest.approx(0.0027, abs=0.0002)
    both = S.with_swing(margins, 0.3)
    assert both.sum(1)[100:].sum() == pytest.approx(0.32, abs=0.005) and both.sum(0)[
        100:
    ].sum() == pytest.approx(0.078, abs=0.003)


@given(st.floats(-20, 20), st.floats(-20, 20))
def test_task_spectra(x, y):
    line = lambda q: 1 / (1 + 1j * q)  # noqa: E731
    assert S.twisted(x, y) == pytest.approx((line(x) * line(y)).real, abs=1e-12)
    assert S.absorption(x, y) == pytest.approx(line(x).real * line(y).real, abs=1e-12)
    assert S.absorption(x, y) == pytest.approx((S.twisted(x, y) + S.twisted(x, -y)) / 2, abs=1e-12)


def test_tails_of_the_lines():
    assert abs(S.twisted(10.0, -10.0)) > 80 * S.absorption(10.0, 10.0)


def test_task_square():
    prime, k = 257, 6
    rng = np.random.default_rng(0)
    e = S.extend_square(rng.integers(0, prime, (k, k)), prime)
    for i in range(
        2 * k
    ):  # усі рядки й стовпці, навіть не використані в побудові, — многочлени степеня < k
        assert S.lagrange(range(k), e[i, :k].tolist(), range(k, 2 * k), prime) == e[i, k:].tolist()
        assert S.lagrange(range(k), e[:k, i].tolist(), range(k, 2 * k), prime) == e[k:, i].tolist()
    known = np.ones((32, 32), dtype=bool)
    known[:17, :17] = False
    assert not S.repair(known)[:17, :17].any()
    known[3, 4] = True
    assert S.repair(known).all()
    assert (17 * 17) / 32**2 > 0.25 and S.samples_needed(0.25, 1e-9) == 73


@settings(deadline=None)
@given(st.integers(0, 10**6))
def test_quarter_must_be_hidden(seed):
    """Щоб процес став, треба сховати щонайменше (k+1)² клітинок."""
    rng = np.random.default_rng(seed)
    known = rng.uniform(size=(12, 12)) < rng.uniform(0.2, 0.8)
    if not S.repair(known).all():
        assert (~known).sum() >= 49


def test_task_knobs():
    path = S.one_at_a_time((-2, 2), 12)
    assert np.allclose(path[2], (-1.8, 1.62)) and S.response(*path[2]) == pytest.approx(
        87.1, abs=0.05
    )
    reached = [S.response(*p) for p in path[::2]]
    assert next(i for i, r in enumerate(reached) if r > 91.5) == 7
    grid = np.array([(-2.0 + a, 2.0 + b) for a in (-1, 0, 1) for b in (-1, 0, 1)])
    assert np.allclose(S.fitted_top(grid, S.response(*grid.T)), 0, atol=1e-9)
    rng = np.random.default_rng(0)
    tops = [S.fitted_top(grid, S.response(*grid.T) + 0.5 * rng.normal(size=9)) for _ in range(300)]
    assert np.median([S.response(*t) for t in tops]) > 91
