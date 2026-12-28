"""Арнольд, §33: атласи сфери й проєктивної площини, п'ять тривимірних многовидів; задачі."""

import numpy as np
import pytest
from hypothesis import given, settings
from hypothesis import strategies as st

from mathkit.core import atlases as M


@settings(max_examples=60, deadline=None)
@given(st.floats(-20, 20), st.floats(-20, 20))
def test_two_charts_of_the_sphere(a, b):
    u = np.array([a, b])
    if u @ u < 1e-4:
        return
    p = M.to_sphere(u)
    assert np.linalg.norm(p) == pytest.approx(1)
    assert np.allclose(M.from_north(p), u, atol=1e-9 * (1 + u @ u))
    assert np.allclose(M.from_south(p), M.inversion(u))
    assert np.allclose(M.inversion(M.inversion(u)), u)


def test_tangent_circles_become_parallel_lines():
    # рис. 235: кола, дотичні в N, — паралельні прямі в одній карті й дотичні кола в іншій
    s = np.tan(np.linspace(-1.5, 1.5, 50))
    for c in (-1.0, 0.5, 2.0):
        w = M.from_south(M.to_sphere(np.stack([np.full(50, c), s], 1)))
        assert np.allclose(np.hypot(w[:, 0] - 1 / (2 * c), w[:, 1]), abs(1 / (2 * c)))


def test_projective_charts_agree():
    rng = np.random.default_rng(0)
    x = rng.normal(size=(50, 3))
    y, z = x[:, 1:] / x[:, :1], x[:, [0, 2]] / x[:, 1:2]
    assert np.allclose(M.affine_change(y), z)
    assert np.allclose(M.affine_change(M.affine_change(y)), y)


def test_m5_is_the_rotation_group():
    r = M.random_rotations(20)
    z = r[:, :, 0] + 1j * r[:, :, 1]
    assert np.allclose(np.sum(z**2, 1), 0)
    assert np.allclose(np.sum(abs(z) ** 2, 1), 2)
    # RP³ → SO(3): q і −q — той самий поворот
    q = np.random.default_rng(1).normal(size=(20, 4))
    assert np.allclose(M.from_quaternion(q), M.from_quaternion(-3 * q))
    assert np.allclose(M.from_quaternion(M.to_quaternion(r)), r)


def test_task_cells():
    s, t = np.meshgrid(np.linspace(-1, 1, 401), np.linspace(-1, 1, 401))
    want = {"straight": 3 * np.sqrt(3), "quadratic": 2.0968, "tangent": np.sqrt(2)}
    for kind, ratio in want.items():
        d = M.face_density(s, t, kind)
        assert d.max() / d.min() == pytest.approx(ratio, rel=1e-4)
        inner = M.face_density(
            np.linspace(-1, 1, 400)[:, None], np.linspace(-1, 1, 400)[None], kind
        )
        assert inner.mean() * 4 * 6 == pytest.approx(4 * np.pi, rel=5e-3)
    n = 41
    s, t = np.meshgrid(np.linspace(-1, 1, n), np.linspace(-1, 1, n))
    p = np.concatenate([M.face_point(f, s, t).reshape(-1, 3) for f in range(6)])
    assert np.allclose(np.linalg.norm(p, axis=1), 1)

    def place(lat, lon):
        a, b = np.radians(lat), np.radians(lon)
        return [np.cos(a) * np.cos(b), np.cos(a) * np.sin(b), np.sin(a)]

    # лінія зміни дат і полюс — звичайні місця
    west, east = M.cell(place(-17, 179.99), 8), M.cell(place(-17, -179.99), 8)
    assert west[0] == east[0]
    assert abs(west[1] - east[1]) + abs(west[2] - east[2]) == 1
    one, two = M.cell(place(89.95, 0), 8), M.cell(place(89.95, 180), 8)
    assert one[0] == two[0]
    assert abs(one[1] - two[1]) + abs(one[2] - two[2]) <= 1


def test_task_linkage():
    holes, points, chi = M.euler_number(300)
    assert (holes, points, chi) == (1, 2, -6)
    rng = np.random.default_rng(2)
    done = 0
    while done < 30:
        a, b = rng.uniform(0, 2 * np.pi, 2)
        if 0.01 < M.gap(a, b) < 2:
            for sheet in (1, -1):
                p = M.linkage(a, b, sheet)
                assert np.allclose(np.linalg.norm(p - np.roll(p, 1, axis=0), axis=1), 1)
            done += 1


def test_task_one_sensor():
    x = M.record(12_000)[:, 0]
    e = [M.forecast_error(x, m, 2, 6) for m in (1, 2, 3)]
    assert e[0] > 0.55
    assert e[1] < 0.08
    assert e[2] < e[1]


def test_task_rotation_codes():
    r = M.random_rotations(200, 7)
    for kind in ("euler", "quaternion", "six"):
        assert M.angle_between(M.decode(M.encode(r, kind), kind), r).max() < 1e-4
    e = {k: M.learn(k) for k in ("euler", "quaternion", "six")}
    assert (e["euler"] > 20).mean() == pytest.approx(0.40, abs=0.02)
    assert (e["quaternion"] > 20).mean() == pytest.approx(0.05, abs=0.01)
    assert e["quaternion"].max() > 170
    assert e["six"].max() < 4
