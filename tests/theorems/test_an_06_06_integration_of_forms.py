"""Шварц, т. 2, гл. VI §6: інтеграл форми не залежить від карти, оцінки, криволінійний інтеграл."""

import math

import numpy as np
import pytest
from hypothesis import given, settings
from hypothesis import strategies as st

from mathkit.core import form_integrals as F
from mathkit.core.differential_forms import angle_form, flux_form, solid_angle_form

TAU = 2 * np.pi
unit = st.floats(-1, 1)


def sphere(u):
    t, p = u
    return np.array([math.sin(t) * math.cos(p), math.sin(t) * math.sin(p), math.cos(t)])


def stereo(u):
    """Нижня півсфера з північного полюса, у полярних координатах (r, φ)."""
    x, y = u[0] * math.cos(u[1]), u[0] * math.sin(u[1])
    d = 1 + x * x + y * y
    return np.array([2 * x / d, 2 * y / d, (x * x + y * y - 1) / d])


def field(x):
    a, b, c = x
    return flux_form([a * b + 1, b * b * c, math.exp(a) + c])


def test_thm31_two_charts_agree():
    # нижня півсфера двома картами: сферичні координати (θ, φ) і стереографічна проєкція
    direct = F.form_integral(field, sphere, [(np.pi / 2, np.pi), (0, TAU)])
    other = F.form_integral(field, stereo, [(0, 1), (0, TAU)])
    # стереографічна карта обертає орієнтацію: θ = −1
    assert direct == pytest.approx(-other, abs=1e-8)


def test_thm34_diffeomorphism():
    # H*ϖ для дифеоморфізму з J < 0 дає протилежний інтеграл
    w = lambda x: np.array([[0, x[0] ** 2 + x[1]], [-(x[0] ** 2) - x[1], 0]])  # noqa: E731
    base = F.form_integral(w, lambda u: u, [(0, 1), (0, 1)])
    keep = F.form_integral(w, lambda u: np.array([u[0] ** 2, u[1] ** 3]), [(0, 1), (0, 1)])
    flip = F.form_integral(w, lambda u: np.array([u[1], u[0]]), [(0, 1), (0, 1)])
    assert base == pytest.approx(5 / 6) and keep == pytest.approx(base)
    assert flip == pytest.approx(-base)


def test_ex_fold():
    dy = lambda x: np.array([1.0])  # noqa: E731
    assert F.form_integral(dy, lambda u: u, [(-1, 1)]) == pytest.approx(2)
    assert F.form_integral(dy, lambda u: u**2, [(-1, 1)]) == pytest.approx(0, abs=1e-9)


@given(unit, unit, unit)
def test_ex_hemispheres(a, b, c):
    # поле r + стала: потік крізь сферу 4π, стала нічого не додає
    def g(x, y, z):
        return x + a, y + b, z + c

    up, down = F.hemisphere_flux(g, 1, 1), F.hemisphere_flux(g, 1, -1)
    assert up == pytest.approx(TAU + np.pi * c, abs=1e-6)
    assert up + down == pytest.approx(2 * TAU, abs=1e-6)


def test_ex_hemispheres_polar():
    w = lambda x: flux_form([x[0] ** 3, x[1] * x[2], x[2] ** 2 + 1])  # noqa: E731
    direct = F.form_integral(w, sphere, [(0, np.pi), (0, TAU)])
    halves = sum(F.hemisphere_flux(lambda x, y, z: (x**3, y * z, z**2 + 1), 1, s) for s in (1, -1))
    assert direct == pytest.approx(halves, abs=1e-6)


def test_ex_angle():
    circle = lambda t: np.array([math.cos(t), math.sin(t)])  # noqa: E731
    assert F.line_integral(angle_form, circle, 0, TAU) == pytest.approx(TAU, rel=1e-5)
    assert F.line_integral(angle_form, circle, TAU, 0) == pytest.approx(-TAU, rel=1e-5)
    assert F.form_integral(solid_angle_form, sphere, [(0, np.pi), (0, TAU)]) == pytest.approx(
        4 * np.pi
    )


@given(unit, unit, st.floats(0.1, 2))
@settings(max_examples=25)
def test_thm32_estimate(a, b, r):
    w = lambda x: np.array([a * x[1], b * math.cos(x[0])])  # noqa: E731
    path = lambda t: np.array([r * math.cos(t), r * math.sin(t)])  # noqa: E731
    value = abs(F.line_integral(w, path, 0, np.pi, 400))
    sup = max(np.linalg.norm(w(path(t))) for t in np.linspace(0, np.pi, 400))
    assert value <= sup * np.pi * r + 1e-3


def test_thm36_parametrization():
    w = lambda x: np.array([x[1] ** 2, x[0]])  # noqa: E731
    first = F.line_integral(w, lambda t: np.array([t, t**2]), 0, 1)
    second = F.line_integral(w, lambda s: np.array([math.sin(s), math.sin(s) ** 2]), 0, np.pi / 2)
    assert first == pytest.approx(1 / 5 + 2 / 3, abs=1e-6) and second == pytest.approx(
        first, abs=1e-6
    )
    # інша крива з тими самими кінцями — інше число
    assert F.line_integral(w, lambda t: np.array([t, t]), 0, 1) == pytest.approx(5 / 6, abs=1e-6)


def test_thm36_sums_converge():
    w = lambda x: np.array([-x[1], x[0]])  # noqa: E731
    errors = []
    for n in (20, 40, 80):
        t = np.linspace(0, 1, n + 1)
        p = np.stack([np.cos(3 * t), np.sin(3 * t) + t], axis=1)
        errors.append(abs(F.riemann_sum(w, p, 0) - F.riemann_sum(w, p, 1)))
    assert errors[-1] < 1e-9 or errors[0] > errors[1] > errors[2]


def test_task_plug():
    assert F.plug_volume(5, 3) == pytest.approx(162 * np.pi)
    assert F.plug_force(5, 3, 18) == pytest.approx(0, abs=1e-9)
    # пряме інтегрування тиску p = H − z по мокрій частині сфери (z > 0, центр на висоті 4)
    r, hole, depth = 5.0, 3.0, 30.0
    edge = np.pi - math.asin(hole / r)

    def ball(u):
        return r * sphere(u) + np.array([0, 0, 4.0])

    w = lambda x: flux_form([0, 0, -(depth - x[2])])  # noqa: E731
    direct = F.form_integral(w, ball, [(0, edge), (0, TAU)])
    assert direct == pytest.approx(F.plug_force(r, hole, depth), rel=1e-6)
    # бічна складова зникає
    side = F.form_integral(
        lambda x: flux_form([-(depth - x[2]), 0, 0]), ball, [(0, edge), (0, TAU)]
    )
    assert side == pytest.approx(0, abs=1e-6)
    # отвору немає — закон Архімеда
    assert F.plug_volume(5, 1e-9) == pytest.approx(4 / 3 * np.pi * 125)


def test_task_sun():
    # освітлена півсфера ловить стільки світла, скільки круг
    lit = F.hemisphere_flux(lambda x, y, z: (0 * x, 0 * x, 0 * x + 1), 1, 1)
    assert lit == pytest.approx(np.pi)
    tilt = math.radians(23.44)
    for dec in (0, tilt, -tilt / 2):
        lat = np.arcsin(np.linspace(-1, 1, 20001))
        assert np.mean(F.insolation(lat, dec)) == pytest.approx(1361 / 4, rel=1e-3)
    pole, equator = F.insolation(np.pi / 2, tilt), F.insolation(0, tilt)
    assert pole == pytest.approx(541, abs=1) and equator == pytest.approx(397, abs=1)
    assert (0.7 * 1361 / 4 / 5.67e-8) ** 0.25 == pytest.approx(255, abs=0.5)


@given(st.floats(0.05, 0.3), st.floats(0.05, 0.3), st.integers(2, 5))
@settings(max_examples=25)
def test_task_planimeter(a, b, k):
    t = np.linspace(0, TAU, 4001)
    r = 1 + a * np.cos(k * t) + b * np.sin(t)
    p = np.stack([r * np.cos(t), r * np.sin(t)], axis=1)
    joint, roll = F.planimeter(p, (-3.0, -0.5), 3.0, 2.8)
    area = F.polygon_area(p[:-1])
    assert 2.8 * roll[-1] == pytest.approx(area, rel=1e-3)
    assert np.allclose(np.linalg.norm(joint - [-3, -0.5], axis=1), 3)
    assert np.allclose(np.linalg.norm(joint - p, axis=1), 2.8)
    assert np.allclose(joint[0], joint[-1])


@given(st.floats(1.2, 3), st.floats(0.3, 1), st.floats(1.5, 4))
@settings(max_examples=25)
def test_task_engine(hot, cold, ratio):
    v, t = F.carnot(hot, cold, 1.0, ratio, n=800)
    s, p = F.entropy(v, t), t / v
    work, heat = F.loop_work(v, p), F.loop_work(s, t)
    assert work == pytest.approx(heat, rel=1e-4)
    assert heat == pytest.approx((hot - cold) * math.log(ratio), rel=1e-6)
    taken = hot * math.log(ratio)
    assert work / taken == pytest.approx(1 - cold / hot, rel=1e-4)


def test_task_linking():
    circle = lambda s: np.array([2 * np.cos(s), 2 * np.sin(s), 0 * s])  # noqa: E731
    for q in (-2, 0, 1, 3):
        strand = F.torus_strand(q)
        value = F.linking_number(circle, strand)
        assert value == pytest.approx(q, abs=1e-6) and F.crossing_count(circle, strand) == q
        assert F.linking_number(strand, circle) == pytest.approx(q, abs=1e-6)
    density = F.gauss_density(circle, F.torus_strand(2), 12)
    check = F.solid_angle_pull(circle, F.torus_strand(2))
    s = np.linspace(0, TAU, 12, endpoint=False)
    assert density[2, 5] == pytest.approx(check(np.array([s[2], s[5]])), rel=1e-5)


def test_task_ito():
    rng = np.random.default_rng(4)
    w = F.brownian(rng, 200_000)
    path, form = w[:, None], lambda x: x
    left, mid, right = (F.riemann_sum(form, path, tag) for tag in (0, 0.5, 1))
    assert mid == pytest.approx(w[-1] ** 2 / 2)
    assert right - left == pytest.approx(1, abs=0.02)
    assert left == pytest.approx((w[-1] ** 2 - 1) / 2, abs=0.01)
    # для гладкого шляху різниця прямує до нуля
    smooth = np.sin(np.linspace(0, 5, 200_001))[:, None]
    assert F.riemann_sum(form, smooth, 1) - F.riemann_sum(form, smooth, 0) < 1e-3
