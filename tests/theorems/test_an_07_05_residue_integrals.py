"""§VII.5 Шварца (с. 427–455): теореми 32–37 і наслідки проти чисельного інтегрування; задачі."""

import math

import numpy as np
import pytest
from hypothesis import given, settings
from hypothesis import strategies as st
from scipy.integrate import quad
from scipy.special import gamma

from mathkit.core import contours as C


def test_example_1_trigonometric():
    for a in (1.2, 2.0, -1.5, 0.3 + 0.8j):
        t = np.linspace(0, 2 * np.pi, 400, endpoint=False)
        value = np.mean(1 / (a + np.cos(t))) * 2 * np.pi
        roots = np.roots([1, 2 * a, 1])
        inner = roots[np.abs(roots) < 1][0]
        assert value == pytest.approx(2 * np.pi / (inner + a))
        assert (inner + a) ** 2 == pytest.approx(a * a - 1)


def test_thm32_principal_values():
    assert C.line_integral([1], [1, 0, 1]) == pytest.approx(np.pi)
    assert C.line_integral([1], [1, 0, 0, 0, 1]) == pytest.approx(np.pi / math.sqrt(2))
    for a, v in ((2 + 1j, 1j * np.pi), (0.5, 0), (-1 - 2j, -1j * np.pi)):
        assert C.line_integral([1], [1, -a]) == pytest.approx(v)
    # дійсний полюс: v.p. ∫ dx/((x−1)(x²+1)) проти quad з вагою Коші
    pv = quad(lambda x: 1 / (x * x + 1), -50, 50, weight="cauchy", wvar=1, limit=400)[0]
    assert C.line_integral([1], np.polymul([1, -1], [1, 0, 1])).real == pytest.approx(pv, abs=1e-3)


@settings(max_examples=25, deadline=None)
@given(st.floats(-2, 2), st.floats(0.3, 2), st.floats(-2, 2), st.floats(0.3, 2), st.booleans())
def test_thm33_convolution(a, h, b, k, same):
    p, q = complex(a, h), complex(b, k if same else -k)
    for x in (-1.3, 0.4, 2.0):
        den = np.polymul([1, -p], [-1, x - q])
        expect = 2j * np.pi / (x - p - q) if same else 0
        roots = np.roots(den)
        if abs(roots[0] - roots[1]) > 1e-3:
            assert C.line_integral([1], den) == pytest.approx(expect, abs=1e-6)


def test_cauchy_laws_add_their_widths():
    x = np.linspace(-400, 400, 80001)
    f, g = (w / np.pi / (x**2 + w**2) for w in (0.7, 1.1))
    for s in (0.0, 1.5):
        inner = np.interp(s - x, x, g)
        assert np.trapezoid(f * inner, x) == pytest.approx(1.8 / np.pi / (s * s + 1.8**2), rel=1e-3)


def test_thm34_exponential_factor():
    for s in (-2.0, -0.5, 0.5, 3.0):
        assert C.line_integral([1], [1, 0, 1], s) == pytest.approx(np.pi * math.exp(-abs(s)))
    assert C.line_integral([1], [1, 0], 1.0) == pytest.approx(1j * np.pi)
    assert C.line_integral([1], [1, 0], -1.0) == pytest.approx(-1j * np.pi)
    assert C.line_integral([1], [1, 0]) == 0


def test_thm35_36_half_line():
    for z in (0.2, 0.5, 0.9, 0.4 + 0.3j):
        assert C.half_line_integral([1], [1, 1], z - 1) == pytest.approx(np.pi / np.sin(np.pi * z))
        assert gamma(z) * gamma(1 - z) == pytest.approx(np.pi / np.sin(np.pi * z))
    q = np.polymul([1, 1], [1, 2, 5])
    for a in (0, 1, 0.5, -0.5):
        direct = quad(lambda t, a=a: 2 * t * t ** (2 * a) / np.polyval(q, t * t), 0, np.inf)[0]
        assert C.half_line_integral([1], q, a) == pytest.approx(direct, rel=1e-6)


def test_sign_in_60():
    # R = 1/(1+x)², α = 0: ∫ ln x/(1+x)² dx = 0; лишки в −1: (ln z)' = −1, (ln² z)' = −2iπ
    one, two = -1, -2j * np.pi
    assert -two / 2 + 1j * np.pi * one == 0  # з плюсом — правильно
    assert -two / 2 - 1j * np.pi * one == 2j * np.pi  # як надруковано — ні
    assert quad(lambda t: t / np.cosh(t / 2) ** 2, -40, 40)[0] == pytest.approx(0, abs=1e-9)


def test_thm37_euler_integrals():
    for a in (0.3, 0.5, 0.8):
        for theta in (0.0, 0.7, 1.3):
            u = np.exp(1j * theta)

            def f(t, part, a=a, u=u):
                return getattr(np.exp(-(t ** (1 / a)) * u) * u**a / a, part)

            top = (40 / np.cos(theta)) ** a
            value = sum(
                c * quad(f, 0, top, args=(p,), limit=400)[0] for c, p in ((1, "real"), (1j, "imag"))
            )
            assert value == pytest.approx(gamma(a), abs=1e-6)
    # друга формула (75) при −1 < α < 0
    a = -0.5
    head = quad(lambda r: r ** (a - 1) * np.sin(r), 0, 1)[0]
    tail = quad(lambda r: r ** (a - 1), 1, np.inf, weight="sin", wvar=1)[0]
    assert head + tail == pytest.approx(gamma(a) * np.sin(a * np.pi / 2), abs=1e-6)


def test_orbit_mean_flux():
    for e in (0.0, 0.2, 0.93):
        r = np.linalg.norm(C.orbit(e, 4000), axis=1)
        assert np.mean(1 / r**2) == pytest.approx(1 / math.sqrt(1 - e * e), rel=1e-6)


# ── Задачі ──────────────────────────────────────────────────────────────────────────────────


def test_task_train():
    x = np.linspace(-6, 6, 25)
    for c in (0.0, 0.5, 0.9):
        a, b = math.sqrt((1 + c * c) / 2), math.sqrt((1 - c * c) / 2)
        s = np.abs(x)
        expect = np.exp(-b * s) * (np.cos(a * s) + b / a * np.sin(a * s)) / (4 * b)
        assert np.allclose(C.deflection(x, c), expect)
    # рівняння: різницева схема з тертям
    c, d, h = 1.2, 0.3, 0.02
    s = np.array([1.0, 2.0, -1.5])
    w = {k: C.deflection(s + k * h, c, d) for k in range(-2, 3)}
    four = (w[2] - 4 * w[1] + 6 * w[0] - 4 * w[-1] + w[-2]) / h**4
    two, one = (w[1] - 2 * w[0] + w[-1]) / h**2, (w[1] - w[-1]) / (2 * h)
    assert np.allclose(four + 2 * c * c * two - 2 * d * c * one + w[0], 0, atol=1e-3)
    # понад критичною: попереду коротка хвиля, позаду довга
    k = C.beam_poles(1.2, 1e-6)
    ahead, behind = np.abs(k[k.imag > 0].real), np.abs(k[k.imag < 0].real)
    assert np.allclose(ahead, math.sqrt(1.44 + math.sqrt(1.44**2 - 1)), atol=1e-4)
    assert np.allclose(behind, 1 / ahead, atol=1e-4)


def test_task_hill():
    r, h = 0.4, np.array([0.05, 0.3, 0.79])
    times = C.descent_time(lambda y: np.sqrt(2 * r / y), h)
    assert np.allclose(times, np.pi * math.sqrt(r / 9.81))
    # пряма гірка під кутом 30°: T = 2√(2h/g)
    line = C.descent_time(lambda y: 2 + 0 * y, h)
    assert np.allclose(line, 2 * np.sqrt(2 * h / 9.81))
    assert np.allclose(C.arc_from_times(lambda y: 2 * np.sqrt(2 * y / 9.81), h), 2 * h)
    assert np.allclose(C.arc_from_times(lambda y: 1 + 0 * y, h), np.sqrt(8 * 9.81 / np.pi**2 * h))
    assert C.half_line_integral([1], [1, 1], -0.5) == pytest.approx(np.pi)


def test_task_yukawa():
    r = np.array([0.2, 1.0, 3.0])
    assert np.allclose(C.exchange(r, 1.7), np.exp(-1.7 * r) / (4 * np.pi * r))
    # поза джерелом (rV)'' = m² rV
    h, m = 1e-3, 1.3
    u = [(r + k * h) * C.exchange(r + k * h, m) for k in (-1, 0, 1)]
    assert np.allclose((u[0] - 2 * u[1] + u[2]) / h**2, m * m * u[1], rtol=1e-3)
    assert 197.327 / 139.57 == pytest.approx(1.414, abs=1e-3)


def test_task_fireflies():
    width, n = 0.5, 4001
    w = C.cauchy_sample(n, width)
    start = np.linspace(-0.9, 0.9, n)[np.random.default_rng(1).permutation(n)]
    # без зв'язку злагодженість спадає як e^{−γt}
    free = np.abs(np.exp(1j * (np.zeros(n) + w * 2.0)).mean())
    assert free == pytest.approx(math.exp(-width * 2), abs=5e-3)
    for k in (0.6, 1.6, 3.0):
        path = C.kuramoto(start, w, lambda t, k=k: k, 0.05, 900)
        r = np.abs(np.exp(1j * path[-200:]).mean(1)).mean()
        assert r == pytest.approx(float(C.order_steady(k, width)), abs=0.03)
    small = C.order_reduced(0.3, lambda t: 3.0, width, 0.05, 400)
    assert small[-1] == pytest.approx(math.sqrt(2 / 3), abs=1e-6)
