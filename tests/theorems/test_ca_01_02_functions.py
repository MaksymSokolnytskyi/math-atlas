"""Шабат, ч. 1, §2: відображення z², границі в замкненій площині, похідна за напрямком, конформність,
комплексний потенціал; комплексний крок, приймач, сітка карти, шпунтова стінка, магніт."""

import math

import numpy as np
import pytest
from hypothesis import given, settings
from hypothesis import strategies as st

from mathkit.core import conformal as C
from mathkit.core.complex_diff import split, wirtinger
from mathkit.core.riemann_sphere import INF, chordal

# без денормалізованих чисел: np.sqrt(−5·10⁻³²⁴·i) у numpy дає −∞·i
part = st.floats(-4, 4, allow_subnormal=False)
points = st.builds(complex, part, part)
upper = st.builds(complex, part, st.floats(0.05, 4))
angles = st.floats(-math.pi, math.pi)


# ── Відображення w = z² ─────────────────────────────────────────────────────────────────────


@given(upper, upper)
def test_square_opens_the_half_plane(z, v):
    w = z * z
    assert not (abs(w.imag) < 1e-12 and w.real >= 0)  # у розріз [0, ∞) не потрапляє
    assert complex(C.upper_root(w)) == pytest.approx(z, abs=1e-6)  # отже, відображення оборотне
    if abs(z - v) > 1e-3:
        assert abs(w - v * v) > 1e-6


@given(part, st.floats(0.1, 4))
def test_lines_become_confocal_parabolas(x, y):
    w = complex(x, y) ** 2
    assert w.real == pytest.approx(w.imag**2 / (4 * y * y) - y * y, abs=1e-6)
    # фокус у нулі: відстань до фокуса дорівнює відстані до директриси u = −2y²
    assert abs(w) == pytest.approx(w.real + 2 * y * y, abs=1e-9)
    if abs(x) > 0.05:  # образ прямої x = const відкритий ліворуч, фокус той самий
        assert abs(w) == pytest.approx(2 * x * x - w.real, abs=1e-9)


# ── Границі й неперервність ─────────────────────────────────────────────────────────────────


def test_closed_only_in_the_plane_is_not_enough():
    n = np.arange(1, 2000, 97)
    assert np.all(chordal(2 * np.pi * n + 0j, INF) < 0.2)
    a, b = 2 * np.pi * n, 2 * np.pi * n + np.pi / 2
    assert chordal(a[-1] + 0j, b[-1] + 0j) < 1e-4  # у ρ точки зближуються…
    assert np.allclose(np.sin(b) - np.sin(a), 1)  # …а синус їх розрізняє


@given(st.floats(0.05, 6), st.floats(-3.0, 3.0))
def test_limits_in_components(r, phi):
    target = r * np.exp(1j * phi)
    for eps in (1e-3, 1e-6):
        w = target + eps * np.exp(0.7j)
        assert abs(abs(w) - r) <= eps * 1.001
        assert abs(np.angle(w) - np.angle(target)) <= 1.6 * eps / r + 1e-12


# ── Диференційовність ───────────────────────────────────────────────────────────────────────


def _affine(a, b):
    return lambda z: a * z + b * np.conj(z)


@given(points, points, angles)
def test_hodograph_is_a_circle(a, b, t):
    f = _affine(a, b)
    d = complex(C.directional_derivative(f, 0.3 - 0.2j, t))
    step = 1e-4 * np.exp(1j * t)
    assert (f(0.3 - 0.2j + step) - f(0.3 - 0.2j)) / step == pytest.approx(d, abs=1e-6)  # (10)
    assert abs(d - a) == pytest.approx(abs(b), abs=1e-6)


@given(points, points, angles, st.floats(0.05, math.pi - 0.05))
def test_two_directions_suffice(a, b, t, gap):
    f = _affine(a, b)
    p, q = (complex(C.directional_derivative(f, 0j, s)) for s in (t, t + gap))
    assert abs(p - q) == pytest.approx(2 * abs(b) * math.sin(gap), abs=1e-6)


def test_author_example_circle():
    a, b = wirtinger(lambda z: z.real + 2j * z.imag, 1 + 1j)
    assert (a, b) == (pytest.approx(1.5), pytest.approx(-0.5))
    assert complex(
        C.directional_derivative(lambda z: z.real + 2j * z.imag, 0j, 0)
    ) == pytest.approx(1)
    assert complex(
        C.directional_derivative(lambda z: z.real + 2j * z.imag, 0j, np.pi / 2)
    ) == pytest.approx(2)


def test_counterexample_equations_everywhere():
    def f(z):
        return np.exp(-1 / z**4) if z else 0j

    for z in (0.7 + 0.2j, -0.4 + 0.9j, 1j):
        assert abs(wirtinger(f, z)[1]) < 1e-6
    h = 0.02  # у нулі обидві частинні похідні — нулі
    assert abs(f(h) / h) < 1e-300 and abs(f(1j * h) / h) < 1e-300
    assert abs(f(0.25 * np.exp(0.25j * np.pi))) > 1e100  # а вздовж бісектриси функція вибухає


def test_square_modulus_has_derivative_at_one_point():
    for r in (1e-2, 1e-4):
        z = r * np.exp(1j * np.linspace(0, 6, 9))
        assert np.all(np.abs(np.abs(z) ** 2 / z) <= r * 1.001)
    assert abs(wirtinger(lambda z: z * np.conj(z), 0.3 + 0.1j)[1] - (0.3 + 0.1j)) < 1e-8


def test_holomorphic_at_infinity():
    def f(z):
        return (2 * z + 1) / (z - 3)

    def phi(u):
        return (2 + u) / (1 - 3 * u)  # f(1/u) після скорочення

    slope, bar = wirtinger(phi, 0j)
    assert abs(bar) < 1e-8 and slope == pytest.approx(7)
    big = 1e4 * np.exp(1j * np.linspace(0, 6, 7))
    d = 1e-1
    der = (f(big + d) - f(big - d)) / (2 * d)
    assert np.allclose(big**2 * der, -slope, rtol=1e-2)  # f′(z) ~ −φ′(0)/z²


# ── Геометрія ───────────────────────────────────────────────────────────────────────────────


@given(points, points)
def test_conformal_properties_are_equivalent(a, b):
    one, eye = a + b, 1j * (a - b)
    dot = (np.conj(one) * eye).real
    assert dot == pytest.approx(-2 * (a * np.conj(b)).imag, abs=1e-9)
    assert abs(one) ** 2 - abs(eye) ** 2 == pytest.approx(4 * (a * np.conj(b)).real, abs=1e-9)
    ring = np.abs(
        a * np.exp(1j * np.linspace(0, np.pi, 721)) + b * np.exp(-1j * np.linspace(0, np.pi, 721))
    )
    assert ring.max() == pytest.approx(abs(a) + abs(b), abs=1e-3)
    assert ring.min() == pytest.approx(abs(abs(a) - abs(b)), abs=4e-2)
    m = np.array([[one.real, eye.real], [one.imag, eye.imag]])
    assert np.linalg.det(m) == pytest.approx(abs(a) ** 2 - abs(b) ** 2, abs=1e-8)  # (3)
    assert np.allclose(split(m), (a, b))


def test_circle_property():
    def f(z):
        return np.exp(z) + z**2

    z0 = 0.3 + 0.4j
    slope = abs(np.exp(z0) + 2 * z0)
    t = np.exp(1j * np.linspace(0, 2 * np.pi, 100))
    off = [np.ptp(np.abs(f(z0 + r * t) - f(z0)) / (slope * r)) for r in (1e-1, 1e-2, 1e-3)]
    assert off[0] / off[1] == pytest.approx(10, rel=0.1) and off[1] / off[2] == pytest.approx(
        10, rel=0.1
    )


@settings(max_examples=40)
@given(points, st.floats(0.3, 2), st.floats(-2, 2), st.floats(0.2, 1.5))
def test_stretch_and_turn(z0, pace, bend, gap):
    def f(z):
        return z**3 - 2j * z

    slope = 3 * z0**2 - 2j
    if abs(slope) < 0.1:
        return
    t = 1e-5
    chords = []
    for way in (np.exp(1j * bend), np.exp(1j * (bend + gap))):
        dz = pace * t * way + (1 - 2j) * t * t
        chords.append((f(z0 + dz) - f(z0)) / dz)
    assert abs(chords[0]) == pytest.approx(abs(slope), rel=1e-2)  # (7)
    assert abs(np.angle(chords[1] / chords[0])) < 1e-2  # (8): обидва шляхи повернуто однаково


def test_spiral_chord_is_not_arc():
    def arc(t):
        s = np.linspace(0, t, 20001)
        return np.trapezoid(np.sqrt(9 * s**4 + s**2), s)

    def image(t):
        s = np.linspace(0, t, 200001)[1:]
        z = s**3 * np.exp(1j / s)
        return np.trapezoid(np.abs(2 + 2 * z) * np.sqrt(9 * s**4 + s**2), s)

    for t in (0.1, 0.01, 0.001):
        assert t**3 / arc(t) == pytest.approx(2 * t, rel=0.03)  # хорда/дуга → 0
        assert image(t) / arc(t) == pytest.approx(2, rel=2 * t**2 + 1e-3)  # а розтяг → |f′(0)| = 2


def test_angles_double_at_a_critical_point():
    for a, b in ((0.1, 0.9), (1.0, 2.2)):
        turn = np.angle(np.exp(2j * b) / np.exp(2j * a))
        assert turn == pytest.approx(2 * (b - a))


# ── Комплексний потенціал ───────────────────────────────────────────────────────────────────


@pytest.mark.parametrize(
    ("f", "slope"),
    [
        (lambda z: z**2, lambda z: 2 * z),
        (lambda z: z + 1 / z, lambda z: 1 - 1 / z**2),
        (np.exp, np.exp),
    ],
)
def test_complex_potential(f, slope):
    h = 1e-4

    def v(z):
        return np.conj(slope(z))

    for z in (1.3 + 0.4j, -0.8 + 1.1j, 0.5 - 1.7j):
        vx, vy = (v(z + h) - v(z - h)) / (2 * h), (v(z + 1j * h) - v(z - 1j * h)) / (2 * h)
        assert abs(vx.real + vy.imag) < 1e-6  # div V = 0
        assert abs(vx.imag - vy.real) < 1e-6  # rot V = 0
        flow = z
        for _ in range(2000):  # уздовж траєкторії ψ стала, а φ росте зі швидкістю |V|²
            mid = flow + v(flow) * 5e-5
            flow = flow + v(mid) * 1e-4
        assert f(flow).imag == pytest.approx(f(z).imag, abs=1e-6)
        assert f(flow).real > f(z).real


@given(upper, st.floats(0.2, 2))
def test_wall_potential(z, h):
    w = complex(C.over_wall(z, h))
    assert w * w == pytest.approx(z * z + h * h, abs=1e-8)
    assert w.imag >= -1e-9
    if w.imag > 0.05:
        assert float(C.streamline(z.real, w.imag, h)) == pytest.approx(
            z.imag, rel=1e-4, abs=1e-4
        )  # (18)


def test_wall_speeds():
    assert abs(C.wall_velocity(0.001 + 1j, 1)) > 20  # вістря
    assert abs(C.wall_velocity(0.001 + 0.001j, 1)) < 0.01  # підніжжя
    assert abs(C.wall_velocity(60j, 1)) == pytest.approx(1, abs=1e-3)
    left, right = C.over_wall(np.array([-1e-9 + 0.5j, 1e-9 + 0.5j]), 1)  # два боки стінки
    assert left == pytest.approx(-right.conjugate()) and right == pytest.approx(math.sqrt(0.75))


def test_complex_step():
    def f(x):
        return np.exp(x) / np.sqrt(np.sin(x) ** 3 + np.cos(x) ** 3)

    s, c = math.sin(1.5), math.cos(1.5)
    exact = f(1.5) * (1 - 1.5 * (s * s * c - c * c * s) / (s**3 + c**3))
    assert float(C.complex_step(f, 1.5)) == pytest.approx(exact, rel=1e-14)
    best = min(abs((f(1.5 + h) - f(1.5)) / h / exact - 1) for h in 10.0 ** -np.arange(1, 16))
    assert best > 1e-10
    assert float(C.complex_step(np.abs, 1.5)) == 0  # |x| не голоморфна: відповідь мовчки хибна


# ── Вправи ──────────────────────────────────────────────────────────────────────────────────


def test_exercise_line_of_differentiability():
    for z in (1 + 1j, 0.3 + 0.3j, 1 + 0.5j):
        bar = wirtinger(lambda z: z.real**2 + 1j * z.imag**2, z)[1]
        assert bar == pytest.approx(z.real - z.imag, abs=1e-8)


# ── Задачі ──────────────────────────────────────────────────────────────────────────────────


def test_task_receiver():
    a, b = C.imbalance(1.122, math.radians(5))
    assert C.image_rejection(a, b) == pytest.approx(22.8, abs=0.05)
    rng = np.random.default_rng(1)
    grid = np.array([-3, -1, 1, 3]) / math.sqrt(10)
    x = rng.choice(grid, 100_000) + 1j * rng.choice(grid, 100_000)
    y = a * x + b * np.conj(x)
    c = C.mirror_share(y)
    assert abs(c - b / np.conj(a)) < 4e-3
    left = abs(b - c * np.conj(a)) / abs(a - c * np.conj(b))
    assert -20 * math.log10(left) > 48
    exact = b / np.conj(a)
    assert np.allclose(C.unmix(y, exact), (a - abs(b) ** 2 / np.conj(a)) * x)
    y = a * x.real + b * x.real  # дійсний сигнал: E x² ≠ 0, метод хибний
    assert abs(C.mirror_share(y) - exact) > 0.5


def test_task_north():
    scale, turn = C.grid_factors(math.radians(49.84), math.radians(24.03 - 27))
    assert math.degrees(turn) == pytest.approx(2.271, abs=1e-3)
    assert 3000 * math.sin(turn) == pytest.approx(119, abs=1)
    assert 0.9996 * scale == pytest.approx(1.00016, abs=1e-5)
    for lat, lon in ((0.8, 0.05), (0.3, -0.4)):  # незалежно: зсув точки на північ
        p = C.transverse_mercator(lat + 1e-6, lon) - C.transverse_mercator(lat, lon)
        k, g = C.grid_factors(lat, lon)
        assert complex(p) / 1e-6 == pytest.approx(k * np.exp(1j * g), abs=1e-5)
        assert math.tan(-g) == pytest.approx(math.tan(lon) * math.sin(lat))


def test_task_seepage():
    s, drop = 3.8, 4.0
    assert np.allclose(C.head(np.array([-9, -1, -0.01]) + 0j, s, drop), drop)
    assert np.allclose(C.head(np.array([0.01, 1, 9]) + 0j, s, drop), 0)
    e = 1e-5  # стінка непроникна: поперек неї напір не змінюється
    for y in (0.5, 2.0, 3.5):
        assert abs(C.head(2 * e + 1j * y, s, drop) - C.head(e + 1j * y, s, drop)) / e < 1e-3
    assert float(C.exit_gradient(0, s, drop)) == pytest.approx(1 / 3, abs=2e-3)
    for x in (0.5, 2.0):  # незалежно: різниця напору біля поверхні
        assert C.head(x + 1j * e, s, drop) / e == pytest.approx(
            C.exit_gradient(x, s, drop), rel=1e-3
        )
    h, z = 1e-3, 1.3 + 2.1j
    ring = C.head(z + h * np.array([1, -1, 1j, -1j]), s, drop)
    assert abs(ring.sum() - 4 * C.head(z, s, drop)) < 1e-9  # рівняння Лапласа


def test_task_magnet():
    values = np.array([1.67 + 0.03j, -0.05 + 1.73j, -1.73 + 0.03j, -0.05 - 1.67j])
    c = C.multipoles(values, 0.017)
    assert c[0] == pytest.approx(-0.04 + 0.03j)
    assert c[1] == pytest.approx(100) and c[2] == pytest.approx(34.6, abs=0.01)
    assert abs(c[3]) < 1e-9
    assert C.magnet_axis(c) * 1e3 == pytest.approx(0.4 - 0.3j, abs=1e-3)
