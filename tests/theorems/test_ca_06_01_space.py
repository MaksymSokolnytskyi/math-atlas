"""Шабат, ч. 2, §1: комплексна структура, прямі, проєктивний простір, куля й полікруг, області Рейнхарта, Гартогса й трубчасті;
набори поворотів, піки сигналу, відновлення фаз, невідомий канал."""

import math

import numpy as np
import pytest
from hypothesis import assume, given, settings
from hypothesis import strategies as st

from mathkit.core import complex_space as C

part = st.floats(-2, 2, allow_subnormal=False)  # q/|q| для |q| ~ 10⁻³²⁰ не порахувати
number = st.builds(complex, part, part)
vector = st.lists(number, min_size=2, max_size=2).map(np.array)


def _real(z):
    return np.concatenate([z.real, z.imag])


# ── П. 1 ────────────────────────────────────────────────────────────────────────────────────


@given(vector)
def test_multiplication_by_i(z):
    assert np.allclose(C.times_i(_real(z)), _real(1j * z))
    assert np.allclose(C.times_i(C.times_i(_real(z))), -_real(z))
    assert abs(C.times_i(_real(z)) @ _real(z)) < 1e-9


@given(vector)
def test_analytic_planes(w):
    assume(np.linalg.norm(w) > 0.1)
    assert C.is_analytic([_real(w), _real(1j * w)])
    e = np.eye(4)
    assert C.is_analytic(e[[1, 3]]) and not C.is_analytic(e[[2, 3]])  # z₁ = 0 проти x₁ = x₂ = 0
    assert C.holomorphy_angle(_real(w), _real(1j * w)) == pytest.approx(0, abs=1e-6)
    assert C.holomorphy_angle(e[0], e[1]) == pytest.approx(math.pi / 2)


def test_generic_plane_is_not_analytic():
    rng = np.random.default_rng(0)
    angles = [C.holomorphy_angle(*rng.normal(size=(2, 4))) for _ in range(4000)]
    assert min(angles) > 0
    assert np.mean(np.cos(angles)) == pytest.approx(
        0.5, abs=0.02
    )  # cos кута розподілений рівномірно


@given(st.lists(number, min_size=1, max_size=8))
def test_two_metrics(z):
    z = np.array(z)
    rho, e = np.abs(z).max(), np.linalg.norm(z)
    assert rho <= e + 1e-12 and e <= math.sqrt(len(z)) * rho + 1e-12


@given(vector, st.floats(0, 6.28), st.floats(0.1, 3))
def test_points_of_projective_line(z, t, k):
    assume(np.linalg.norm(z) > 0.1)
    p = C.hopf(*z)
    assert np.linalg.norm(p) == pytest.approx(1)
    assert np.allclose(C.hopf(*(k * np.exp(1j * t) * z)), p)
    assert C.overlap(C.lift(p), z) == pytest.approx(1, abs=1e-6)


@given(vector, vector)
def test_overlap_is_angle_on_the_sphere(a, b):
    assume(min(np.linalg.norm(a), np.linalg.norm(b)) > 0.1)
    assert C.overlap(a, b) ** 2 == pytest.approx((1 + C.hopf(*a) @ C.hopf(*b)) / 2, abs=1e-9)


def test_fibres_are_linked():
    """Кола двох різних прямих зчеплені рівно один раз (інтеграл Гаусса)."""
    n = 400
    t = np.exp(2j * np.pi * np.arange(n) / n)
    a, b = (
        C.stereo(u[0] * t, u[1] * t).T for u in (C.lift((0.3, 0.2, 0.9)), C.lift((-0.5, 0.4, 0.6)))
    )
    da, db = (np.roll(c, -1, 0) - np.roll(c, 1, 0) for c in (a, b))
    gap = a[:, None] - b[None]
    cross = np.cross(da[:, None] / 2, db[None] / 2)
    link = (gap * cross).sum(-1) / np.linalg.norm(gap, axis=-1) ** 3
    assert abs(link.sum() / (4 * math.pi)) == pytest.approx(1, abs=1e-3)


# ── П. 2 ────────────────────────────────────────────────────────────────────────────────────


@settings(deadline=None)
@given(vector, vector)
def test_line_meets_ball_in_a_disc(a, w):
    assume(np.linalg.norm(w) > 0.2)
    found = C.line_in_ball(a, w)
    x, y = np.meshgrid(np.linspace(-3, 3, 41), np.linspace(-3, 3, 41))
    q = (x + 1j * y).ravel()
    size = (np.abs(a[0] + w[0] * q) ** 2 + np.abs(a[1] + w[1] * q) ** 2) - 1
    clear = np.abs(size) > 1e-9
    if found is None:
        assert (size[clear] > 0).all()
    else:
        c, r = found
        assert ((np.abs(q - c) < r) == (size < 0))[clear].all()


def test_ball_in_polydisc():
    rng = np.random.default_rng(1)
    for n in (1, 2, 3, 4):
        r = np.sqrt(rng.uniform(size=(200000, n)))
        assert (r**2).sum(1).__lt__(1).mean() == pytest.approx(C.ball_share(n), abs=0.004)
    assert C.ball_share(10) == pytest.approx(2.8e-7, rel=0.02)


def test_skeleton_lies_on_the_sphere():
    t = np.exp(1j * np.random.default_rng(2).uniform(0, 6.28, (50, 2)))
    assert np.allclose(np.linalg.norm(t, axis=1), math.sqrt(2))
    z = np.random.default_rng(3).uniform(size=(500, 2)) * t[:1]
    z = z / np.abs(z).max(1)[:, None]  # точки межі бікруга
    assert (np.linalg.norm(z, axis=1) >= 1 - 1e-12).all() and (
        np.linalg.norm(z, axis=1) <= math.sqrt(2) + 1e-12
    ).all()


def test_log_images():
    """Експонента переводить трубчасту область в область Рейнхарта; куля в логарифмах опукла, кутник Гартогса — ні."""
    rng = np.random.default_rng(4)
    a, b = rng.normal(size=(2, 4000, 2)) - 1
    ball = lambda p: np.exp(2 * p).sum(-1) < 1  # noqa: E731

    def corner(p):
        return (
            (p[..., 0] < 0)
            & (p[..., 1] < 0)
            & ((p[..., 1] < math.log(0.35)) | (p[..., 0] > math.log(0.6)))
        )

    for inside, convex in ((ball, True), (corner, False)):
        both = inside(a) & inside(b)
        assert inside((a + b)[both] / 2).all() == convex


# ── Задачі ──────────────────────────────────────────────────────────────────────────────────


def test_task_turns():
    step = math.radians(7.5)
    assert 8 * math.pi**2 / step**3 == pytest.approx(35200, rel=0.01)
    even, naive = C.fibre_grid(768, 48), C.euler_grid(step)
    assert (len(even), len(naive)) == (36864, 57600)
    assert np.allclose(np.linalg.norm(even, axis=1), 1)
    probes = C.random_rotations(1500, np.random.default_rng(0))
    a, b = (np.degrees(C.nearest_angle(g, probes)) for g in (even, naive))
    assert a.max() < 6 and a.max() < b.max() and a.mean() < 1.1 * b.mean()


def test_task_peaks():
    n = 2048
    assert 10 * math.log10(n) == pytest.approx(33.1, abs=0.05)
    assert C.envelope(np.ones(n)).max() == pytest.approx(n)
    assert 10 * math.log10(C.peak_level(2.8 * n, 1e-3)) == pytest.approx(11.9, abs=0.05)
    rng = np.random.default_rng(0)
    top = np.concatenate(
        [
            C.envelope(np.exp(2j * np.pi * rng.integers(4, size=(200, n)) / 4)).max(1)
            for _ in range(4)
        ]
    )
    assert np.median(10 * np.log10(top)) == pytest.approx(
        10 * math.log10(C.peak_level(2.8 * n, 0.5)), abs=0.15
    )


def test_task_phases():
    n = 64
    y, x = np.mgrid[:n, :n]
    picture = ((x > 20) & (x < 30) & (y > 18) & (y < 42)) * 0.9 + (
        (x > 28) & (x < 44) & (y > 34) & (y < 41)
    ) * 0.5
    support = picture > 0
    for _ in range(2):
        support = (
            support
            | np.roll(support, 1, 0)
            | np.roll(support, -1, 0)
            | np.roll(support, 1, 1)
            | np.roll(support, -1, 1)
        )
    moduli = np.abs(np.fft.fft2(picture))
    done, history, _ = C.recover(moduli, support, 500, 1)
    miss = min(
        np.linalg.norm(np.roll(done, (i, j), (0, 1)) - picture)
        for i in range(-3, 4)
        for j in range(-3, 4)
    )
    assert miss < 0.02 * np.linalg.norm(picture) and history[-1] < 0.05 * history[0]
    f = np.fft.fft2(picture)
    keep_phase, keep_size = [], []
    for seed in range(8):
        g = np.fft.fft2(np.random.default_rng(seed).uniform(size=picture.shape))
        for bag, size, phase in ((keep_phase, g, f), (keep_size, f, g)):
            q = np.fft.ifft2(np.abs(size) * np.exp(1j * np.angle(phase))).real
            bag.append(np.corrcoef(q.ravel(), picture.ravel())[0, 1])
    assert np.mean(keep_phase) > 0.25 and abs(np.mean(keep_size)) < 0.1  # картинку несуть фази


@given(vector, st.floats(0.1, 2))
def test_projection_onto_circle(z, r):
    for q in z:
        near = abs(q - r * (q / abs(q) if q else 1))
        assert near == pytest.approx(abs(abs(q) - r)) and all(
            near <= abs(q - r * np.exp(1j * t)) + 1e-12 for t in np.linspace(0, 6, 20)
        )


def test_task_lines():
    square = [C.overlap(a, b) ** 2 for i, a in enumerate(C.SQUARE) for b in C.SQUARE[:i]]
    tetra = [C.overlap(a, b) ** 2 for i, a in enumerate(C.TETRA) for b in C.TETRA[:i]]
    assert max(square) == pytest.approx(0.5) and tetra == pytest.approx([1 / 3] * 6)
    rng = np.random.default_rng(0)
    for e in (8, 13):
        assert C.miss_rate(C.TETRA, e, 100000, rng) < 0.85 * C.miss_rate(C.SQUARE, e, 100000, rng)
    gain = (1 - 1 / math.sqrt(3)) / (1 - 1 / math.sqrt(2))
    assert 10 * math.log10(gain) == pytest.approx(1.6, abs=0.02)


def test_four_points_cannot_do_better():
    """Сума попарних перекриттів чотирьох прямих у ℂ² не менша за 2, тож найгірше ≥ 1/3."""
    rng = np.random.default_rng(5)
    for _ in range(300):
        c = rng.normal(size=(4, 2)) + 1j * rng.normal(size=(4, 2))
        o = [C.overlap(c[i], c[j]) ** 2 for i in range(4) for j in range(i)]
        assert sum(o) >= 2 - 1e-9 and max(o) >= 1 / 3
