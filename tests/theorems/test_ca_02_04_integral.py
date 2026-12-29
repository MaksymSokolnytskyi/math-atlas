"""Шабат, ч. 1, §4: інтеграл уздовж шляху, лема про трикутник, первісна вздовж шляху, гомотопія, розрізи,
неперервність до межі, формули Коші та Коші — Гріна; роторне вітрило, датчики, хвіст, робот на шнурі."""

import math
from statistics import NormalDist

import numpy as np
import pytest
from hypothesis import assume, given, settings
from hypothesis import strategies as st

from mathkit.core import path_integrals as P
from mathkit.core.cauchy import circle, contour_integral, log_along

part = st.floats(-2, 2)
points = st.builds(complex, part, part)
RING = np.exp(1j * np.linspace(0, 2 * np.pi, 721))
TRIANGLE = np.array([0, 1, 0.3 + 0.9j])


# ── П. 14 ───────────────────────────────────────────────────────────────────────────────────


@given(points, st.floats(0.2, 3), st.integers(-4, 4))
def test_powers_are_orthogonal(a, r, n):
    value = contour_integral(lambda z: (z - a) ** n, a + r * RING)
    assert value == pytest.approx(2j * np.pi if n == -1 else 0, abs=1e-6 * max(1, r ** (n + 1)))


@given(st.lists(points, min_size=2, max_size=6))
def test_simple_integrals_depend_on_the_ends_only(path):
    a, b = path[0], path[-1]
    assert contour_integral(lambda z: 0 * z + 1, path) == pytest.approx(b - a, abs=1e-9)
    assert contour_integral(lambda z: z, path) == pytest.approx((b * b - a * a) / 2, abs=1e-9)


@given(points, points, points)
def test_estimate_by_length(a, b, c):
    path = np.concatenate(
        [a + (b - a) * np.linspace(0, 1, 60), b + (c - b) * np.linspace(0, 1, 60)[1:]]
    )
    length = abs(b - a) + abs(c - b)
    top = np.abs(np.exp(path)).max()
    assert abs(contour_integral(np.exp, path)) <= top * length * (1 + 1e-9) + 1e-12
    assert contour_integral(np.exp, path[::-1]) == pytest.approx(
        -contour_integral(np.exp, path), abs=1e-9
    )


# ── П. 15 ───────────────────────────────────────────────────────────────────────────────────


@given(points, points, points)
def test_triangle_lemma(a, b, c):
    t = np.array([a, b, c])
    area = ((b - a).conjugate() * (c - a)).imag / 2
    assert abs(P.around(np.sin, t)) < 1e-9
    assert P.around(np.conj, t) == pytest.approx(2j * area, abs=1e-9)
    assert sum(P.around(np.abs, p) for p in P.quarter(t)) == pytest.approx(
        P.around(np.abs, t, 80), abs=1e-6
    )


def test_nested_triangles_keep_a_quarter():
    chain, values = P.descend(lambda z: np.conj(z) ** 2, TRIANGLE, 6)
    size = np.abs(values)
    assert (size[1:] >= size[:-1] / 4 - 1e-12).all()
    perimeter = [np.abs(np.diff(np.append(t, t[0]))).sum() for t in chain]
    assert np.array(perimeter) == pytest.approx(perimeter[0] / 2.0 ** np.arange(7))


def test_primitive_along_a_path_is_not_a_function_of_the_point():
    z = np.exp(4j * np.pi * np.linspace(0, 1, 900))
    height = log_along(z, 0)
    assert z[-1] == pytest.approx(z[0])
    assert height[-1] == pytest.approx(4j * np.pi)
    assert contour_integral(lambda w: 1 / w, z) == pytest.approx(height[-1])
    assert contour_integral(lambda w: 1 / w**2, z) == pytest.approx(0, abs=1e-9)  # а тут первісна є


# ── П. 16 ───────────────────────────────────────────────────────────────────────────────────


@given(st.floats(-0.6, 0.6), st.floats(-0.6, 0.6), st.integers(1, 4))
def test_homotopy_invariance(p, q, k):
    t = np.linspace(0, 1, 800)
    bump = np.sin(np.pi * t) * (p + 1j * q * np.cos(k * np.pi * t))
    path = np.exp(1j * np.pi * t) * (2 + bump)  # від 2 до −2 вище нуля, не ближче ніж 1
    assert contour_integral(lambda z: np.exp(z) / z, path) == pytest.approx(
        contour_integral(lambda z: np.exp(z) / z, 2 * np.exp(1j * np.pi * t)), abs=1e-6
    )
    below = contour_integral(lambda z: np.exp(z) / z, 2 * np.exp(-1j * np.pi * t))
    above = contour_integral(lambda z: np.exp(z) / z, path)
    assert above - below == pytest.approx(2j * np.pi, abs=1e-6)


def test_pochhammer_loop():
    a, b = 0.0, 1.0
    z = P.pochhammer(a, b, 1500)
    assert P.turning(z, a) == pytest.approx(0, abs=1e-9) and P.turning(z, b) == pytest.approx(
        0, abs=1e-9
    )
    assert abs(contour_integral(lambda w: np.cos(w) / (w * (w - 1)), z)) < 1e-9
    # багатозначна функція z^{−1/2}(1−z)^{−1/2}, продовжена вздовж петлі, розрізняє петлю й точку
    root = np.exp(-0.5 * (log_along(z, math.log(0.5)) + log_along(1 - z, math.log(0.5))))
    value = ((root[1:] + root[:-1]) / 2 * np.diff(z)).sum()
    assert abs(value) == pytest.approx(4 * np.pi, rel=1e-4)


@given(points, points)
def test_green_formula(p, q):
    # f = p·z̄ + q·z z̄ на одиничному крузі: ∂f/∂z̄ = p + q z, інтеграл по кругу πp
    value = contour_integral(lambda z: p * np.conj(z) + q * z * np.conj(z), RING)
    assert value == pytest.approx(2j * np.pi * p, abs=1e-3 * (1 + abs(p) + abs(q)))


# ── П. 17 ───────────────────────────────────────────────────────────────────────────────────


def test_domain_with_holes():
    def f(z):
        return np.exp(z) / ((z - 0.9) * (z + 0.9) ** 2)

    outer = contour_integral(f, 3 * RING)
    holes = [contour_integral(f, c + 0.4 * RING) for c in (0.9, -0.9)]
    assert outer == pytest.approx(sum(holes))
    assert abs(outer) > 1


@pytest.mark.parametrize("eps", [0.3, 0.1, 0.03])
def test_squares_met_by_a_curve(eps):
    t = np.linspace(0, 2 * np.pi, 40_001)
    for z in (np.exp(1j * t), (1 + 0.3 * np.sin(9 * t)) * np.exp(1j * t)):
        length = np.abs(np.diff(z)).sum()
        assert len(P.met_squares(z, eps)) * eps * math.sqrt(2) <= 9 * math.sqrt(2) * length


def test_continuity_up_to_the_boundary_is_enough():
    # √(1 − z) неперервна в замкненому крузі, але в точці 1 похідної немає
    t = 2 * np.pi * np.linspace(0, 1, 20_001) ** 2
    t = np.concatenate([t / 2, 2 * np.pi - t[::-1][1:] / 2])
    assert abs(contour_integral(lambda z: np.sqrt(1 - z), np.exp(1j * t))) < 1e-6


# ── П. 18 ───────────────────────────────────────────────────────────────────────────────────


@given(st.floats(0, 0.8), st.floats(-math.pi, math.pi))
def test_cauchy_formula_and_mean_value(r, s):
    a = r * np.exp(1j * s)
    assert contour_integral(lambda z: np.exp(z) / (z - a), RING) / (2j * np.pi) == pytest.approx(
        np.exp(a)
    )
    b = 2 * np.exp(1j * s)
    assert abs(contour_integral(lambda z: np.exp(z) / (z - b), RING)) < 1e-8
    assert np.exp(a + 0.7 * circle(40)).mean() == pytest.approx(np.exp(a))


@pytest.mark.parametrize("z", [0, 0.3 + 0.4j, -0.7j])
def test_cauchy_green_formula(z):
    # f = |ζ|²: інтеграл по колу дає 1, поправка по кругу — |z|² − 1
    t = 2 * np.pi * (np.arange(4000) + 0.5) / 4000
    u = np.exp(1j * t)
    reach = -(np.conj(z) * u).real + np.sqrt((np.conj(z) * u).real ** 2 + 1 - abs(z) ** 2)
    inner = (z * reach + u * reach**2 / 2) * np.conj(u)  # ∫ ∂f/∂ζ̄ · dr·e^{−it}, ∂f/∂ζ̄ = ζ
    assert 1 - inner.mean() * 2 == pytest.approx(abs(z) ** 2, abs=1e-9)
    assert contour_integral(lambda w: np.abs(w) ** 2 / (w - z), RING) / (
        2j * np.pi
    ) == pytest.approx(1, abs=1e-4)


# ── Застосування і практичні задачі ─────────────────────────────────────────────────────────


def test_app_balances_from_differences():
    """Залишки відновлюються з різниць ⇔ сума по кожному циклу — нуль (система множин зі зсувами)."""

    def reconcile(rows):
        parent, shift = {}, {}

        def find(x):
            parent.setdefault(x, x)
            shift.setdefault(x, 0)
            if parent[x] == x:
                return x, 0
            root, more = find(parent[x])
            parent[x], shift[x] = root, shift[x] + more
            return root, shift[x]

        bad = []
        for a, b, d in rows:  # b − a = d
            (ra, sa), (rb, sb) = find(a), find(b)
            if ra != rb:
                parent[rb], shift[rb] = ra, sa + d - sb
            elif sb - sa != d:
                bad.append((a, b, d))
        return bad

    rows = [("a", "b", 5), ("b", "c", -2), ("c", "d", 7), ("a", "d", 10)]
    assert reconcile(rows) == []
    assert reconcile([*rows, ("d", "b", -4)]) == [("d", "b", -4)]


def test_app_rotation_of_the_contour():
    x = np.linspace(0, 12, 40_001)
    ray = x * np.exp(0.25j * np.pi)
    assert contour_integral(lambda z: np.exp(1j * z * z), ray) == pytest.approx(
        math.sqrt(math.pi) / 2 * np.exp(0.25j * np.pi)
    )


@given(st.floats(1, 20), st.floats(-600, 600), st.floats(1.0, 9.0))
def test_task_rotor(wind, circulation, scale):
    def f1(z):
        return P.rotor_velocity(z, wind, circulation, 2.0)

    force = P.blasius(f1, 2 * scale * RING, 1.225)
    size = 1.225 * wind * (abs(circulation) + 10 * wind)
    assert force == pytest.approx(-1j * 1.225 * wind * circulation, abs=1e-6 * size)
    assert P.pressure_force(f1, 2.0, 1.225) == pytest.approx(force, abs=1e-6 * size)


def test_task_rotor_numbers():
    speed = 2 * math.pi * 3 * 2
    circulation = 2 * math.pi * 2 * speed
    assert speed == pytest.approx(37.7, abs=0.01) and circulation == pytest.approx(473.7, abs=0.1)
    assert 24 * 1.225 * 10 * circulation == pytest.approx(139_280, abs=1)
    assert 0.5 * 1.225 * 100 * 4 * math.pi * 4 * 24 == pytest.approx(73_890, abs=10)


def test_task_ring_of_sensors():
    currents, places = np.array([40, 25]), np.array([10, -6 + 8j])
    s = [(currents * places**k).sum() for k in range(4)]
    assert np.allclose(s, [65, 250 + 200j, 3300 - 2400j, 63400 + 8800j])
    i, z = P.two_wires(np.array(s))
    order = np.argsort(-i.real)
    assert np.allclose(i[order], currents) and np.allclose(z[order], places)
    nodes = 30 * circle(8)
    m = P.moments(P.wire_field(nodes, currents, places), nodes)
    exact = [(currents * places**k / (1 - (places / 30) ** 8)).sum() for k in range(4)]
    assert np.allclose(m, exact)
    assert abs(max(P.two_wires(m)[0], key=abs) - 40) < 0.007
    for count, error in ((8, 4.0), (16, 1e-3)):
        w = 30 * circle(count)
        far = P.wire_field(w, [*currents, 100], [*places, 90])
        assert abs(max(P.two_wires(P.moments(far, w))[0], key=abs) - 40) < error


def test_task_tail():
    means = np.arange(1, 11)
    exact = P.tail_exact(285, means)
    assert exact == pytest.approx(1e-9, rel=0.02)
    assert P.tail_exact(0, means) == pytest.approx(1)
    best = P.saddle(285, means)
    assert best == pytest.approx(0.0934, abs=1e-4)
    assert P.tail(285, means, best, 0.005, 30) == pytest.approx(exact, rel=5e-4)
    assert abs(P.tail(285, means, 1e-3, 1e-4, 4000)) > 50 * exact
    assert P.tail(285, means, -0.05, 2e-4, 40_000) == pytest.approx(
        exact - 1, rel=1e-6
    )  # перейшли полюс
    normal = NormalDist(means.sum(), math.sqrt((means**2).sum()))
    assert 1 - normal.cdf(160) < 1e-7 < P.tail_exact(160, means) / 1000


def test_task_robot():
    cover = P.Cover((10, 6), 0.1, [(3, 4, 2, 4), (6.2, 7.2, 3, 5)])
    outlet, now, goal = 1 + 3j, 5 + 1j, 8.5 + 1.5j
    reach, before = cover.distances(cover.node(outlet))
    start = cover.node(now, (-1, 0))

    def cord(n):
        return np.abs(np.diff(cover.tighten(cover.path(before, n)))).sum()

    assert cord(start) == pytest.approx(math.sqrt(5) + 1 + math.sqrt(10), abs=0.01)
    assert cord(cover.node(goal, (-1, 0))) == pytest.approx(8.38, abs=0.01)
    assert cord(cover.node(goal, (0, 0))) == pytest.approx(7.76, abs=0.01)
    ends = [cover.node(goal, (i, j)) for i in (-1, 0, 1) for j in (-1, 0, 1)]
    for limit, length, winding in ((8, 11.7, (0, 0)), (9, 3.54, (-1, 0))):
        cost, _ = cover.distances(start, reach <= limit)
        end = min(ends, key=lambda n: cost[n])
        assert cost[end] == pytest.approx(length, abs=0.06)
        assert cover.winding(end) == winding
    centre = 3.5 + 3j
    over = P.turning(cover.path(before, cover.node(goal, (-1, 0))), centre)
    under = P.turning(cover.path(before, cover.node(goal, (0, 0))), centre)
    assert under - over == pytest.approx(2 * math.pi, abs=1e-6)


def test_exercises():
    assert contour_integral(np.conj, [0, 1 + 1j]) == pytest.approx(1)
    assert contour_integral(np.conj, [0, 1, 1 + 1j]) == pytest.approx(1 + 1j)
    f = lambda z: 1 / (z * z + 1)  # noqa: E731
    assert contour_integral(f, 1j + RING) == pytest.approx(np.pi)
    assert abs(contour_integral(f, 2 * RING)) < 1e-9
    g = lambda z: np.conj(np.exp(2j * z))  # noqa: E731
    assert contour_integral(g, RING) == pytest.approx(2j * np.pi * np.conj(2j), abs=1e-3)
    assert contour_integral(lambda z: np.exp(1 / z), RING) == pytest.approx(2j * np.pi)
    assert abs(contour_integral(lambda z: np.sin(z) / z, RING)) < 1e-9


@settings(deadline=None)
@given(points)
def test_loop_starts_and_ends_at_the_same_point(c):
    assume(abs(c) > 0.1)
    z = P.loop(c, 0, 50)
    assert abs(z[0]) < 1e-12 and abs(z[-1]) < 1e-12
