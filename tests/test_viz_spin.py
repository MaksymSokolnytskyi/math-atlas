"""Хелпери обертання 3D і проєкцій з ℝⁿ."""

from __future__ import annotations

import matplotlib.pyplot as plt
import numpy as np
import pytest
from hypothesis import given, settings
from hypothesis import strategies as st

from mathkit.viz.spin import azimuths, project, rotate_nd, spin


@pytest.mark.filterwarnings("ignore:Animation was deleted")
def test_spin_rotates_all_3d_axes():
    fig = plt.figure()
    a = fig.add_subplot(1, 2, 1, projection="3d")
    b = fig.add_subplot(1, 2, 2, projection="3d")
    a.view_init(20, 30)
    b.view_init(10, -60)
    calls = []
    anim = spin(fig, frames=8, update=lambda k, t: calls.append(t))
    anim._func(2)
    assert a.azim == pytest.approx(30 + 90) and b.azim == pytest.approx(-60 + 90)
    assert a.elev == pytest.approx(20) and calls == [0.25]
    plt.close(fig)


def test_spin_requires_3d():
    fig, _ = plt.subplots()
    with pytest.raises(ValueError):
        spin(fig)
    plt.close(fig)


def test_loop_is_seamless():
    assert azimuths(60, 60, 10, 360, False) % 360 == pytest.approx(10)
    assert azimuths(0, 60, 10, 90, True) == pytest.approx(azimuths(60, 60, 10, 90, True))
    assert max(abs(azimuths(k, 60, 0, 90, True)) for k in range(60)) <= 45 + 1e-9


@settings(max_examples=50, deadline=None)
@given(st.integers(2, 6), st.floats(-6, 6), st.integers(0, 10**6))
def test_rotate_nd_is_orthogonal(n, angle, seed):
    rng = np.random.default_rng(seed)
    pts = rng.normal(size=(5, n))
    i, j = rng.choice(n, 2, replace=False)
    r = rotate_nd(pts, angle, (int(i), int(j)))
    assert np.allclose(np.linalg.norm(r, axis=1), np.linalg.norm(pts, axis=1))
    assert np.allclose(rotate_nd(r, -angle, (int(i), int(j))), pts)


def test_project_orthogonal_and_perspective():
    pts = np.array([[1.0, 2, 3, 0.5], [1, 1, 1, -1]])
    assert np.allclose(project(pts), pts[:, :3])
    persp = project(pts, distance=2.0)
    assert np.allclose(persp[0], pts[0, :3] * 2 / 1.5)
    assert np.allclose(persp[1], pts[1, :3] * 2 / 3)
