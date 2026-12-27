"""Шварц, т. 2, гл. VI §8: інтеграли по циклах, індекс, степінь відображення та застосування."""

import itertools
import math

import numpy as np
import pytest
from hypothesis import assume, given, settings
from hypothesis import strategies as st

from mathkit.core import cycle_index as C

T = np.linspace(0, 2 * np.pi, 1200, endpoint=False)
small = st.floats(-0.3, 0.3)


def curve(seed, terms=4):
    rng = np.random.default_rng(seed)
    z = sum(
        (rng.normal() + 1j * rng.normal()) * np.exp(1j * k * T) / (1 + abs(k))
        for k in range(-terms, terms + 1)
    )
    return np.stack([z.real, z.imag], axis=1)


def far(c, a):
    return np.min(np.linalg.norm(c - a, axis=1))


# ── Теореми 41, 45, 49, 64 ─────────────────────────────────────────────────────────────────


def loop(w, c):
    """Інтеграл 1-форми по замкненій ламаній: правило середньої точки."""
    d = np.roll(c, -1, axis=0) - c
    return float(np.sum(w(c + d / 2) * d))


def angle_form(a):
    def w(p):
        q = p - a
        return np.stack([-q[:, 1], q[:, 0]], axis=1) / np.sum(q**2, axis=1)[:, None]

    return w


def test_thm41_exact_form():
    w = lambda p: np.stack([2 * p[:, 0] * p[:, 1], p[:, 0] ** 2], axis=1)  # noqa: E731  d(x²y)
    assert all(abs(loop(w, curve(s))) < 2e-3 for s in range(5))


@given(st.integers(0, 400))
@settings(max_examples=40, deadline=None)
def test_thm64_residues(seed):
    points = np.array([[0.4, 0.1], [-0.5, 0.3], [0.1, -0.6]])
    weights = (2.0, -1.5, 0.7)
    c = curve(seed)
    assume(all(far(c, a) > 0.08 for a in points))

    def w(p):
        return sum(r * angle_form(a)(p) for r, a in zip(weights, points, strict=True)) + np.cos(p)

    expected = sum(
        2 * math.pi * r * C.curve_index(c, a) for r, a in zip(weights, points, strict=True)
    )
    assert loop(w, c) == pytest.approx(expected, abs=0.02)


# ── Теорема 58 ─────────────────────────────────────────────────────────────────────────────


@pytest.mark.parametrize("n", [2, 3, 4, 5])
def test_thm58_solid_angle(n):
    # замкненість: дивергенція поля x/|x|^N нульова
    rng = np.random.default_rng(n)
    x = rng.normal(size=n)
    h, f = 1e-5, lambda y: y / np.linalg.norm(y) ** n
    assert (
        abs(sum((f(x + h * e)[i] - f(x - h * e)[i]) / (2 * h) for i, e in enumerate(np.eye(n))))
        < 1e-6
    )
    # на сфері радіуса R форма — площа, поділена на R^(N−1)
    q, _ = np.linalg.qr(np.column_stack([x, rng.normal(size=(n, n - 1))]))
    q *= np.sign(q[:, 0] @ x)
    frame = q[:, 1:].T * np.array([math.copysign(1, np.linalg.det(q))] + [1] * (n - 2))[:, None]
    assert C.solid_angle(x, frame) == pytest.approx(np.linalg.norm(x) ** (1 - n))
    assert [round(C.sphere_area(k), 6) for k in (1, 2, 3)] == [
        2,
        round(2 * math.pi, 6),
        round(4 * math.pi, 6),
    ]


def ellipsoid(n=40, stretch=(1.0, 0.7, 1.4)):
    u = np.linspace(0, np.pi, n)
    v = np.linspace(0, 2 * np.pi, n, endpoint=False)
    uu, vv = np.meshgrid(u, v, indexing="ij")
    p = np.stack([np.sin(uu) * np.cos(vv), np.sin(uu) * np.sin(vv), np.cos(uu)], axis=-1) * stretch
    return C.grid_triangles(p, (False, True))


@given(st.tuples(st.floats(-2, 2), st.floats(-2, 2), st.floats(-2, 2)))
@settings(max_examples=60, deadline=None)
def test_thm63_two_regions(a):
    value = sum((x / s) ** 2 for x, s in zip(a, (1.0, 0.7, 1.4), strict=True))
    assume(abs(value - 1) > 0.05)
    assert C.surface_index(ellipsoid(), a) == pytest.approx(1 if value < 1 else 0, abs=1e-9)


# ── Індекс: теореми 61–63 ──────────────────────────────────────────────────────────────────


@given(st.integers(0, 500), st.floats(-1, 1), st.floats(-1, 1), st.floats(0, 6))
@settings(max_examples=80, deadline=None)
def test_thm63_ray(seed, x, y, angle):
    c = curve(seed)
    assume(far(c, (x, y)) > 0.03)
    assert C.ray_index(c, (x, y), angle) == C.curve_index(c, (x, y))


@given(st.integers(0, 300), st.integers(0, 300))
@settings(max_examples=60, deadline=None)
def test_thm62_and_68_leash(seed, other):
    c = curve(seed)
    room = np.linalg.norm(c, axis=1)
    assume(room.min() > 0.05)
    k = curve(other)
    k = 0.95 * k / np.linalg.norm(k, axis=1).max() * room[:, None]  # |K(x)| < |H(x) − a|
    assert C.curve_index(c + k) == C.curve_index(c)


def test_homologous_not_homotopic():
    # комутатор двох петель: обидва індекси нульові (але петля не стягується — §10.02 алгебри)
    t = np.linspace(0, 2 * np.pi, 300, endpoint=False)
    left = np.stack([-1 + np.cos(t), np.sin(t)], axis=1)
    right = np.stack([1 - np.cos(t), -np.sin(t)], axis=1)
    word = np.vstack([left, right, left[::-1], right[::-1]])
    for a in ((-1.0, 0.0), (1.0, 0.0)):
        assert abs(C.curve_index(left, a)) + abs(C.curve_index(right, a)) == 1
        assert C.curve_index(word, a) == 0


# ── Степінь: теореми 65–69 ─────────────────────────────────────────────────────────────────


def test_degree_counts_preimages():
    square = lambda x, y: (x**2 - y**2 - 0.2, 2 * x * y - 0.1)  # noqa: E731
    assert C.box_degree(square, (-2, 2, -2, 2)) == 2
    fold = lambda x, y: (x**2 - 1, y)  # noqa: E731
    assert C.box_degree(fold, (-2, 2, -2, 2)) == 0  # два прообрази з протилежними знаками
    assert [C.box_degree(fold, b) for b in ((0, 2, -1, 1), (-2, 0, -1, 1))] == [1, -1]


@given(st.integers(1, 6), st.integers(0, 100))
@settings(max_examples=40, deadline=None)
def test_cor68_dalembert(m, seed):
    rng = np.random.default_rng(seed)
    p = np.concatenate([[1], rng.normal(size=m) + 1j * rng.normal(size=m)])
    z = np.polyval(p, (2 + np.abs(p).sum()) * np.exp(1j * T))
    assert C.curve_index(np.stack([z.real, z.imag], axis=1)) == m


def test_cor68_brouwer():
    # x − f(x) на колі робить один оберт, хоч яке f: B → B
    circle = np.stack([np.cos(T), np.sin(T)], axis=1)
    for seed in range(20):
        k = curve(seed)
        f = 0.99 * k / np.linalg.norm(k, axis=1).max()
        assert C.curve_index(circle - f) == 1


def test_thm69_antipode():
    s = ellipsoid(stretch=(1, 1, 1))
    assert C.surface_index(s) == pytest.approx(1)
    assert C.surface_index(-s) == pytest.approx(-1)  # N = 3
    circle = np.stack([np.cos(T), np.sin(T)], axis=1)
    assert C.curve_index(-circle) == 1  # N = 2


@pytest.mark.parametrize("seed", range(6))
def test_thm69_zeros_sum_to_two(seed):
    rng = np.random.default_rng(seed)
    field = C.tangent_field(rng.normal(size=(3, 3)), rng.normal(size=3))
    zeros = C.sphere_zeros(field, rng, 200)
    assert len(zeros) >= 2
    assert sum(C.zero_index(field, p, 1e-3) for p in zeros) == 2


def test_skyrmion_degree():
    # вузли r = tan(φ/2) доходять майже до нескінченності
    a = np.linspace(0, 2 * np.pi, 60, endpoint=False)
    r = np.tan(np.linspace(1e-4, np.pi - 1e-4, 60) / 2)
    rr, aa = np.meshgrid(r, a, indexing="ij")
    for helicity in (0.0, 1.0, math.pi / 2):
        n = C.skyrmion(rr * np.cos(aa), rr * np.sin(aa), helicity)
        assert abs(C.surface_index(C.grid_triangles(n, (False, True)))) == pytest.approx(
            1, abs=1e-6
        )


# ── Задачі ─────────────────────────────────────────────────────────────────────────────────


def test_task_chern():
    for m, expected in ((-3, 0), (-1.2, 1), (-0.3, 1), (0.4, -1), (1.7, -1), (2.5, 0)):
        assert C.chern(m) == pytest.approx(expected, abs=1e-9)
        # підрахунок прообразів променя вздовж осі: чотири точки зі знаками
        assert expected == (m + 2 > 0) - 2 * (m > 0) + (m - 2 > 0)


def test_task_chern_edge():
    # у щілині стрічки: |C| мод на кожному краю
    for m, count in ((-3, 0), (-1.0, 1), (1.0, 1), (3.0, 0)):
        crossings = 0
        ks = np.linspace(-np.pi, np.pi, 81) + 0.013
        last = None
        for k in ks:
            e, low = C.ribbon(m, k, 20)
            mid = [(x, w) for x, w in zip(e, low, strict=True) if abs(x) < 0.5 and w > 0.8]
            if mid and last is not None and mid[0][0] * last < 0:
                crossings += 1
            last = mid[0][0] if mid else None
        assert crossings == count


@pytest.mark.parametrize("seed", range(5))
def test_task_vortices(seed):
    psi = C.random_wave(np.random.default_rng(seed))
    q = C.vortices(psi)
    assert set(np.unique(q)) == {-1, 0, 1}
    assert q.sum() == C.rim_winding(psi)
    assert (q != 0).sum() > 10


def test_task_roots():
    out, kept = C.isolate_zeros(C.waves, (-2.2, 2.3, -2.25, 2.2), 1 + 1.6 * 1.5, 7)
    # Ньютон з густої сітки
    roots = set()
    for x, y in itertools.product(np.linspace(-2.2, 2.2, 23), repeat=2):
        p = np.array([x, y])
        for _ in range(60):
            f = np.array(C.waves(*p))
            jac = np.array([[-2.4 * math.cos(1.5 * p[0]), 1], [1, -2.4 * math.cos(1.5 * p[1])]])
            if abs(np.linalg.det(jac)) < 1e-9:
                break
            p = p - np.linalg.solve(jac, f)
        if np.hypot(*C.waves(*p)) < 1e-10 and np.abs(p).max() < 2.2:
            roots.add(tuple(np.round(p, 6) + 0.0))
    inside = lambda c, r: c[0] <= r[0] <= c[1] and c[2] <= r[1] <= c[3]  # noqa: E731
    for r in roots:
        assert not any(inside(c, r) for c in out)
        assert any(inside(c, r) and d != 0 for c, d in kept)
    assert C.box_degree(C.waves, (-2.2, 2.3, -2.25, 2.2), 400) == sum(d for _, d in kept)
    assert sum(d != 0 for _, d in kept) == len(roots) == 7


@pytest.mark.parametrize("n", [3, 4, 5])
def test_task_toric(n):
    d1, d2 = C.torus_boundaries(n)
    assert not (d1 @ d2 % 2).any()
    cycles = 2 * n * n - C.rank2(d1)
    assert C.rank2(d1) == C.rank2(d2) == n * n - 1
    assert cycles - C.rank2(d2) == 2  # два захищені кубіти
    assert C.shortest_loop(n) == n
    for face in d2.T:
        assert C.holonomy(face, n) == (0, 0)
    straight = np.zeros(2 * n * n, int)
    straight[[i * n for i in range(n)]] = 1
    assert not (d1 @ straight % 2).any() and C.holonomy(straight, n) == (1, 0)
    assert C.rank2(np.column_stack([d2, straight])) == C.rank2(d2) + 1  # не межа
