"""Шабат, ч. 1, §7: гамма-функція методом Коші, вітки кореня, перерозклад елемента, радіуси вздовж шляху,
гомотопія; порожнина під дорогою, композит, похідна порядку 1/2, сила Казимира."""

import math

import numpy as np
import pytest
from hypothesis import assume, given
from hypothesis import strategies as st
from scipy.special import gamma, zeta

from mathkit.core import continuation as C
from mathkit.core.residues import residue

part = st.floats(-2, 2)
points = st.builds(complex, part, part)


# ── П. 26 ───────────────────────────────────────────────────────────────────────────────────


@given(st.floats(-3.6, 4), st.floats(-2, 2))
def test_gamma_by_subtracting_terms(x, y):
    z = complex(x, y)
    assume(min(abs(z + k) for k in range(4)) > 0.05)
    # біля краю Re z = −(n + 1) квадратура грубішає, тому беремо запас: n = 5
    assert C.gamma(z, 5) == pytest.approx(gamma(z), rel=1e-6, abs=1e-7)


def test_gamma_continuations_agree():
    z = -1.5 + 0.4j
    assert C.gamma(z, 1) == pytest.approx(C.gamma(z, 5))
    assert C.gamma(z + 1) == pytest.approx(z * C.gamma(z))
    for k in range(4):
        assert residue(gamma, -k, 0.3) == pytest.approx((-1) ** k / math.factorial(k))


def test_original_integral_fails_on_the_left():
    t = np.logspace(-12, 0, 200_000)
    body = np.exp(-t) * t ** (-0.5 - 1)  # Re z = −1/2
    parts = [np.trapezoid(body[t > e], t[t > e]) for e in (1e-4, 1e-6, 1e-8)]
    assert parts[0] < parts[1] / 5 < parts[2] / 25


@given(st.floats(-3.1, 3.1), st.floats(0.1, 5))
def test_root_changes_sign_after_a_turn(phi, r):
    path = r * np.exp(1j * (phi + np.linspace(0, 2 * np.pi, 50)))
    start = np.sqrt(path[0])
    w = C.root_along(path, start)
    assert np.allclose(w**2, path) and w[-1] == pytest.approx(-start)
    twice = C.root_along(np.concatenate([path, path[1:]]), start)
    assert twice[-1] == pytest.approx(start)


def test_three_steps_lead_to_another_branch():
    path = np.exp(
        1j * np.linspace(np.pi / 2, np.pi / 2 + 2 * np.pi, 60)
    )  # √[3]z із верхньої півплощини
    turn = np.cumsum(np.angle(path[1:] / path[:-1]))[-1]
    before = np.exp(1j * np.pi / 6)
    after = before * np.exp(1j * turn / 3)
    assert after**3 == pytest.approx(path[-1]) and abs(after - before) > 1


# ── П. 27 ───────────────────────────────────────────────────────────────────────────────────


@given(st.floats(0.05, 0.4), st.floats(-3, 3))
def test_recentring_a_series(step, angle):
    b = 1 + step * np.exp(1j * angle)
    c = C.recentre(C.root_element(1, 120), b - 1)
    assert np.allclose(c[:6], C.root_element(b, 6), rtol=1e-6)


def test_long_chain_of_discs_loses_everything():
    path = np.exp(1j * np.linspace(0, np.pi, 9))
    assert abs(C.along(C.root_element(1, 200), path)[0] - 1j) > 1e20
    assert C.root_along(path, 1)[-1] == pytest.approx(1j)


@given(points, points, st.lists(points, min_size=1, max_size=5))
def test_radius_is_lipschitz(a, b, marks):
    r = [min(abs(p - m) for m in marks) for p in (a, b)]
    assert abs(r[0] - r[1]) <= abs(a - b) + 1e-12


def test_radius_reaches_the_singular_point():
    for a in (1, 1j, -0.5 + 2j):
        c = C.root_element(a, 400)
        assert abs(c[-2] / c[-1]) == pytest.approx(abs(a), rel=1e-2)


@pytest.mark.parametrize("height", [1.0, 0.6, 0.2, 0.05, -0.05, -0.2, -1.0])
def test_homotopy_through_the_branch_point(height):
    t = np.linspace(0, np.pi, 4001)
    path = np.cos(t) + 1j * height * np.sin(t)
    assert C.root_along(path, 1)[-1] == pytest.approx(1j if height > 0 else -1j)


# ── Задачі ──────────────────────────────────────────────────────────────────────────────────


def test_task_cavity():
    x = np.arange(-20, 21, 2.0)
    mass = -2000 * np.pi * 1.5**2
    g = C.pull(x, [3 - 6j], [mass]).real
    assert mass == pytest.approx(-14137, abs=1)
    assert C.pull(3.0, [3 - 6j], [mass]).real * 1e8 == pytest.approx(-31.5, abs=0.1)
    place, found = C.line_poles(x, g)
    assert place[0] == pytest.approx(3 + 6j) and found[0] == pytest.approx(mass)
    rng = np.random.default_rng(1)
    fits = [C.line_poles(x, g + 2e-8 * rng.standard_normal(len(x))) for _ in range(200)]
    depth = np.array([p[0].imag for p, _ in fits if len(p)])
    size = np.sqrt([-m[0] / (2000 * np.pi) for p, m in fits if len(p)])
    assert len(depth) == 200
    assert 5 < np.percentile(depth, 5) < np.percentile(depth, 95) < 6.6
    assert 1.4 < np.percentile(size, 5) < np.percentile(size, 95) < 1.6
    places, masses = C.line_poles(x, C.pull(x, [-5 - 4j, 7 - 6j], [-9000, -14000]).real, 2)
    k = np.argsort(places.real)
    assert np.allclose(places[k], [-5 + 4j, 7 + 6j], rtol=1e-5) and np.allclose(
        masses[k], [-9000, -14000], rtol=1e-4
    )


def test_task_composite():
    c = C.contrast_series(11)
    w = C.disc_series(c)
    assert np.allclose(w, [1] + [2] * 10)
    value = np.polynomial.polynomial.polyval
    assert value(9, c) == pytest.approx(-2.86e7, rel=1e-2)
    assert value(C.cut_to_disc(9), w) == pytest.approx(3.159, abs=1e-3)
    assert value(C.cut_to_disc(99), w) == pytest.approx(8.79, abs=1e-2)
    h = np.array([0.5, 9, 99, -0.9])
    d = C.cut_to_disc(h)
    assert (np.abs(d) < 1).all() and np.allclose(4 * d / (1 - d) ** 2, h)


def test_task_heat():
    day = 86400
    t = np.linspace(0, 10 * day, 4801)
    q = C.heat_flux(10 * np.sin(2 * np.pi * t / day), t[1], 1265.0)
    last = slice(-480, None)
    assert q[last].max() == pytest.approx(1265 * 10 * math.sqrt(2 * np.pi / day), rel=1e-3)
    assert q[last].max() == pytest.approx(108, abs=0.5)
    assert t[last][q[last].argmax()] / 3600 % 24 == pytest.approx(
        3, abs=0.1
    )  # температура — о шостій
    hot = [(e * 20 + 1100 * 33) / (e + 1100) for e in (14000, 400)]
    assert hot == pytest.approx([20.9, 29.5], abs=0.1)


@given(st.floats(-0.7, 1.5), st.floats(-0.7, 1.5))
def test_orders_add_up(a, b):
    assume(a + b > -0.9)
    t = np.linspace(0, 1, 1201)
    f = t**3
    once = C.fractional(f, t[1], a + b)
    assert np.allclose(
        C.fractional(C.fractional(f, t[1], a), t[1], b), once, atol=5e-3 * once.max()
    )
    assert once[-1] == pytest.approx(6 / math.gamma(4 + a + b), rel=5e-3)


def test_task_casimir():
    assert C.cubes(0.05) == pytest.approx(1 / 120, rel=1e-3)
    assert C.gamma_zeta(-3 + 1e-5) / gamma(-3 + 1e-5) == pytest.approx(1 / 120, rel=1e-4)
    for z in (2.0, 3.5 + 1j):
        assert C.gamma_zeta(z) == pytest.approx(
            gamma(z) * sum(n ** (-z) for n in range(1, 200_001)), rel=1e-4
        )
    assert C.gamma_zeta(3) == pytest.approx(2 * zeta(3))
    assert C.gamma_zeta(-1 + 1e-5) / gamma(-1 + 1e-5) == pytest.approx(-1 / 12, rel=1e-4)
    assert C.casimir_pressure(1e-6) == pytest.approx(1.30e-3, rel=1e-2)
    assert C.casimir_pressure(1e-7) == pytest.approx(13, rel=1e-2)


def test_exercises():
    assert gamma(-0.5) == pytest.approx(-2 * math.sqrt(math.pi))
    t = np.linspace(0, 1, 2001)
    assert C.fractional(t, t[1], -0.5)[-1] == pytest.approx(2 / math.sqrt(math.pi))
    f = lambda z: sum(z**n / n for n in range(1, 400))  # noqa: E731
    assert f(-0.9) == pytest.approx(-math.log(1.9))
    c = C.recentre(np.array([0] + [1 / n for n in range(1, 300)]), -0.5)
    ratio = c[20] / c[21]
    assert ratio == pytest.approx(1.5, rel=0.06)
