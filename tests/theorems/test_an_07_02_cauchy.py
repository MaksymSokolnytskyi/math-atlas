"""Гл. VII §2 Шварца (с. 332–343): замкненість f dz, первісна, логарифм, формула Коші; задачі."""

import math
from itertools import pairwise

import numpy as np
import pytest
from hypothesis import given, settings
from hypothesis import strategies as st

from mathkit.core import cauchy as C

TAU = 2 * np.pi
small = st.floats(-1, 1, allow_nan=False)


def blob(n=721, a=0.18, b=0.1, shift=0.0):
    t = np.linspace(0, TAU, n)
    return shift + np.exp(1j * t) * (1 + a * np.cos(2 * t + 0.6) + b * np.sin(3 * t))


@settings(max_examples=25, deadline=None)
@given(st.lists(st.tuples(small, small), min_size=1, max_size=5), small, small)
def test_thm6_polynomials(coeffs, a, b):
    c = [complex(*q) for q in coeffs]
    p = blob(a=0.2 * a, b=0.2 * b)
    assert abs(C.contour_integral(lambda z: np.polyval(c, z), p)) < 1e-9


def test_thm6_converse():
    """Не голоморфна функція: інтеграл по малому колу ≈ 2i · ∂f/∂z̄ · площа (формула (VII, 2; 1))."""
    r = 1e-3
    p = C.circle(400, 0.3 + 0.2j, r)
    p = np.append(p, p[0])
    value = C.contour_integral(lambda z: z * np.conj(z) ** 2, p)
    dbar = 2 * (0.3 + 0.2j) * (0.3 - 0.2j)
    assert value / (2j * np.pi * r**2) == pytest.approx(dbar, rel=1e-3)


def test_conjugate_gives_area():
    p = blob()
    area = 0.5 * np.sum(p[:-1].real * np.diff(p.imag) - p[:-1].imag * np.diff(p.real))
    assert C.contour_integral(np.conj, p) == pytest.approx(2j * area)


def test_two_pi_i_not_a_boundary():
    for p in (blob(), 3 * blob(), blob()[::-1]):
        sign = 1 if p is not None and (np.diff(np.unwrap(np.angle(p))).sum() > 0) else -1
        assert C.contour_integral(lambda z: 1 / z, p) == pytest.approx(sign * TAU * 1j)
    assert abs(C.contour_integral(lambda z: 1 / z, blob(shift=3))) < 1e-9


def test_thm7_primitive():
    # у крузі первісна 1/(z + 2) — ln(z + 2), незалежно від шляху
    ways = [
        np.linspace(0, 1, 200) * (0.5 + 0.6j),
        np.concatenate([np.linspace(0, -0.8j, 200), np.linspace(-0.8j, 0.5 + 0.6j, 200)]),
    ]
    for w in ways:
        assert C.contour_integral(lambda z: 1 / (z + 2), w) == pytest.approx(
            np.log(2.5 + 0.6j) - np.log(2)
        )


def test_thm8_logarithm():
    t = np.linspace(0, 5 * np.pi, 900)
    path = (0.28 + 0.6 * t / (5 * np.pi)) * np.exp(1j * t)
    values = C.log_along(path)
    assert np.allclose(np.exp(values), path)
    assert values[-1].imag == pytest.approx(5 * np.pi)  # спіральна область: кут росте далі за 2π
    loop = C.log_along(blob(), 0)
    assert loop[-1] == pytest.approx(TAU * 1j)
    assert np.exp(loop[-1] / 2) == pytest.approx(-1)  # квадратний корінь міняє знак


def test_thm9_inside_outside():
    p = blob(2001)

    def f(z):
        return np.exp(z) + z**3

    for a, value in ((0.2 - 0.3j, f(0.2 - 0.3j)), (2 + 1j, 0)):
        got = C.contour_integral(lambda z, a=a: f(z) / (z - a), p) / (TAU * 1j)
        assert got == pytest.approx(value, abs=1e-9)
    twice = np.concatenate([p, p[1:]])  # індекс 2, формула (VII, 2; 14)
    assert C.contour_integral(lambda z: f(z) / (z - 0.1), twice) / (TAU * 1j) == pytest.approx(
        2 * f(0.1)
    )


def test_jump_formula():
    """(VII, 2; 15): f(ζ) = спряження до ζ² на колі; усередині інтеграл 0, зовні −1/z²."""
    n = 4000
    node = C.circle(n)
    f = np.conj(node) ** 2
    z0 = np.exp(0.7j)
    inside, outside = C.cauchy_sum(f, node, np.array([0.99, 1.01]) * z0)
    assert abs(inside) < 1e-9
    assert outside == pytest.approx(-1 / (1.01 * z0) ** 2)
    # а межові значення відрізняються на f(z0)
    assert 0 - (-1 / z0**2) == pytest.approx(np.conj(z0) ** 2)


# ── Вправи ──────────────────────────────────────────────────────────────────────────────────


def test_exercises():
    t = (np.arange(400) + 0.5) / 400 * TAU
    for a in (1.2, 2.0, 5.0):
        assert (1 / (a + np.cos(t))).mean() * TAU == pytest.approx(TAU / math.sqrt(a * a - 1))
    assert (np.exp(0.3 + 0.8 * np.exp(1j * t))).mean() == pytest.approx(np.exp(0.3))
    r = np.linspace(0, 9, 200_001)  # промінь під кутом 45°
    turned = np.trapezoid(np.exp(1j * (r * np.exp(1j * np.pi / 4)) ** 2), r) * np.exp(
        1j * np.pi / 4
    )
    assert turned == pytest.approx(math.sqrt(math.pi / 8) * (1 + 1j))
    assert np.log(1j * (-1 + 0j)) == pytest.approx(np.log(1j) + np.log(-1 + 0j) - TAU * 1j)


# ── Задачі ──────────────────────────────────────────────────────────────────────────────────


def test_task_escher():
    rng = np.random.default_rng(7)
    z = rng.normal(size=3000) + 1j * rng.normal(size=3000)
    for factor in (16.0, 256.0):
        assert (C.picture(z, factor) == C.picture(factor * z, factor)).mean() > 0.999
        x = -abs(z.real)
        assert (C.escher(x + 1e-10j, factor) == C.escher(x - 1e-10j, factor)).mean() > 0.999
        gamma = np.exp(math.log(factor) / C.escher_exponent(factor))
        assert (C.escher(z, factor) == C.escher(gamma * z, factor)).mean() > 0.999
    assert abs(gamma) == pytest.approx(22.58, abs=0.01)
    assert np.degrees(np.angle(gamma)) == pytest.approx(157.6, abs=0.05)
    plain = C.picture(np.exp(0.5 * np.log(x + 1e-10j)), 16) == C.picture(
        np.exp(0.5 * np.log(x - 1e-10j)), 16
    )
    assert plain.mean() < 0.9  # для чужого показника на розрізі видно шов


def test_task_nodes():
    n = 24
    node = C.circle(n)
    for z in (0.3, 0.9j, 0.99, 1.01, 1.4):
        assert C.cauchy_sum(np.ones(n), node, z) == pytest.approx(1 / (1 - z**n))
    p = np.polynomial.Polynomial(np.random.default_rng(1).normal(size=n))
    z = 0.999 * np.exp(1j * np.linspace(0.01, 6, 50))
    assert np.allclose(C.barycentric(p(node), node, z), p(z))
    assert abs(C.cauchy_sum(p(node), node, z) - p(z)).max() > 1
    d = 1 - 10 ** (-6 / n)
    assert d == pytest.approx(0.44, abs=0.005)


def test_task_causality():
    par = ([1.0, 0.8], [2.0, 5.0], [0.3, 0.5])
    w = np.arange(1, 8001) * 0.005
    chi = C.oscillators(w, *par)
    assert abs(C.dispersion(w, chi.imag) - chi.real)[:6000].max() < 1e-4
    t = np.linspace(0, 150, 300_001)
    for x in (0.5, 2.0, 3.3):
        got = np.trapezoid(C.response(t, 1, 2, 0.3) * np.exp(1j * x * t), t)
        assert got == pytest.approx(complex(C.oscillators(x, [1], [2], [0.3])), abs=1e-5)
    static = 2 / np.pi * np.sum(chi.imag / w) * 0.005
    assert static == pytest.approx(1 / 4 + 0.8 / 25, abs=2e-3)
    # формула у верхній півплощині — без головного значення
    x = np.linspace(-400, 400, 1_600_001)
    z = 1.7 + 0.4j
    im = C.oscillators(x, *par).imag
    assert np.trapezoid(im / (x - z), x) / np.pi == pytest.approx(
        complex(C.oscillators(z, *par)), abs=1e-4
    )


def test_task_wall():
    def exact(depth, t):
        return math.erfc(depth / (2 * math.sqrt(t)))

    for depth, t in ((1.0, 0.5), (0.3, 2.0), (2.0, 1.0)):
        got = C.invert_parabola(lambda s, d=depth: C.heated_wall(s, d), t, 12)
        assert got == pytest.approx(exact(depth, t), abs=1e-9)
    errors = [
        abs(C.invert_parabola(lambda s: C.heated_wall(s, 1.0), 0.5, n) - exact(1, 0.5))
        for n in (4, 6, 8, 10)
    ]
    assert all(b < a / 8 for a, b in pairwise(errors))
    assert abs(C.invert_line(lambda s: C.heated_wall(s, 1.0), 0.5, 100) - exact(1, 0.5)) > 1e-3
    half = 0.476936 * 2 * math.sqrt(5e-7 * 30 * 86400)
    assert half == pytest.approx(1.086, abs=0.002)
    assert math.erfc(0.476936) == pytest.approx(0.5, abs=1e-5)
