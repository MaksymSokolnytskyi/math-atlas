"""Арнольд, §11: характеристики лінійного, квазілінійного й нелінійного рівнянь; задачі."""

import math

import numpy as np
import pytest

from mathkit.core import first_order_pde as P
from mathkit.core.rectification import transition

RNG = np.random.default_rng(11)


def partial(u, x, i, h=1e-5):
    e = np.eye(len(x))[i] * h
    return (u(x + e) - u(x - e)) / (2 * h)


def test_linear_problems():
    def u(p):
        return np.sin(np.exp(p[0]) * p[1])

    def w(p):
        return u(p) + p[1] * (np.exp(p[0]) - 1)

    for p in RNG.uniform(-1, 1, size=(6, 2)):
        assert partial(u, p, 0) == pytest.approx(p[1] * partial(u, p, 1), abs=1e-7)
        assert partial(w, p, 0) == pytest.approx(p[1] * partial(w, p, 1) + p[1], abs=1e-7)
        assert u(np.array([0, p[1]])) == pytest.approx(np.sin(p[1]))
        assert w(np.array([0, p[1]])) == pytest.approx(np.sin(p[1]))


def test_not_only_functions_of_xy():
    # x u_x = y u_y: різні значення в протилежних чвертях
    def u(p):
        s = p[0] * p[1]
        return (np.sign(p[0]) * math.exp(-1 / s)) if s > 0 else 0.0

    for p in RNG.uniform(-1.5, 1.5, size=(8, 2)):
        assert p[0] * partial(u, p, 0) == pytest.approx(p[1] * partial(u, p, 1), abs=1e-6)
    assert u((1, 1)) != u((-1, -1))


def test_cauchy_circles_not_unique():
    def bump(s):
        return math.exp(-1 / s) if s > 0 else 0.0

    for extra in (0.0, 5.0):

        def u(p, extra=extra):
            s = p[0] ** 2 + p[1] ** 2
            return s - 1 + extra * bump(1 - s)

        for p in RNG.uniform(-1.2, 1.2, size=(6, 2)):
            assert p[1] * partial(u, p, 0) == pytest.approx(p[0] * partial(u, p, 1), abs=1e-6)
        assert u((1, 0.4)) == pytest.approx(0.16)


def test_example_free_particles_break_at_one():
    def u0(s):
        return np.pi / 2 - np.arctan(s)

    s = np.linspace(-4, 4, 80001)
    assert P.breaking_time(u0, s) == pytest.approx(1, abs=1e-6)
    x, _ = P.free_stream(u0, s, 0.99)
    assert (np.diff(x) > 0).all()
    x, _ = P.free_stream(u0, s, math.pi / 2)
    assert (np.diff(x) < 0).any()
    x, u = P.free_stream(u0, np.array([0.0]), 1.0)
    assert x[0] == pytest.approx(math.pi / 2) and u[0] == pytest.approx(math.pi / 2)
    assert P.breaking_time(np.arctan, s) == math.inf


def test_problem3_linear_force():
    def u(p):
        return -p[1] * math.tan(p[0])

    for p in RNG.uniform(-1.2, 1.2, size=(6, 2)):
        assert partial(u, p, 0) + u(p) * partial(u, p, 1) == pytest.approx(-p[1], abs=1e-6)


def test_problem4_strip():
    # частинки зі стану спокою в полі sin x: сусідні зустрічаються вперше при t = π/2 біля x = π
    s = np.linspace(0.3, 2 * np.pi - 0.3, 401)
    z = np.stack([s, 0 * s])

    def field(_, z):
        return np.stack([z[1], np.sin(z[0])])

    before = transition(field, z, 0, math.pi / 2 - 0.02, 800)
    after = transition(field, z, 0, math.pi / 2 + 0.02, 800)
    assert (np.diff(before[0]) > 0).all() and (np.diff(after[0]) < 0).any()
    assert abs(s[np.argmin(np.diff(after[0]))] - np.pi) < 0.05


def test_nonlinear_characteristics():
    # F = p₁² + p₂² − (1 + x₁)y: F стала вздовж характеристик
    def big_f(z):
        return z[2] ** 2 + z[3] ** 2 - (1 + z[0]) * z[4]

    field = P.nonlinear_characteristic(
        lambda x, p, y: np.array([-y, 0.0]), lambda x, p, y: 2 * p, lambda x, p, y: -(1 + x[0]), 2
    )
    z = np.array([0.2, 0.1, 0.6, -0.3, 0.45 / 1.2])
    assert big_f(z) == pytest.approx(0)
    assert big_f(transition(field, z, 0, 0.6, 600)) == pytest.approx(0, abs=1e-8)


def test_problem5_distance():
    # відстань до еліпса: |∇u| = 1, а вздовж нормалі росте з одиничною швидкістю
    s = np.linspace(0, 2 * np.pi, 200001)
    curve = np.array([2 * np.cos(s), np.sin(s)])

    def u(p):
        return np.hypot(curve[0] - p[0], curve[1] - p[1]).min()

    for p in ((2.5, 0.8), (-1.0, 1.6), (1.2, 0.5)):
        p = np.array(p)
        grad = np.array([partial(u, p, i, 1e-3) for i in (0, 1)])
        assert np.linalg.norm(grad) == pytest.approx(1, abs=1e-4)


def test_task_queue():
    red, load, speed = 60.0, 0.2, 15.0
    meet = red * load / (1 - load)
    assert meet == pytest.approx(15)
    assert P.queue_tail(0, red, load, speed) == pytest.approx(-180)
    assert P.queue_tail(meet, red, load, speed) == pytest.approx(-225)
    clear = P.recovery(red, 4 * load * (1 - load))
    assert clear == pytest.approx(320 / 3)
    assert P.queue_tail(clear, red, load, speed) == pytest.approx(0, abs=1e-9)
    # ударна хвиля: швидкість хвоста — стрибок потоку на стрибок густини
    t, h = 40.0, 1e-4
    x = float(P.queue_tail(t, red, load, speed))
    rate = float(P.queue_tail(t + h, red, load, speed) - P.queue_tail(t - h, red, load, speed)) / (
        2 * h
    )
    fan = 0.5 * (1 - x / (speed * t))
    assert rate == pytest.approx(speed * (1 - load - fan), abs=1e-6)
    assert P.recovery(1.0, 0.9) == pytest.approx(9)


def test_task_hba1c():
    # перевірка сумуванням уздовж характеристик
    day = np.arange(0.5, 120)
    for ago in (30, 60, 90):
        fresh = np.minimum(day, ago).sum() / day.sum()
        assert fresh == pytest.approx(P.seen_share(ago), abs=1e-3)
    assert P.seen_share(30) == pytest.approx(7 / 16)
    assert P.hba1c(12) == pytest.approx(9.18, abs=0.01) and P.hba1c(7) == pytest.approx(
        6.03, abs=0.01
    )
    now = P.hba1c(12) + P.seen_share(30) * (P.hba1c(7) - P.hba1c(12))
    assert now == pytest.approx(7.80, abs=0.01)


def test_task_sound():
    edge = P.shadow_distance(3, 1.7, 0.12)
    assert edge == pytest.approx(228.5, abs=0.5)
    # гранична: промінь, що ледь торкається землі (ділимо кут навпіл)
    low, high = math.radians(-4), 0.0
    for _ in range(18):
        mid = (low + high) / 2
        x, z = P.sound_ray(3, mid, -0.12, 500)
        low, high = (mid, high) if z.min() < 0 else (low, mid)
    x, z = P.sound_ray(3, high, -0.12, 500)
    k = np.argmin(z)
    assert np.interp(1.7, z[k:], x[k:]) == pytest.approx(edge, rel=0.01)
    # уночі промінь повертається
    x, z = P.sound_ray(3, math.radians(5), 0.12, 700)
    assert z.max() == pytest.approx(3 + (340 / 0.12) * (1 / math.cos(math.radians(5)) - 1), abs=0.1)
    assert z[-1] < z.max() - 5


def test_task_cutter():
    a, b = 60.0, 40.0
    assert b * b / a == pytest.approx(26.667, abs=1e-3)
    s = np.linspace(0, 2 * np.pi, 20001)

    def crossed(r):
        # зсув має злам, коли дотична повертає назад
        p = np.diff(P.ellipse_offset(a, b, r, s), axis=1)
        tangent = np.array([-a * np.sin(s[1:]), b * np.cos(s[1:])])
        return ((p * tangent).sum(axis=0) < 0).any()

    assert not crossed(26.6) and crossed(26.8)
    left = P.left_at_tip(a, b, 32)
    assert left == pytest.approx(1.17, abs=0.01)
    c = a - 32 - left
    wall = np.array([a * np.cos(s), b * np.sin(s)])
    assert np.hypot(wall[0] - c, wall[1]).min() == pytest.approx(32, abs=1e-5)
    assert P.left_at_tip(a, b, 20) == 0
