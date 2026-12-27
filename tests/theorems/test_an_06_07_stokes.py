"""Шварц, т. 2, гл. VI §7: ∫dω = ∫_∂ω, її три класичні вигляди, формули Гріна."""

import math

import numpy as np
import pytest
from hypothesis import given, settings
from hypothesis import strategies as st

from mathkit.core import stokes as K
from mathkit.core.differential_forms import flux_form
from mathkit.core.exterior_derivative import div, rot
from mathkit.core.form_integrals import form_integral, line_integral, polygon_area

coef = st.floats(-2, 2)


@given(st.sets(st.tuples(st.integers(0, 5), st.integers(0, 5)), min_size=1, max_size=20))
def test_boundary_of_boundary(cells):
    edges = K.chain_boundary(cells)
    # ∂∂ = 0: у кожну вершину входить стільки ж ребер, скільки виходить
    balance = {}
    for (a, b), k in edges.items():
        balance[a] = balance.get(a, 0) - k
        balance[b] = balance.get(b, 0) + k
    assert not any(balance.values())
    # площа = ∮ x dy по межі
    assert sum(k * (a[0] + b[0]) / 2 * (b[1] - a[1]) for (a, b), k in edges.items()) == len(cells)


@given(coef, coef, coef)
@settings(max_examples=15)
def test_thm37_square(a, b, c):
    w = lambda x: np.array([a * x[0] * x[1] ** 2, b * math.sin(x[0]) + c * x[1]])  # noqa: E731

    def h(u):
        return np.array([u[0] + 0.3 * u[1] ** 2, u[1] + 0.2 * math.sin(u[0])])

    inside, edge = K.stokes_box(w, h, 2)
    assert inside == pytest.approx(edge, abs=1e-6)


def test_thm37_dimensions():
    # n = 1: f(M(1)) − f(M(0)); n = 3: потік крізь межу кубика
    f = lambda x: np.array(x[0] ** 2 + x[1])  # noqa: E731
    path = lambda t: np.array([math.cos(t[0]), t[0] ** 3])  # noqa: E731
    df = lambda x: np.array([2 * x[0], 1.0])  # noqa: E731
    assert form_integral(df, path, [(0, 1)]) == pytest.approx(float(f(path([1])) - f(path([0]))))
    w = lambda x: flux_form([x[0] ** 2, x[1] * x[2], x[0] + x[2]])  # noqa: E731
    warp = lambda u: np.array([u[0], u[1] + 0.3 * u[0] * u[2], u[2] - 0.2 * u[1]])  # noqa: E731
    inside, edge = K.stokes_box(w, warp, 3, order=6)
    assert inside == pytest.approx(edge, abs=1e-6)


def test_thm38_lines():
    # площа фігури з діркою = ∫ (Σ ±x на межі) dy: пункт C доведення з ω₁ = x
    def inside(x, y):
        r, t = math.hypot(x, y), math.atan2(y, x)
        return r < 0.78 + 0.14 * math.cos(3 * t) and math.hypot(x + 0.12, y) > 0.26

    ys = (np.arange(400) + 0.5) / 200 - 1
    total = 0.0
    for y in ys:
        cuts = K.crossings(lambda x, y=y: inside(x, y), -1, 1, 400)
        assert [s for _, s in cuts] == [-1, 1] * (len(cuts) // 2)
        total += sum(s * x for x, s in cuts) / 200
    exact = math.pi * (0.78**2 + 0.14**2 / 2) - math.pi * 0.26**2
    assert total == pytest.approx(exact, rel=2e-3)


def test_thm39_path_of_finite_length():
    f = lambda x: math.exp(x[0]) * x[1]  # noqa: E731
    df = lambda x: np.array([math.exp(x[0]) * x[1], math.exp(x[0])])  # noqa: E731
    # ламана з 200 зламами
    path = lambda t: np.array([t, abs((100 * t) % 1 - 0.5) / 50])  # noqa: E731
    assert line_integral(df, path, 0, 1, 20000) == pytest.approx(f(path(1)) - f(path(0)), abs=1e-6)


def test_formulas_surface_independent():
    # потік ротора крізь пелюстки з однаковим краєм однаковий
    a = lambda x: np.array([-x[1] + x[2], x[0] * (1 + x[2]), x[0] * x[1]])  # noqa: E731
    curl = lambda x: flux_form(rot(a, x))  # noqa: E731
    values = []
    for height in (-1, 0, 0.7, 2):

        def cap(u, height=height):
            r, p = u
            return np.array([r * math.cos(p), r * math.sin(p), height * (1 - r * r)])

        values.append(form_integral(curl, cap, [(0, 1), (0, 2 * np.pi)], 20))
    circle = lambda t: np.array([math.cos(t), math.sin(t), 0])  # noqa: E731
    assert np.allclose(values, line_integral(a, circle, 0, 2 * np.pi), atol=1e-4)


def test_formulas_divergence():
    f = lambda x: np.array([x[0] ** 3, x[1] * x[2], x[2]])  # noqa: E731
    ball = lambda u: (
        u[0]
        * np.array(  # noqa: E731
            [math.sin(u[1]) * math.cos(u[2]), math.sin(u[1]) * math.sin(u[2]), math.cos(u[1])]
        )
    )

    def volume_form(x):
        out = np.zeros((3, 3, 3))
        for p, s in (((0, 1, 2), 1), ((1, 2, 0), 1), ((2, 0, 1), 1)):
            out[p] = s * div(f, x)
            out[p[::-1]] = -out[p]
        return out

    inside = form_integral(volume_form, ball, [(0, 1), (0, np.pi), (0, 2 * np.pi)], 12)
    flux = form_integral(
        lambda x: flux_form(f(x)), lambda u: ball([1, *u]), [(0, np.pi), (0, 2 * np.pi)], 16
    )
    assert inside == pytest.approx(flux, rel=1e-6)


def test_thm40_green():
    # U = x²y, W = y² + x на квадраті [0, 1]²: ∮U dW/dν = ∬(∇U·∇W + UΔW)
    t, w = np.polynomial.legendre.leggauss(12)
    t, w = (t + 1) / 2, w / 2
    x, y = np.meshgrid(t, t, indexing="ij")
    inside = np.sum(np.outer(w, w) * (2 * x * y + x**2 * 2 * y + x**2 * y * 2))
    edge = np.sum(w * (t * 1 - 0 + t**2 * 1 * 2 - 0))
    assert inside == pytest.approx(edge)


def test_task_film():
    # площа графіка над кругом не менша за площу мінімальної поверхні з тим самим краєм (гвинтовий рух)
    def area(f, n=300):
        g = (np.arange(n) + 0.5) / n
        x, y = np.meshgrid(1 + g, g)
        h = 1e-5
        fx, fy = (f(x + h, y) - f(x - h, y)) / (2 * h), (f(x, y + h) - f(x, y - h)) / (2 * h)
        return float(np.mean(np.sqrt(1 + fx**2 + fy**2)))

    helicoid = lambda x, y: np.arctan2(y, x)  # noqa: E731
    base = area(helicoid)
    for eps in (-1, -0.3, 0.3, 1):
        assert (
            area(lambda x, y, eps=eps: helicoid(x, y) + eps * (x - 1) * (2 - x) * y * (1 - y))
            > base
        )
    # калібрувальна форма: (−f_x, −f_y, 1)/√(1 + |∇f|²) має нульову дивергенцію
    normal = lambda p: (  # noqa: E731
        np.array([p[1], -p[0], p[0] ** 2 + p[1] ** 2])
        / math.sqrt((p[0] ** 2 + p[1] ** 2) * (1 + p[0] ** 2 + p[1] ** 2))
    )
    assert div(normal, np.array([1.3, 0.4, 2.0])) == pytest.approx(0, abs=1e-6)


@given(st.floats(0, 0.78), st.floats(0.1, 0.9))
@settings(max_examples=30)
def test_task_beam_pressure(angle, density):
    poly = K.beam(angle)
    level = K.float_level(poly, density)
    wet = K.clip_below(poly, level)
    force, torque = K.pressure(poly, level)
    # сила = вага витісненої води, прикладена в її центрі
    assert force == pytest.approx([0, polygon_area(wet)], abs=1e-4)
    assert torque == pytest.approx(K.centroid(wet)[0] * polygon_area(wet), abs=1e-4)


def test_task_beam_angle():
    assert K.float_angle(0.5) == pytest.approx(45)
    assert K.float_angle(0.15) == 0 == K.float_angle(0.85)
    root = (3 - math.sqrt(3)) / 6
    assert root == pytest.approx(0.2113, abs=1e-4)
    assert K.float_angle(root - 0.005) == 0 < K.float_angle(root + 0.005)
    # нахил, за якого вода не доходить до кута: tg²θ = 12d(1 − d) − 2
    for d in (0.23, 0.25):
        tilt = math.degrees(math.atan(math.sqrt(12 * d * (1 - d) - 2)))
        assert K.float_angle(d) == pytest.approx(tilt, abs=0.51)
    assert K.float_angle(9 / 32 - 0.01) < 45 == K.float_angle(9 / 32 + 0.01)
    assert K.float_angle(0.25) == pytest.approx(K.float_angle(0.75))


def test_task_magnet():
    moment, a, wall, sigma, mass = 0.95, 8e-3, 1.5e-3, 5.8e7, 7.5e-3
    circle = lambda t: np.array([a * math.cos(t), a * math.sin(t), 5e-3])  # noqa: E731
    around = line_integral(lambda x: K.dipole_potential(x, moment), circle, 0, 2 * np.pi)
    assert around == pytest.approx(K.ring_flux(5e-3, a, moment), rel=1e-5)
    # потужність: ∫ (dΦ/dt)²/R по кільцях труби
    z = np.linspace(-0.3, 0.3, 200001)
    slope = np.gradient(K.ring_flux(z, a, moment), z)
    k = np.sum(slope**2) * (z[1] - z[0]) * sigma * wall / (2 * np.pi * a)
    assert k == pytest.approx(K.drag_coefficient(moment, a, wall, sigma), rel=1e-4)
    v = mass * 9.81 / k
    assert v == pytest.approx(0.055, abs=0.002)
    assert 1 / v > 17 and math.sqrt(2 / 9.81) < 0.46


def test_task_tunnel():
    radius, mass = 6.371e6, 5.972e24
    uniform = lambda r: K.gravity_inside(r, lambda s: mass * (s / radius) ** 3)  # noqa: E731
    assert uniform(radius) == pytest.approx(9.82, abs=0.01)
    exact = math.pi * math.sqrt(radius / uniform(radius))
    assert exact / 60 == pytest.approx(42.2, abs=0.1)
    assert K.fall_time(uniform, radius) == pytest.approx(exact, rel=1e-3)
    # якщо вся маса в центрі, падаємо швидше; Земля з важким ядром — посередині
    core = 3.48e6
    heavy, light = 10990.0, 4450.0

    def below(r):
        inner = min(r, core)
        return 4 / 3 * math.pi * (heavy * inner**3 + light * (r**3 - inner**3))

    assert below(radius) == pytest.approx(mass, rel=0.01)
    time = K.fall_time(lambda r: K.gravity_inside(r, below), radius)
    assert 36 < time / 60 < 40


def test_task_reciprocity():
    mask = np.ones((14, 18), dtype=bool)
    mask[4:8, 6:12] = False
    mask[10:, :5] = False
    lap, index = K.plate_laplacian(mask)
    a, b, c, d = (index[p] for p in ((0, 0), (13, 8), (2, 17), (9, 0)))
    u, w = K.plate_potential(lap, a, b), K.plate_potential(lap, c, d)
    assert u[c] - u[d] == pytest.approx(w[a] - w[b])
    # формула (60): потужність = напруга × струм
    assert u @ lap @ u == pytest.approx(u[a] - u[b])
