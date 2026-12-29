"""Шабат, ч. 1, §3: дробово-лінійні відображення, функція Жуковського, експонента, синус і тангенс, задачі
1, 5–9; діаграма Сміта, зсунута жила, цифровий фільтр, дерево на площині Лобачевського."""

import math

import numpy as np
import pytest
from hypothesis import assume, given, settings
from hypothesis import strategies as st

from mathkit.core import elementary_maps as E
from mathkit.core import mobius as M
from mathkit.core.projective import cross_ratio_affine
from mathkit.core.riemann_sphere import INF, chordal, to_sphere

part = st.floats(-3, 3)
points = st.builds(complex, part, part)
disk = st.builds(lambda r, t: r * np.exp(1j * t), st.floats(0, 0.95), st.floats(-math.pi, math.pi))
angles = st.floats(-math.pi, math.pi)
TURN = np.exp(2j * np.pi * np.arange(12) / 12)


@st.composite
def maps(draw):
    m = np.array([[draw(points), draw(points)], [draw(points), draw(points)]])
    assume(abs(np.linalg.det(m)) > 0.3)
    return m


def circle_defect(z) -> float:
    """0, якщо точки лежать на одному колі або прямій: найменше сингулярне число рівняння (4) п. 9."""
    p = to_sphere(z)
    return float(
        np.linalg.svd(p - p.mean(0), compute_uv=False)[-1]
    )  # коло на сфері — плоский переріз


# ── П. 8 ────────────────────────────────────────────────────────────────────────────────────


@given(maps(), points)
def test_bijection_of_the_sphere(m, z):
    back = M.apply(np.linalg.inv(m), M.apply(m, z))
    assert float(chordal(back, z)) < 1e-6
    assert float(chordal(M.apply(np.linalg.inv(m), M.apply(m, INF)), INF)) < 1e-6
    (a, b), (c, d) = m
    assert M.apply(np.array([[d, -b], [-c, a]]), M.apply(m, INF)) == INF or abs(c) > 0


@given(maps(), maps(), points)
def test_group_of_matrices(m, n, z):
    assert float(chordal(M.apply(m, M.apply(n, z)), M.apply(m @ n, z))) < 1e-6


def test_group_is_not_commutative():
    shift, flip = np.array([[1, 1], [0, 1]]), np.array([[0, 1], [1, 0]])
    assert M.apply(shift @ flip, 2) == 1.5
    assert M.apply(flip @ shift, 2) == pytest.approx(1 / 3)


@given(points, angles, angles)
def test_stereographic_projection_is_conformal(z, s, t):
    h = 1e-5
    u, v = (
        (to_sphere(z + h * np.exp(1j * q)) - to_sphere(z - h * np.exp(1j * q))) / (2 * h)
        for q in (s, t)
    )
    scale = 1 / (1 + abs(z) ** 2)
    assert np.linalg.norm(u) == pytest.approx(scale, rel=1e-5)  # формула (6)
    assert float(u @ v) == pytest.approx(scale**2 * math.cos(s - t), abs=1e-6)


def test_stereographic_projection_keeps_circles():
    assert circle_defect(1 + 2j + 0.7 * TURN) < 1e-12
    assert circle_defect(0.3 + (2 - 1j) * np.linspace(-4, 4, 12)) < 1e-12
    assert circle_defect(2 * TURN.real + 1j * TURN.imag) > 0.05  # еліпс — ні


def test_conformal_at_the_pole_and_at_infinity():
    m = np.array([[2, 1], [1, -3]], dtype=complex)
    (a, b), (c, d) = m
    h = 1e-6
    pole = 3
    slope = (1 / M.apply(m, pole + h) - 1 / M.apply(m, pole - h)) / (2 * h)  # W = 1/w
    assert complex(slope) == pytest.approx((b * c - a * d) / (a * pole + b) ** 2, rel=1e-5)
    slope = (M.apply(m, 1 / h) - M.apply(m, -1 / h)) / (2 * h)  # Z = 1/z
    assert complex(slope) == pytest.approx((b * c - a * d) / c**2, rel=1e-4)


@given(st.floats(0.2, 5), st.floats(-3, 3), maps())
def test_types_by_trace(size, turn, frame):
    assume(np.linalg.cond(frame) < 50)
    lam = size * np.exp(1j * turn)
    m = frame @ np.diag([lam, 1]) @ np.linalg.inv(frame)
    tau = np.trace(m) ** 2 / np.linalg.det(m)
    assert tau == pytest.approx(lam + 1 / lam + 2, rel=1e-6, abs=1e-6)
    for p in M.fixed_points(m):
        assert float(chordal(M.apply(m, p), p)) < 1e-4
    turned = frame @ np.diag([np.exp(1j * turn), 1]) @ np.linalg.inv(frame)
    if 0.1 < abs(turn):
        assert M.kind(turned, 1e-6) == "еліптичне"
        if abs(size - 1) > 0.1:
            assert M.kind(m, 1e-6) == "локсодромічне"
    if abs(size - 1) > 0.1:
        assert M.kind(frame @ np.diag([size, 1]) @ np.linalg.inv(frame), 1e-6) == "гіперболічне"
    assert M.kind(frame @ np.array([[1, 1], [0, 1]]) @ np.linalg.inv(frame), 1e-6) == "параболічне"


# ── П. 9 ────────────────────────────────────────────────────────────────────────────────────


@given(maps(), points, st.floats(0.1, 3))
def test_circles_go_to_circles(m, c, r):
    assert circle_defect(M.apply(m, c + r * TURN)) < 1e-7
    assert circle_defect(M.apply(m, c + r * (1 + 1j) * np.linspace(-2, 2, 12))) < 1e-7


@given(maps(), points, points, st.floats(0.2, 3))
def test_symmetric_points_stay_symmetric(m, z, c, r):
    assume(abs(z - c) > 0.1 and abs(abs(z - c) - r) > 0.1)
    ring = M.apply(m, c + r * np.exp(2j * np.pi * np.array([0.05, 0.4, 0.7])))
    w, v = complex(M.apply(m, z)), complex(M.apply(m, M.mirror(z, c, r)))
    # відносно кола через три точки: (v, a; b, d) спряжене з (w, a; b, d)
    std = M.to_standard(*ring)
    assert float(chordal(M.apply(std, v), np.conj(M.apply(std, w)))) < 1e-4


@given(points, st.floats(0.2, 3), points)
def test_orthogonal_circles_through_symmetric_points(c, r, z):
    assume(abs(z - c) > 0.1 and abs(abs(z - c) - r) > 0.1)
    v = complex(M.mirror(z, c, r))
    middle, side = (z + v) / 2, (v - z) * 1j
    for t in (-1.0, 0.4, 2.0):
        centre = middle + t * side
        assert abs(centre - c) ** 2 == pytest.approx(r**2 + abs(centre - z) ** 2, rel=1e-6)


# ── П. 10 ───────────────────────────────────────────────────────────────────────────────────


@given(
    st.lists(points, min_size=3, max_size=3),
    st.lists(points, min_size=3, max_size=3),
    st.integers(0, 3),
)
def test_three_points_determine_the_map(zs, ws, far):
    for t in (zs, ws):
        assume(min(abs(t[0] - t[1]), abs(t[0] - t[2]), abs(t[1] - t[2])) > 0.3)
    if far < 3:
        zs[far] = INF
        ws[(far + 1) % 3] = INF
    m = M.through(zs, ws)
    for z, w in zip(zs, ws, strict=True):
        assert float(chordal(M.apply(m, z), w)) < 1e-6


@given(maps(), points, points, points, points)
def test_cross_ratio_is_invariant(m, a, b, c, d):
    zs = [a, b, c, d]
    assume(min(abs(zs[i] - zs[j]) for i in range(4) for j in range(i)) > 0.3)
    before = complex(M.apply(M.to_standard(a, b, c), d))
    ws = [complex(M.apply(m, z)) for z in zs]
    assert float(chordal(M.apply(M.to_standard(*ws[:3]), ws[3]), before)) < 1e-4
    ring = complex(M.apply(M.to_standard(1, 1j, -1), np.exp(2.2j)))
    assert abs(ring.imag) < 1e-12  # чотири точки кола ⇔ відношення дійсне
    x = (0.3, 1.1, 2.0, 5.0)
    assert complex(M.apply(M.to_standard(*x[:3]), x[3])).real in [
        pytest.approx(cross_ratio_affine(*(x[i] for i in o)))
        for o in ((3, 2, 0, 1), (0, 1, 3, 2), (3, 2, 1, 0), (2, 3, 0, 1))
    ]


@given(disk, angles, disk, points, st.floats(0.05, 3))
def test_disk_and_half_plane(a, turn, z, p, height):
    m = M.disk_map(a, turn)
    assert abs(M.apply(m, z)) < 1
    assert abs(M.apply(m, np.exp(1j * turn))) == pytest.approx(1)
    assert abs(M.apply(m, a)) < 1e-9
    n = M.half_plane_to_disk(complex(p.real, height), turn)
    assert abs(M.apply(n, complex(p.imag, 0.3))) < 1
    assert abs(M.apply(n, p.imag)) == pytest.approx(1)
    assert complex(M.apply(n, INF)) == pytest.approx(np.exp(1j * turn))


# ── П. 11 ───────────────────────────────────────────────────────────────────────────────────


def test_power_multiplies_angles():
    r = 1e-3 * np.exp(1j * np.array([0.2, 0.5]))
    for n in (2, 3, 5):
        w = r**n
        assert np.angle(w[1] / w[0]) == pytest.approx(0.3 * n)
    assert np.exp(2j * np.pi / 5) ** 5 == pytest.approx(1)


@given(points)
def test_zhukovsky_glues_inverse_points(z):
    assume(abs(z) > 0.1)
    assert E.zhukovsky(z) == pytest.approx(E.zhukovsky(1 / z))
    w = complex(E.zhukovsky(z))
    assume(abs(w + 1) > 1e-3 and abs(z + 1) > 1e-3)
    assert (w - 1) / (w + 1) == pytest.approx(((z - 1) / (z + 1)) ** 2, rel=1e-6, abs=1e-9)


@given(st.floats(1.05, 6), angles)
def test_zhukovsky_ellipses_and_inverse(r, t):
    z = r * np.exp(1j * t)
    w = complex(E.zhukovsky(z))
    assert abs(w - 1) + abs(w + 1) == pytest.approx(r + 1 / r)  # фокуси ±1, велика вісь
    assert abs(abs(w - 1) - abs(w + 1)) == pytest.approx(2 * abs(math.cos(t)), abs=1e-9)
    assert complex(E.zhukovsky_outer(w)) == pytest.approx(z, rel=1e-6)


def test_zhukovsky_circle_becomes_an_arc():
    c = 0.7j  # коло через ±1
    w = E.zhukovsky(c + abs(1 - c) * np.exp(1j * np.linspace(0, 2 * np.pi, 400, endpoint=False)))
    assert circle_defect(w) < 1e-12
    slope = lambda f, h: np.angle(f(1 + h) - f(1))  # noqa: E731
    lift = [slope(E.zhukovsky, 1e-4 * np.exp(1j * t)) for t in (0.3, 0.8)]
    assert lift[1] - lift[0] == pytest.approx(2 * 0.5, abs=1e-3)  # кути в 1 подвоюються


# ── П. 12 і 13 ──────────────────────────────────────────────────────────────────────────────


@given(points, points, st.integers(-3, 3))
def test_exponential_adds_and_repeats(z, w, n):
    assert np.exp(z + w) == pytest.approx(np.exp(z) * np.exp(w))
    assert np.exp(z + 2j * np.pi * n) == pytest.approx(np.exp(z))
    assert abs(np.exp(z)) == pytest.approx(math.exp(z.real))
    assert abs((1 + z / 1e7) ** 1e7 - np.exp(z)) < 1e-4 * math.exp(z.real) + 1e-6


@given(part, part)
def test_misprints_in_trigonometry(x, y):
    z = complex(x, y)
    right = math.cos(x) * math.cosh(y) - 1j * math.sin(x) * math.sinh(y)
    assert np.cos(z) == pytest.approx(right)
    assert abs(np.cos(z)) == pytest.approx(math.hypot(math.cos(x), math.sinh(y)))
    assert abs(np.sin(z)) == pytest.approx(math.hypot(math.sin(x), math.sinh(y)))
    if abs(np.cos(z)) > 1e-3:
        ratio = (math.sin(x) ** 2 + math.sinh(y) ** 2) / (math.cos(x) ** 2 + math.sinh(y) ** 2)
        assert abs(np.tan(z)) == pytest.approx(math.sqrt(ratio), rel=1e-6, abs=1e-9)


def test_misprints_are_visible_at_one_point():
    z = 1 + 1j
    printed = math.cos(1) * math.cosh(1) + 1j * math.sin(1) * math.sinh(1)
    assert abs(np.cos(z) - printed) > 1.9
    assert abs(np.tan(0.1)) < 0.11  # надрукована формула (7) дала б ≈ 10
    assert math.sqrt(math.cos(0.1) ** 2 / math.sin(0.1) ** 2) > 9.9


@given(st.floats(-1.55, 1.55), st.floats(0.02, 3))
def test_sine_and_tangent_chains(x, y):
    z = complex(x, y)
    w = complex(E.chain(*E.sine_steps())(z))
    assert w == pytest.approx(np.sin(z), rel=1e-9) and w.imag > 0  # півсмуга → верхня півплощина
    assert np.arcsin(w) == pytest.approx(z, abs=1e-5)
    s = complex(x / 2, y)
    v = complex(E.chain(*E.tangent_steps())(s))
    assert v == pytest.approx(np.tan(s), rel=1e-9, abs=1e-12) and abs(v) < 1


# ── Задачі Шабата ───────────────────────────────────────────────────────────────────────────


@given(points, points)
def test_split_numbers(z, w):
    p = complex(E.split_product(z, w))
    assert p.real == pytest.approx(z.real * w.real + z.imag * w.imag, abs=1e-9)
    assert p.imag == pytest.approx(z.real * w.imag + z.imag * w.real, abs=1e-9)
    assert E.split_modulus(p) == pytest.approx(E.split_modulus(z) * E.split_modulus(w), abs=1e-6)
    assert E.split_product(1 + 1j, 1 - 1j) == 0  # дільники нуля
    e = E.split_lift(np.exp, z)
    assert e == pytest.approx(
        math.exp(z.real) * (math.cosh(z.imag) + 1j * math.sinh(z.imag)), rel=1e-9
    )
    s = E.split_lift(np.sin, z)
    assert s == pytest.approx(
        math.sin(z.real) * math.cos(z.imag) + 1j * math.cos(z.real) * math.sin(z.imag), abs=1e-12
    )


def test_split_derivative_needs_a_neighbourhood():
    # у координатах p, q: f = (q², 0) диференційовна в нулі з нульовою похідною, а відношення Δf/Δz — q²/p
    ratios = [q * q / p for q, p in ((1e-3, 1e-3), (1e-3, 1e-6), (1e-3, 1e-8))]
    assert ratios == pytest.approx([1e-3, 1, 100])


def test_convexity_criterion():
    t = np.linspace(0, 2 * np.pi, 4001)[:-1]
    f1, f2 = (lambda z: 2 * z + 1), (lambda z: 0 * z + 2)
    speed = E.curve_turning(f1, f2, 1, t)
    assert speed.min() == pytest.approx(5 / 3, rel=1e-5)  # умова виконана
    assert speed.mean() == pytest.approx(2)  # але дотична робить два оберти
    a, b = np.exp(2j * np.pi / 3), np.exp(-2j * np.pi / 3)
    assert a * a + a == pytest.approx(b * b + b)  # крива z² + z перетинає себе
    assert E.curve_turning(
        lambda z: 1 + 0.4 * z, lambda z: 0 * z + 0.4, 1, t
    ).mean() == pytest.approx(1)


@given(angles, st.floats(0, math.pi), angles, points, points)
def test_rotations_of_the_sphere(p, q, s, z, w):
    a, b = math.cos(q) * np.exp(1j * p), math.sin(q) * np.exp(1j * s)
    m = np.array([[a, b], [-np.conj(b), np.conj(a)]])
    assert float(chordal(M.apply(m, z), M.apply(m, w))) == pytest.approx(
        float(chordal(z, w)), abs=1e-6
    )


@given(points, points, st.floats(0.05, 3), st.floats(0.05, 3))
def test_half_plane_automorphisms(p, q, h, k):
    m = np.array([[p.real, p.imag], [q.real, q.imag]])
    assume(np.linalg.det(m) > 0.1)
    assert M.apply(m, complex(q.imag, h)).imag > 0
    zs = [complex(M.apply(m, complex(t, k * (t + 2)))) for t in (-1, 0.5, 2)]
    assert min(z.imag for z in zs) > 0


@given(disk, disk, disk, disk, angles)
def test_poincare_distance(x, y, z, a, turn):
    d = M.hyperbolic_distance
    assert d(x, z) <= d(x, y) + d(y, z) + 1e-7
    m = M.disk_map(a, turn)
    assert float(d(M.apply(m, x), M.apply(m, y))) == pytest.approx(float(d(x, y)), abs=1e-5)


def test_poincare_lines_and_circles():
    x, y = 0.3 + 0.2j, -0.1 + 0.6j
    c, r = M.hyperbolic_line(x, y)
    assert abs(c) ** 2 == pytest.approx(1 + r * r)
    assert abs(x - c) == pytest.approx(r)
    m = M.disk_map(x)
    mid = complex(M.apply(np.linalg.inv(m), 0.4 * M.apply(m, y)))
    d = M.hyperbolic_distance
    assert abs(mid - c) == pytest.approx(r)
    assert d(x, mid) + d(mid, y) == pytest.approx(float(d(x, y)))
    ring = M.apply(np.linalg.inv(m), 0.5 * TURN)
    assert np.ptp(d(x, ring)) < 1e-12 and circle_defect(ring) < 1e-12


def test_rearrangement_reaches_the_line():
    n = np.arange(1, 200_001)
    terms = (-1.0) ** n * (1 / np.sqrt(n) + 1j / n**1.5)
    height = np.cumsum(terms)[-1].imag
    for goal in (-1.0, 0.7):
        s = E.rearrange_to(terms, goal, 2000)[-1]
        assert s.real == pytest.approx(goal, abs=0.1)
        assert s.imag == pytest.approx(height, abs=0.02)


# ── Застосування і практичні задачі ─────────────────────────────────────────────────────────


def test_app_recurrence_is_a_matrix_product():
    rng = np.random.default_rng(3)
    steps = rng.uniform(0.2, 2, (64, 2, 2)) + np.array([[1, 0], [0, 1]])
    x = 0.7
    for m in steps:
        x = (m[0, 0] * x + m[0, 1]) / (m[1, 0] * x + m[1, 1])
    level = list(steps)
    while len(level) > 1:  # попарно, як у дереві відрізків
        level = [b @ a for a, b in zip(level[::2], level[1::2], strict=True)]
    assert complex(M.apply(level[0], 0.7)) == pytest.approx(x)


@pytest.mark.parametrize("n", [2, 3, 7])
def test_app_chebyshev_is_a_power_in_disguise(n):
    z = 1.3 * np.exp(0.7j)
    assert np.polynomial.chebyshev.chebval(E.zhukovsky(z), [0] * n + [1]) == pytest.approx(
        E.zhukovsky(z**n)
    )


def test_app_chebyshev_rate():
    c = np.polynomial.chebyshev.chebinterpolate(lambda x: 1 / (1 + 25 * x * x), 200)
    rate = (abs(c[40]) / abs(c[80])) ** (1 / 40)
    assert rate == pytest.approx(abs(E.zhukovsky_outer(0.2j)), rel=1e-3)
    assert rate == pytest.approx(1.2198, abs=1e-3)


def test_task_smith():
    load = 25 - 50j
    assert abs(M.reflection(load / 50)) ** 2 == pytest.approx(5 / 13)
    ell, c = M.l_match(load, 50, 1e8)
    assert ell == pytest.approx(119.4e-9, rel=1e-3) and c == pytest.approx(31.83e-12, rel=1e-3)
    omega = 2 * math.pi * 1e8
    total = 1 / (1 / (load + 1j * omega * ell) + 1j * omega * c)
    assert total == pytest.approx(50)
    assert M.reflection(1 / (0.5 - 1j)) == pytest.approx(-M.reflection(0.5 - 1j))
    assert abs(M.reflection(1j * 3)) == pytest.approx(1)


def test_task_cable():
    p, q = M.common_mirror_points(10, 2, 5)
    assert p == pytest.approx(5.288, abs=1e-3) and q == pytest.approx(18.912, abs=1e-3)
    ring = np.array([10 * TURN, 5 + 2 * TURN])
    size = np.abs((ring - p) / (ring - q))
    assert np.ptp(size, axis=1).max() < 1e-12
    modulus = M.cable_modulus(10, 2, 5)
    assert (
        math.log(size[0, 0] / size[1, 0])
        == pytest.approx(modulus)
        == pytest.approx(1.3024, abs=1e-4)
    )
    assert math.log(5) / modulus == pytest.approx(1.236, abs=1e-3)
    field = (1 / (7 - p) - 1 / (7 - q)) / modulus
    assert field * 2 * math.log(5) == pytest.approx(1.651, abs=1e-3)


@given(st.floats(0.01, 5), st.floats(-20, 20))
def test_task_filter(damp, freq):
    assert abs(M.bilinear(complex(-damp, freq), 1.0)) < 1
    assert abs(M.bilinear(1j * freq, 1.0)) == pytest.approx(1)
    assert M.bilinear(1j * freq, 1.0) == pytest.approx(np.exp(2j * math.atan(freq / 2)))
    b, a = M.low_pass(2500, 8000)
    assert (b, a) == (pytest.approx(0.5995, abs=1e-4), pytest.approx(-0.1989, abs=1e-4))
    assert M.gain(b, a, 2500, 8000) == pytest.approx(math.sqrt(0.5))
    moved = 8000 / math.pi * math.atan(math.pi * 2500 / 8000)
    assert moved == pytest.approx(1976.6, abs=0.1)
    assert M.gain(*M.low_pass(2500, 8000, False), moved, 8000) == pytest.approx(math.sqrt(0.5))
    assert abs(1 + complex(-0.1, 1.5)) > 1  # наївна заміна: стійкий полюс вийшов з круга


@settings(deadline=None)
@given(st.integers(3, 12))
def test_task_tree(degree):
    edge = M.tree_edge(degree)
    turn = math.pi - 2 * math.pi / degree
    assert M.kind(M.stride(edge, turn), 1e-9) == "параболічне"
    assert M.kind(M.stride(0.95 * edge, turn)) == "еліптичне"
    assert M.kind(M.stride(1.05 * edge, turn)) == "гіперболічне"
    assert M.tree_edge(4) == pytest.approx(2 * math.log(1 + math.sqrt(2)))
    n = np.arange(1, 40)
    deep = np.tanh(n * M.tree_edge(4) / 2)
    assert n[deep < 1].max() == 21


def test_exercises():
    half = lambda z: ((1 + z) / (1 - z)) ** 2  # noqa: E731
    r, t = np.meshgrid(np.linspace(0.05, 0.98, 9), np.linspace(0.05, 3.09, 9))
    assert (half(r * np.exp(1j * t)).imag > 0).all()
    w = 1 / (TURN - 2)
    assert np.abs(w + 2 / 3) == pytest.approx(1 / 3)
    z = 1j * math.log(2 + math.sqrt(3))
    assert np.cos(z) == pytest.approx(2) == pytest.approx(np.cos(-z))


@given(points, angles)
def test_inversion_is_anticonformal(z, t):
    assume(abs(z) > 0.3)
    h = 1e-5 * np.exp(1j * t)
    slope = (M.mirror(z + h, 0, 1) - M.mirror(z - h, 0, 1)) / (2 * h)
    assert slope == pytest.approx(-np.exp(-2j * t) / np.conj(z) ** 2, rel=1e-4)
    assert float(np.abs(slope)) == pytest.approx(1 / abs(z) ** 2, rel=1e-4)
