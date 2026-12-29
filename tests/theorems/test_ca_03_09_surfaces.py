"""Шабат, ч. 1, §9: склеювання листів, рід поверхні, періоди sn, конформний тор; задачі автора;
тінь екрана, маятник в уявному часі, мозаїка на торі, клітини-ґратки."""

import math
from itertools import pairwise

import numpy as np
import pytest
from hypothesis import given, settings
from hypothesis import strategies as st
from scipy.integrate import quad, solve_ivp
from scipy.special import ellipk

from mathkit.core import multivalued as M
from mathkit.core import riemann_surfaces as R
from mathkit.core.residues import residue

part = st.floats(-2, 2)
points = st.builds(complex, part, part)


# ── П. 31 ───────────────────────────────────────────────────────────────────────────────────


@given(st.floats(-1.5, 1.5), st.floats(0.05, 3), st.integers(-4, 4))
def test_arcsine_sheets_mix_half_planes(x, y, k):
    z = np.sin(x + k * np.pi + 1j * y)  # точка k-ї смуги, верхня половина
    assert np.sign(z.imag) == (-1) ** k * np.sign(math.cos(x))


def test_neighbourhood_of_infinity_visits_all_sheets():
    path = 30 * np.exp(1j * np.linspace(0.1, 0.1 + 8 * np.pi, 4000))
    w = [np.arcsin(path[0])]
    for z in path[1:]:
        a = np.arcsin(z)
        k = np.arange(-12, 13)
        c = np.concatenate([a + 2 * np.pi * k, np.pi - a + 2 * np.pi * k])
        w.append(c[np.abs(c - w[-1]).argmin()])
    w = np.array(w)
    assert np.allclose(np.sin(w), path) and (np.sign(w.imag) == np.sign(w[0].imag)).all()
    sheets = np.unique(np.round(w.real / np.pi).astype(int))
    assert len(sheets) >= 8 and {0, 1} <= {int(s) % 2 for s in sheets}


def test_genus_by_permutations():
    f = M.nested_root
    base = 0.6 + 0.0j  # усі петлі з однієї точки
    lead = np.linspace(base, 2.5, 200) - 0.6j * np.sin(np.linspace(0, np.pi, 200))
    loops = (
        M.circle(0, 0.6),
        M.circle(1, 0.4, np.pi),
        np.concatenate([lead, M.circle(0, 2.5), lead[::-1]]),
    )
    perms = [M.monodromy(f, loop) for loop in loops]
    assert [M.cycles(p) for p in perms] == [[2, 2], [2, 1, 1], [4]]
    assert R.genus(perms) == 0
    for b in (2, 4, 6, 8):
        assert R.genus([(1, 0)] * b) == (b - 2) // 2
    with pytest.raises(ValueError, match="розпадається"):
        R.genus([(1, 0, 3, 2), (1, 0, 3, 2)])


# ── П. 32 ───────────────────────────────────────────────────────────────────────────────────


@given(points, st.floats(0.05, 0.9))
def test_elliptic_sine_has_two_periods(z, m):
    a, b = ellipk(m), ellipk(1 - m)
    w = R.jacobi_sn(z, m)
    if abs(w) > 50:
        return
    for shift in (4 * a, 2j * b):
        assert R.jacobi_sn(z + shift, m) == pytest.approx(w, rel=1e-6, abs=1e-6)
    assert R.jacobi_sn(2 * a - z, m) == pytest.approx(
        w, rel=1e-6, abs=1e-6
    )  # те саме значення вдруге


def test_elliptic_sine_takes_every_value_twice():
    m = 0.4
    a, b = ellipk(m), ellipk(1 - m)
    half = -a - 0.3j * b + np.array([0, 2 * a, 2 * a + 2j * b, 2j * b, 0])
    edge = np.concatenate([np.linspace(p, q, 4000) for p, q in pairwise(half)])
    for value in (0.3 + 0.2j, -0.5j):
        turns = np.angle(np.roll(d := R.jacobi_sn(edge, m) - value, -1) / d).sum() / (2 * np.pi)
        assert turns == pytest.approx(0, abs=1e-6)  # один корінь і один полюс у половині
    grid = (np.linspace(-1, 3, 400) * a)[:, None] + 1j * np.linspace(-0.3, 1.7, 200) * b
    near = np.abs(R.jacobi_sn(grid, m) - (0.3 + 0.2j)) < 0.02
    assert near[:200].any() and near[200:].any()


@given(st.floats(1.2, 6), st.floats(-3, 3))
def test_torus_map_is_conformal(big, psi):
    eta = float(R.torus_height(big, 1, psi))
    assert eta == pytest.approx(quad(lambda t: 1 / (big + math.cos(t)), 0, psi)[0], abs=1e-8)
    assert float(R.torus_angle(big, 1, eta)) == pytest.approx(psi, abs=1e-6)
    h = 1e-5
    p = lambda a, b: R.torus_point(big, 1, a, R.torus_angle(big, 1, b))  # noqa: E731
    u, v = (
        (p(0.3 + h, eta) - p(0.3 - h, eta)) / (2 * h),
        (p(0.3, eta + h) - p(0.3, eta - h)) / (2 * h),
    )
    size = big + math.cos(psi)
    assert abs(u @ v) < 1e-4 * size**2
    assert np.linalg.norm(u) == pytest.approx(size, rel=1e-4) and np.linalg.norm(
        v
    ) == pytest.approx(size, rel=1e-4)


# ── Задачі автора ───────────────────────────────────────────────────────────────────────────


def test_author_residue_of_branches():
    root = lambda z, s: s * np.sqrt(z)  # noqa: E731
    assert residue(lambda z: np.exp(1 / (1 + root(z, 1))), 1, 0.3) == pytest.approx(0, abs=1e-10)
    assert residue(lambda z: np.exp(1 / (1 + root(z, -1))), 1, 0.3, 1024) == pytest.approx(
        -1, abs=1e-8
    )


@given(points)
def test_author_sine_of_product(z):
    s = np.sqrt(complex(np.pi**2 / 4 - z * (np.pi - z)))
    assert np.cos(s) == pytest.approx(np.sin(z), abs=1e-9)


@given(st.floats(-2, 2))
def test_author_branches_outside_the_interval(a):
    for total, back in ((2, True), (1.5, False)):
        z = M.circle(0.5, 2, 0.1)
        turn = np.exp(
            1j
            * (
                a * np.angle(z[1:] / z[:-1]).sum()
                + (total - a) * np.angle((1 - z[1:]) / (1 - z[:-1])).sum()
            )
        )
        assert (abs(turn - 1) < 1e-9) == back


def test_author_continuous_with_essential_singularity():
    r = np.array([0.9, 0.99, 0.999])
    for t in (0.0, 0.5, 1.5):
        z = 1 - (1 - r) * np.exp(1j * t) * math.cos(t)
        assert (np.abs(z) <= 1).all()
        assert (np.abs((z - 1) * np.exp(1 / (z - 1))) <= np.abs(z - 1)).all()
    assert abs(1e-3 * np.exp(1e3 / 2)) > 1e100  # із зовнішнього боку росте


# ── Практичні задачі ────────────────────────────────────────────────────────────────────────


@given(st.floats(0.5, 4), st.floats(0.3, 6.0), st.floats(1, 5))
@settings(max_examples=40)
def test_task_screen_equations(r, angle, k):
    h = 1e-3
    x, y = r * math.cos(angle), r * math.sin(angle)

    def u(a, b):
        return R.behind_screen(k, math.hypot(a, b), math.atan2(b, a) % (2 * np.pi), 1.2)

    if abs(y) < 0.05 and x > 0:
        return
    lap = (u(x + h, y) + u(x - h, y) + u(x, y + h) + u(x, y - h) - 4 * u(x, y)) / h**2
    assert abs(lap + k * k * u(x, y)) < 2e-3 * k**4
    slope = (R.behind_screen(k, r, h, 1.2) - R.behind_screen(k, r, -h, 1.2)) / (2 * h)
    assert abs(slope) < 1e-9  # тверда стіна
    assert R.sheet_wave(k, r, angle) == pytest.approx(R.sheet_wave(k, r, angle + 4 * np.pi))
    assert (
        abs(R.sheet_wave(k, r, angle) - R.sheet_wave(k, r, angle + 2 * np.pi)) > 1e-6
        or abs(angle - np.pi) < 0.1
    )


def test_task_screen_numbers():
    def loss(hz, drop):
        r, down = math.hypot(20, drop), math.atan2(20, drop)
        return -20 * math.log10(
            abs(R.behind_screen(2 * np.pi * hz / 343, r, 2 * np.pi - down, np.pi / 2))
        )

    assert [loss(f, 1) for f in (125, 500, 2000)] == pytest.approx([7.2, 8.9, 12.0], abs=0.1)
    assert [loss(f, 3) for f in (125, 500, 2000)] == pytest.approx([10.0, 14.1, 19.6], abs=0.1)
    edge = abs(R.behind_screen(9.0, 400.0, 3 * np.pi / 2, np.pi / 2))
    assert edge == pytest.approx(0.5, abs=0.02)  # на межі тіні — половина амплітуди


@given(st.floats(0.2, 2.9))
@settings(max_examples=20)
def test_task_pendulum(amplitude):
    real, imaginary = R.pendulum_periods(amplitude)
    assert imaginary == pytest.approx(R.pendulum_periods(np.pi - amplitude)[0])
    for sign, period in ((-1, real), (1, imaginary)):
        s = solve_ivp(
            lambda t, y, a=sign: [y[1], a * math.sin(y[0])],
            (0, period),
            [amplitude, 0],
            rtol=1e-10,
            atol=1e-10,
        )
        assert s.y[:, -1] == pytest.approx([amplitude, 0], abs=1e-4)


def test_task_pendulum_numbers():
    unit = math.sqrt(1 / 9.81)
    assert R.pendulum_periods(math.radians(150))[0] * unit == pytest.approx(3.54, abs=0.01)
    assert R.pendulum_periods(math.radians(150))[1] * unit == pytest.approx(2.04, abs=0.01)
    assert R.pendulum_periods(math.pi / 2)[0] == pytest.approx(R.pendulum_periods(math.pi / 2)[1])


def test_task_tiles():
    height = 2 * float(R.torus_height(5, 3, np.pi))
    assert height / (2 * np.pi) == pytest.approx(3 / 4)
    n, m = 32, 24
    psi = R.torus_angle(5, 3, -height / 2 + height * np.arange(1, m) / m)
    for a, b in pairwise(psi):
        along = 2 * np.pi / n * (5 + 3 * math.cos((a + b) / 2))
        assert 3 * (b - a) == pytest.approx(along, rel=0.02)
    assert (5 + 3) / (5 - 3) == 4


def test_task_cells():
    rng = np.random.default_rng(0)
    g = np.arange(0, 800, 5.0)
    places = (g[:, None] + 1j * g).ravel()

    def score(scales, noise=0.03, trials=40):
        hits = 0
        for _ in range(trials):
            z = complex(*rng.uniform(0, 795, 2))
            seen = np.array([R.phases(z, s) + noise * rng.standard_normal(2) for s in scales])
            hits += abs(R.decode(seen, scales, places) - z) < 20
        return hits / trials

    assert score((40,)) < 0.1 and score((40, 56)) < 0.4
    assert score((40, 56, 78)) > 0.75 and score((40, 56, 78, 110)) > 0.95
    z = np.array([10 + 7j, 10 + 7j + 40 * R.HEX[1], 10 + 7j + 40 * (3 - 2 * R.HEX[1])])
    assert np.allclose((R.phases(z, 40.0) - R.phases(z[0], 40.0) + 0.5) % 1, 0.5)


def test_exercises():
    assert R.genus([(1, 2, 0)] * 2) == 0
    assert R.genus([(1, 2, 0)] * 3) == 1
    assert R.genus([(1, 0)] * 6) == 2
    assert 2 * float(R.torus_height(math.sqrt(2), 1, np.pi)) == pytest.approx(2 * np.pi)


def test_task_pendulum_step_limit():
    unit, m = math.sqrt(1 / 9.81), math.sin(math.radians(75)) ** 2
    limit = R.pendulum_periods(math.radians(150))[1] / 4
    assert limit * unit == pytest.approx(0.51, abs=0.01)
    assert abs(R.jacobi_sn(0.999j * limit, m)) > 300  # полюс навпроти нижньої точки
    ring = 0.5 * limit * np.exp(2j * np.pi * np.arange(256) / 256)
    c = np.abs(np.fft.fft(R.jacobi_sn(ring, m)) / 256 / (0.5 * limit) ** np.arange(256))
    assert (c[41] / c[21]) ** (-1 / 20) == pytest.approx(limit, rel=0.01)
