"""Шабат, ч. 1, §1: сфера Рімана, сферична метрика, відстань між замкненими множинами, шляхи й області; задачі."""

import math

import numpy as np
import pytest
from hypothesis import given, settings
from hypothesis import strategies as st

from mathkit.core import riemann_sphere as R
from mathkit.core.bounded_variation import path_length
from mathkit.core.cardinality import cantor_function

part = st.floats(-50, 50)
points = st.builds(complex, part, part)
spots = st.one_of(points, st.just(R.INF))


@given(points, points)
def test_product_is_dot_and_cross(z, w):
    p = z.conjugate() * w  # (5) для пари (z̄, w): скалярний і векторний добутки
    assert p.real == pytest.approx(z.real * w.real + z.imag * w.imag, abs=1e-9)
    assert p.imag == pytest.approx(z.real * w.imag - w.real * z.imag, abs=1e-9)


@given(points)
def test_stereographic_projection(z):
    a, b, c = R.to_sphere(z)
    assert a * a + b * b + c * c == pytest.approx(c, abs=1e-12)  # (13)
    assert complex(R.from_sphere(R.to_sphere(z))) == pytest.approx(z, rel=1e-6, abs=1e-9)  # (15)
    t = 1 / (1 + abs(z) ** 2)  # точка променя Nz
    assert np.allclose([a, b, c], [t * z.real, t * z.imag, 1 - t], atol=1e-12)


@given(spots, spots, spots)
def test_spherical_metric(z, w, v):
    d = float(R.chordal(z, w))
    assert d == pytest.approx(math.dist(R.to_sphere(z), R.to_sphere(w)), abs=1e-7)  # (17), (18)
    assert d <= 1 + 1e-12
    assert d == pytest.approx(float(R.chordal(w, z)))
    assert d <= R.chordal(z, v) + R.chordal(v, w) + 1e-12


@given(points, points, st.floats(0.1, 80))
def test_metrics_equivalent_on_disks(z, w, r):
    if max(abs(z), abs(w)) <= r:
        d = float(R.chordal(z, w))
        assert abs(z - w) / (1 + r * r) <= d * (1 + 1e-12) + 1e-15  # (20)
        assert d <= abs(z - w) * (1 + 1e-12)


@given(points.filter(lambda z: abs(z) > 1e-3), points.filter(lambda z: abs(z) > 1e-3))
def test_inversion_is_isometry(z, w):
    assert float(R.chordal(1 / z, 1 / w)) == pytest.approx(float(R.chordal(z, w)), abs=1e-9)
    assert float(R.chordal(1 / z, 0)) == pytest.approx(float(R.chordal(z, R.INF)), abs=1e-9)


@settings(max_examples=60)
@given(
    st.one_of(st.builds(complex, st.floats(-5, 5), st.floats(-5, 5)), st.just(R.INF)),
    st.floats(0.05, 0.95),
)
def test_balls_on_the_plane(a, eps):
    kind, c, r = R.chordal_ball(a, eps)
    z = np.linspace(-9, 9, 61) + 1j * np.linspace(-9, 9, 61)[:, None]
    d = R.chordal(z, a)
    clear = np.abs(d - eps) > 1e-6
    if kind == "half":
        inside = (z * np.conj(c)).real > r
    else:
        inside = (np.abs(z - c) < r) == (kind == "disk")
    assert np.array_equal((d < eps)[clear], inside[clear])


def test_half_plane_ball():
    kind, way, shift = R.chordal_ball(1 + 0j, math.sqrt(0.5))
    assert (kind, way, shift) == ("half", 1, 0)  # куля з центром 1 — права півплощина


def test_closed_sets_need_the_closed_plane():
    x = np.geomspace(1, 1e6, 200)
    assert np.min(np.abs((x + 1j / x) - x)) < 1e-5  # xy = 1 і дійсна вісь у ℂ
    assert float(R.chordal(x[-1] + 1j / x[-1], R.INF)) < 1e-5  # спільна гранична точка ∞
    # замкнені в ℂ̄: круг |z| ≤ 1 і {|z| ≥ 2} ∪ {∞}; мінімум на межах
    t = np.exp(1j * np.linspace(0, 2 * np.pi, 400))
    d = R.chordal(t[:, None], 2 * t[None, :]).min()
    assert d == pytest.approx(1 / math.sqrt(10), abs=1e-6)


def test_lengths():
    def rose(t):
        return np.array([math.cos(2 * t) * math.cos(t), math.cos(2 * t) * math.sin(t)])

    t = np.linspace(0, 2 * np.pi, 20001)
    whole = np.trapezoid(np.sqrt(1 + 3 * np.sin(2 * t) ** 2), t)
    assert path_length(rose, 0, 2 * np.pi) == pytest.approx(whole, abs=1e-4)
    cusp = path_length(lambda t: np.array([t**3, t**2]), -1, 1)
    assert cusp == pytest.approx(2 * (13**1.5 - 8) / 27, abs=1e-5)


def test_oscillation_is_not_rectifiable():
    # с. 23: вершини t_k = 1/(π(k + 1/2)) дають гармонічний ряд
    def z(k):
        t = 1 / (np.pi * (k + 0.5))
        return t + 1j * t * np.sin(1 / t)

    k = np.arange(1, 200_001)
    steps = np.abs(np.diff(z(k)))
    assert (steps >= 2 / (np.pi * (k[:-1] + 1.5))).all()
    assert steps[:100_000].sum() > steps[:10_000].sum() + 1.4


def test_cantor_path():
    # похідна 1 майже всюди, інтеграл 1, а довжина 2: ламані з вузлами k/3ⁿ
    lengths = [
        path_length(lambda t: np.array([t, cantor_function(t)]), 0, 1, n=3**k + 1)
        for k in (3, 5, 7)
    ]
    assert lengths == sorted(lengths)
    assert 1.9 < lengths[-1] < 2


def test_cusp_is_not_piecewise_smooth_as_given():
    def speed(t):
        return abs(complex(3 * t * t, 2 * t))

    assert speed(0) == 0
    # інша параметризація тієї самої дуги, t = √s: x = s^{3/2}, y = s, |z'| = √(1 + 9s/4) ≥ 1
    s = np.linspace(1e-9, 1, 50)
    z = np.sqrt(s) ** 2 * (np.sqrt(s) + 1j)
    assert np.allclose(z, s**1.5 + 1j * s)
    assert (np.hypot(1.5 * np.sqrt(s), 1) >= 1).all()


def test_connectivity():
    # рис. 4: б) дотичні кола; в) чотири компоненти; г) квадрат із n відрізками
    y, x = np.mgrid[-1.05:1.05:421j, -1.05:1.05:421j]
    z = x + 1j * y
    assert R.connectivity((np.abs(z) < 1) & (np.abs(z - 0.45) > 0.56)) == 1
    disk = np.abs(z) < 1
    slit = (np.abs(x) < 0.004) & (y > 0.35)
    hole = np.abs(z + 0.35j) <= 0.38
    dots = (np.abs(z - 0.5 - 0.35j) < 0.006) | (np.abs(z + 0.5 - 0.35j) < 0.006)
    assert R.connectivity(disk & ~slit & ~hole & ~dots) == 4
    square = np.ones((300, 1025), dtype=bool)
    for n in range(1, 8):
        square[100:200, 1024 // 2**n] = False
    assert R.connectivity(square) == 1 + 7


def test_compactly_inside():
    # с. 25: смуга |y| ≤ 1/2 доходить до ∞, а ∞ не належить смузі |y| < 1
    x = np.array([1e2, 1e4, 1e6])
    assert (R.chordal(x + 0.5j, R.INF) < 1.1 / x).all()


def test_task_sky():
    a, b = (
        R.on_plate(math.radians(20), math.radians(100), 8),
        R.on_plate(math.radians(60), math.radians(150), 8),
    )
    assert np.allclose([*a, *b], [-0.490, 2.778, -8.0, 4.619], atol=1e-3)
    angle = math.degrees(R.sky_angle(a, b, 8))
    assert angle == pytest.approx(48.68, abs=0.01)
    c = math.cos(math.radians(20)) * math.cos(math.radians(60))
    s = math.sin(math.radians(20)) * math.sin(math.radians(60)) * math.cos(math.radians(50))
    assert angle == pytest.approx(math.degrees(math.acos(c + s)))  # сферична теорема косинусів
    assert math.degrees(math.dist(a, b) / 8) == pytest.approx(55.4, abs=0.1)


def test_task_dateline():
    names = ("Наді", "Апіа", "Нукуалофа", "Нумеа", "Окленд")
    lat = (-17.755, -13.830, -21.241, -22.015, -37.008)
    lon = (177.443, -172.008, -175.150, 166.213, 174.792)
    q = R.place(lat, lon)
    chord = np.linalg.norm(q - q[0], axis=1)
    km = dict(zip(names, R.ground(chord), strict=True))
    assert {k: round(float(v), -1) for k, v in km.items()} == {
        "Наді": 0,
        "Апіа": 1210,
        "Нукуалофа": 870,
        "Нумеа": 1270,
        "Окленд": 2160,
    }
    assert R.reach(1300) == pytest.approx(0.1018, abs=1e-4)
    assert {n for n, c in zip(names, chord, strict=True) if c < R.reach(1300)} == {
        "Наді",
        "Апіа",
        "Нукуалофа",
        "Нумеа",
    }


def test_task_track():
    assert R.best_step(40, 1) == pytest.approx(14.0, abs=0.01)
    assert R.track_ratio(3, 40, 1) == pytest.approx(1.12, abs=0.005)
    assert R.track_ratio(14, 40, 1) == pytest.approx(1, abs=1e-3)
    assert R.track_ratio(50, 40, 1) == pytest.approx(0.936, abs=2e-3)
    for d in (5, 10, 14, 20, 30):
        assert R.track_ratio(d, 40, 1) == pytest.approx(float(R.track_theory(d, 40, 1)), abs=2e-3)


@settings(max_examples=25, deadline=None)
@given(st.integers(0, 10**6))
def test_task_maze(seed):
    tree, ringed = R.labyrinth(11, seed), R.labyrinth(11, seed, 3)
    assert R.wall_pieces(tree) == 1
    odd = {(i, j) for i in range(1, 22, 2) for j in range(1, 22, 2)}
    assert odd <= set(R.right_hand(tree))  # обходить усі клітинки
    assert R.wall_pieces(ringed) > 1
    assert (11, 11) not in R.right_hand(ringed)


@given(points, points)
def test_qubit_overlap(z, w):
    a, b = np.array([1, z]) / math.hypot(1, abs(z)), np.array([1, w]) / math.hypot(1, abs(w))
    assert abs(np.vdot(a, b)) ** 2 == pytest.approx(1 - float(R.chordal(z, w)) ** 2, abs=1e-9)
