"""Шабат, ч. 1, §12: відповідність меж, принцип симетрії, sn і модулярна функція, теорема Пікара;
опір пластинки, кут доріжки, світ у квадраті, шестірні."""

import math
from itertools import pairwise

import numpy as np
import pytest
from hypothesis import assume, given, settings
from hypothesis import strategies as st
from scipy.special import ellipk

from mathkit.core import boundary_maps as B

upper = st.builds(complex, st.floats(-5, 5), st.floats(0.01, 5))
moduli = st.floats(0.05, 0.95)


# ── П. 39 ───────────────────────────────────────────────────────────────────────────────────


def test_homeomorphism_without_boundary_values():
    r, s = np.linspace(0, 0.99, 100), np.linspace(0, 0.99, 100) + 1e-3
    assert (np.abs(B.twist(s, 0)) > np.abs(B.twist(r, 0))).all()
    r = 1 - 1 / (
        np.pi * np.arange(100, 110)
    )  # на цих радіусах точка щоразу перестрибує на протилежний бік
    w = B.twist(r, 0.0)
    assert np.abs(np.diff(w)).min() > 1.9


@given(moduli)
def test_vertices_of_the_rectangle(k):
    a, b = ellipk(k * k), ellipk(1 - k * k)
    assert B.elliptic_integral(np.array([1, 1 / k, -1, -1 / k]), k) == pytest.approx(
        np.array([a, a + 1j * b, -a, -a + 1j * b]), abs=1e-6
    )
    x = np.linspace(1.0001, 1 / k - 1e-4 * (1 / k - 1), 20)
    side = B.elliptic_integral(x, k)
    assert np.allclose(side.real, a, atol=1e-6) and (np.diff(side.imag) > 0).all()
    far = B.elliptic_integral(np.linspace(1.01 / k, 60 / k, 20), k)
    assert np.allclose(far.imag, b, atol=1e-6) and (np.diff(far.real) < 0).all()


@given(upper, moduli)
def test_sn_inverts_the_integral(z, k):
    w = B.elliptic_integral(z, k)
    assert abs(w.real) < ellipk(k * k) + 1e-9 and 0 < w.imag < ellipk(1 - k * k) + 1e-9
    assert B.jacobi(w, k * k)[0] == pytest.approx(z, abs=1e-7, rel=1e-7)


def test_compact_image_is_needed():
    """z³ взаємно однозначна на межі півплощини, але не всередині."""
    a, b = np.exp(0.2j * np.pi), np.exp(0.2j * np.pi + 2j * np.pi / 3)
    assert a.imag > 0 and b.imag > 0 and abs(a**3 - b**3) < 1e-12


# ── П. 40 ───────────────────────────────────────────────────────────────────────────────────


@given(upper, moduli)
def test_symmetry_principle_for_sn(z, k):
    a, b = ellipk(k * k), ellipk(1 - k * k)
    sn = lambda q: B.jacobi(q, k * k)[0]  # noqa: E731
    w = B.elliptic_integral(z, k)
    assume(abs(w - 1j * b) > 0.05)
    value = sn(w)
    for mirror in (2 * a - w.conjugate(), w.conjugate(), 2j * b + w.conjugate()):
        assert sn(mirror) == pytest.approx(np.conj(value), rel=1e-6, abs=1e-6)
    for period in (4 * a, 2j * b):
        assert sn(w + period) == pytest.approx(value, rel=1e-6, abs=1e-6)


def test_cross():
    root = math.sqrt(2)
    w = np.exp(1j * np.linspace(0, 2 * np.pi, 101))
    z = np.sqrt((root / 2 * (w + 1 / w)) ** 2 - 1 + 0j)
    assert (np.minimum(np.abs(z.real), np.abs(z.imag)) < 1e-7).all()  # коло переходить у хрест
    assert np.abs(z).max() <= 1 + 1e-12


def test_reflection_in_an_ellipse():
    rho = 1.75
    j = lambda q: (q + 1 / q) / 2  # noqa: E731
    schwarz = lambda q: j(rho**2 / q)  # noqa: E731  # S(z) при z = j(q)
    q = rho * np.exp(1j * np.linspace(0, 6, 50))
    assert np.allclose(np.conj(schwarz(q)), j(q))  # на еліпсі відбиття нічого не рухає
    inner = 1.3 * np.exp(1j * np.linspace(0, 6, 50))
    a, b = (rho + 1 / rho) / 2, (rho - 1 / rho) / 2
    out = np.conj(schwarz(inner))
    assert ((out.real / a) ** 2 + (out.imag / b) ** 2 > 1).all()


# ── П. 41 ───────────────────────────────────────────────────────────────────────────────────


@settings(deadline=None)
@given(st.floats(-3, 3), st.floats(0.05, 3))
def test_modular_function(x, y):
    t = complex(x, y)
    w = B.modular(t)[0]
    assume(1e-6 < abs(w) < 1e6 and abs(w - 1) > 1e-6)
    assert B.modular(t + 2)[0] == pytest.approx(w, rel=1e-6)
    assert B.modular(t / (2 * t + 1))[0] == pytest.approx(w, rel=1e-6)
    assert B.modular(-1 / t)[0] == pytest.approx(1 - w, rel=1e-6, abs=1e-6)
    assert B.modular(-t.conjugate())[0] == pytest.approx(np.conj(w), rel=1e-6)  # симетрія


@given(st.builds(complex, st.floats(-20, 20), st.floats(-20, 20)))
def test_modular_inverse_is_defined_off_three_points(w):
    assume(min(abs(w), abs(w - 1)) > 1e-3 and not (w.imag == 0 and not 0 < w.real < 1))
    t = B.modular_inverse(w)
    assert t.imag > 0
    assert B.modular(t)[0] == pytest.approx(w, rel=1e-6)


def test_triangle_goes_to_half_plane():
    rng = np.random.default_rng(0)
    t = rng.uniform(0, 1, 400) + 1j * rng.uniform(0, 2, 400)
    t = t[np.abs(t - 0.5) > 0.5]
    sign = np.sign(B.modular(t).imag)
    assert (sign == sign[0]).all()
    z = np.array([np.exp(2j * np.pi / 3), np.exp(-2j * np.pi / 3), 0])
    assert B.cayley(z) == pytest.approx(np.array([0, 1, 0.5 + math.sqrt(3) / 2 * 1j]), abs=1e-12)


def test_picard_exceptional_values():
    z = np.log(np.array([3, -2 + 1j, 1e-9])).astype(complex)
    assert np.allclose(np.exp(z), [3, -2 + 1j, 1e-9])  # усе, крім нуля
    w = np.array([0.5, 7 - 2j, 0.99j])
    assert np.allclose(np.tan(np.arctan(w)), w)  # усе, крім ±i


# ── Задачі ──────────────────────────────────────────────────────────────────────────────────


def _plate(n, hole=0.0):
    x, y = np.meshgrid(np.linspace(-1.35, 1.35, n), np.linspace(-1.35, 1.35, n))
    t = np.arctan2(y, x)
    r = np.hypot(x, y)
    return x, y, (r < 0.95 + 0.2 * np.cos(3 * t + 0.6) + 0.12 * np.sin(5 * t)) & (r > hole)


def _two_measurements(n, hole=0.0):
    x, y, mask = _plate(n, hole)
    s = B.Sheet(mask)
    ids = []
    for t in (0.3, 1.7, 3.4, 4.9):
        ray = mask & (np.abs(np.angle((x + 1j * y) * np.exp(-1j * t))) < 0.02)
        i, j = np.nonzero(ray)
        k = np.hypot(x[i, j], y[i, j]).argmax()
        ids.append(np.array([s.index[i[k], j[k]]]))
    a, b, c, d = ids
    u, v = s.potential(a, b), s.potential(b, c)
    return (u[d] - u[c])[0], (v[a] - v[d])[0]


def test_task_plate():
    first, second = _two_measurements(220)
    assert first != pytest.approx(second, rel=0.2)
    assert B.sheet_resistance(first, second) == pytest.approx(1, abs=0.015)
    with_hole = B.sheet_resistance(*_two_measurements(220, 0.45))
    assert abs(with_hole - 1) > 0.05  # з діркою формула хибна
    assert B.sheet_resistance(2, 2) == pytest.approx(2 * math.pi / math.log(2))


@given(st.lists(st.floats(0, 6.28), min_size=4, max_size=4))
def test_task_plate_identity(angles):
    angles = sorted(angles)
    gaps = np.diff([*angles, angles[0] + 2 * math.pi])
    assume(min(gaps) > 0.05)
    first, second = B.disc_resistance(*np.exp(1j * np.array(angles)))
    assert math.exp(-math.pi * first) + math.exp(-math.pi * second) == pytest.approx(1)
    assert B.sheet_resistance(first, second) == pytest.approx(1)


def test_task_corner():
    assert B.CORNER == pytest.approx(0.5587, abs=1e-4)
    errors = [abs(B.corner_squares(w, 3) - B.CORNER) for w in (8, 16, 32)]
    assert errors[0] > 2 * errors[1] > 4 * errors[2] and errors[2] < 0.004
    x = lambda s: 2 / math.pi * (math.atanh(s) + math.atan(s))  # noqa: E731
    v = lambda s: math.log((1 + s * s) / (1 - s * s)) / math.pi  # noqa: E731
    assert 2 * (v(1 - 1e-9) - x(1 - 1e-9) + 1) == pytest.approx(B.CORNER, abs=1e-6)
    assert 180 + 12 * 1 == 192 and 180 + 12 * B.CORNER == pytest.approx(186.7, abs=0.01)


@given(st.floats(-0.92, 0.92), st.floats(-0.92, 0.92))
def test_task_world(x, y):
    assume(abs(x) + abs(y) > 1e-3)
    w = complex(x, y)
    f = B.square_to_sphere
    z = f(w)
    assert abs(z) < 1 and B.disc_to_square(z) == pytest.approx(w, abs=1e-9)
    side = B.SIDE
    assert f(side - w.conjugate()) == pytest.approx(
        1 / np.conj(z), rel=1e-6
    )  # симетрія через екватор
    assert f(w + 2 * side) == pytest.approx(f(w + 2j * side), rel=1e-6)
    assert f(w + 2 * side) == pytest.approx(z, rel=1e-6, abs=1e-9)
    lat, lon = B.places(z)
    assert B.stereographic(lat, lon) == pytest.approx(z, abs=1e-12)


def test_task_world_scale():
    scale = lambda z: (1 + abs(z) ** 2) / (2 * abs(np.sqrt(1 + z**4 + 0j)))  # noqa: E731
    assert scale(0) == 0.5 and scale(1) == pytest.approx(1 / math.sqrt(2))
    assert scale(0.999 * np.exp(0.25j * np.pi)) > 10
    kyiv = B.stereographic(50.45, 30.5 + 65)
    assert scale(kyiv) == pytest.approx(0.58, abs=0.03)


def test_task_gears():
    month = 29.530588853
    walk = B.farey_walk(month - 29, 14)
    assert {(1, 2), (8, 15), (9, 17), (26, 49)} <= set(walk)
    years = lambda r: month / abs(r - month) / 365.25  # noqa: E731
    assert years(59 / 2) == pytest.approx(2.64, abs=0.01) and years(945 / 32) == pytest.approx(
        122.3, abs=0.1
    )
    assert years(1447 / 49) > 3000 and all(1447 % q for q in range(2, 39))  # 1447 просте
    _, (a, b, c, d) = B.gear_train(month, 12, 120)
    assert (a, b, c, d) == (98, 113, 15, 25) and years(a * b / (c * d)) == pytest.approx(
        1039, abs=1
    )
    near = sorted(set(walk[:8]), key=lambda q: q[0] / q[1])
    assert all(r * q - p * s == 1 for (p, q), (r, s) in pairwise(near))


# ── Вправи автора ───────────────────────────────────────────────────────────────────────────


def _blaschke(z, zeros):
    out = np.ones_like(z)
    for a in zeros:
        out = out * (z - a) / (1 - np.conj(a) * z)
    return out


def test_author_problems():
    rng = np.random.default_rng(1)
    t = 2 * np.pi * np.arange(4000) / 4000
    z = np.exp(1j * t)
    # 1: зважений принцип аргументу
    zeros, poles = np.array([0.3, -0.5j]), np.array([0.2 + 0.6j])
    ratio = sum(1 / (z - a) for a in zeros) - sum(1 / (z - b) for b in poles)
    assert (np.exp(z) * ratio * z).mean() == pytest.approx(
        np.exp(zeros).sum() - np.exp(poles).sum()
    )
    # 3: образ доповнення лежить в образі компакта, але не навпаки
    f = lambda q: np.where(np.abs(q) <= 1, np.conj(q), 1 / np.where(q == 0, 1, q))  # noqa: E731
    assert np.abs(f(1.5 * z)).max() < 1 and np.abs(f(z)).min() == pytest.approx(1)
    # 4: формула Стірлінга з точки галуження
    n = 400
    assert math.lgamma(n + 1) == pytest.approx(
        0.5 * math.log(2 * math.pi * n) + n * (math.log(n) - 1), abs=1e-3
    )
    w = 0.3
    q = sum(k ** (k - 1) / math.factorial(k) * w**k for k in range(1, 100))
    assert q * math.exp(-q) == pytest.approx(w)
    # 6: межа смуги й середина
    x = np.linspace(-3, 3, 50)
    assert np.allclose(np.abs(np.exp(np.exp(x + 0.5j * np.pi))), 1) and np.exp(np.exp(3)) > 1e8
    # 7: |f(z) − 1| ≤ M|z| при |z| ≤ 1/M
    m = 3.0
    g = lambda q: m * (q * np.exp(1j) + 1 / m) / (1 + q * np.exp(1j) / m)  # noqa: E731
    for r in np.linspace(0.01, 1 / m, 10):
        assert abs(g(0) - 1) < 1e-12 and np.abs(g(r * z) - 1).max() <= m * r + 1e-9
    # 12: аргумент на колі монотонний
    a = 0.9 * np.sqrt(rng.uniform(size=4)) * np.exp(2j * np.pi * rng.uniform(size=4))
    assert (np.diff(np.unwrap(np.angle(_blaschke(z, a)))) > 0).all()
    # 13: степінь (1−r)/(1+r)
    c = 5.0
    h = lambda q: np.exp(-c * (1 + q) / (1 - q))  # noqa: E731
    for r in (0.2, 0.7):
        assert np.abs(h(r * z)).max() <= math.exp(-c) ** ((1 - r) / (1 + r)) + 1e-12
    # 16: кільце на еліпс, круг на кільце
    ring = np.exp(1j * t[None]) * np.linspace(0.5, 2, 9)[:, None]
    e = ring + 1 / ring
    assert ((e.real / 2.5) ** 2 + (e.imag / 1.5) ** 2 <= 1 + 1e-12).all()
