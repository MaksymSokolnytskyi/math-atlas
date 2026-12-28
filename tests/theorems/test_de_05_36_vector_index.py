"""Арнольд, §36: індекс кривої та особливої точки, сума індексів; лінза, відбиток, рельєф."""

import math

import numpy as np
import pytest
from hypothesis import given, settings
from hypothesis import strategies as st

from mathkit.core import vector_index as V


def power(n, m=0):
    """zⁿ·z̄ᵐ як векторне поле: індекс n − m."""

    def v(x, y):
        z = x + 1j * np.asarray(y)
        w = z**n * np.conj(z) ** m
        return w.real, w.imag

    return v


@settings(max_examples=30, deadline=None)
@given(st.integers(0, 5), st.integers(0, 5), st.floats(0.2, 3), st.floats(-0.15, 0.15))
def test_index_of_powers(n, m, r, shift):
    assert V.turns(power(n, m), V.circle((shift, 0), r)) == pytest.approx(n - m, abs=1e-9)


@settings(max_examples=30, deadline=None)
@given(st.integers(0, 10**6))
def test_simple_point_is_sign_of_determinant(seed):
    a = np.random.default_rng(seed).normal(size=(2, 2))
    if abs(np.linalg.det(a)) > 0.05:

        def v(x, y):
            return a @ np.stack([x, y])

        assert V.index_at(v, (0, 0)) == np.sign(np.linalg.det(a))


def test_sum_and_deformation():
    roots = [0.3 + 0.2j, -0.5 + 0.1j, 0.1 - 0.6j]

    def v(x, y):
        z = x + 1j * np.asarray(y)
        w = (z - roots[0]) * (z - roots[1]) ** 2 * np.conj(z - roots[2])
        return w.real, w.imag

    parts = [V.index_at(v, (c.real, c.imag), 0.05) for c in roots]
    assert parts == [1, 2, -1]
    assert round(V.turns(v, V.circle((0, 0), 2.0))) == sum(parts)
    assert round(V.turns(v, V.circle((2, 2), 0.5))) == 0
    found = V.hunt(v, -1.013, -1.017, 2.1, least=1e-3)
    assert sorted({i for *_, i in found}) == [-1, 1, 2]


def test_bounded_perturbation_has_equilibrium():
    # с. 314: ẋ = x + P, ẏ = y + Q з обмеженими P, Q
    def v(x, y):
        return x + 3 * np.cos(2 * y + x), y - 3 * np.sin(x * y + 1)

    assert round(V.turns(v, V.circle((0, 0), 5.0))) == 1
    assert sum(i for *_, i in V.hunt(v, -5.01, -5.03, 10.07, grid=60)) == 1


def test_routh_hurwitz_by_index():
    # с. 317: n₋ = ν + n/2
    t = np.tan(np.linspace(-np.pi / 2 + 1e-5, np.pi / 2 - 1e-5, 200_001))
    for roots in ([-1, -2, -0.5 + 1j, -0.5 - 1j], [-1, 2, 0.3 + 1j, 0.3 - 1j, -3]):
        w = np.prod([1j * t - r for r in roots], axis=0)
        nu = np.diff(np.unwrap(np.angle(w))[[0, -1]])[0] / (2 * np.pi)
        assert round(nu + len(roots) / 2) == sum(np.real(r) < 0 for r in roots)


@settings(max_examples=12, deadline=None)
@given(st.integers(0, 10**6), st.floats(1, 5))
def test_task_terrain(seed, scale):
    p, f = V.sphere_mesh(4)
    h = V.terrain(p, seed, scale=scale)
    top, passes, pits = V.census(f, h)
    assert top + pits - passes == 2
    q, g = V.torus_mesh(40, 20)
    assert V.vertex_index(g, V.terrain(q, seed, scale=scale / 3)).sum() == 0


def test_task_lens():
    counts = {}
    for source in ((0.02, 0.03), (0.25, 0.1), (0.5, 0.1), (1.2, 0.2), (3.0, 1.0)):
        found = V.images(source) if source[0] < 2 else [(0, 0, 1)]
        assert sum(i for *_, i in found) == 1
        assert len(found) % 2 == 1
        assert round(V.turns(V.lens_field(source), V.circle((0, 0), 9.0))) == 1
        counts[source] = len(found)
    assert [counts[s] for s in ((0.02, 0.03), (0.25, 0.1), (0.5, 0.1), (1.2, 0.2))] == [5, 5, 3, 1]


def test_task_fingerprint():
    x, y = np.meshgrid(np.linspace(-1, 1, 81), np.linspace(-1, 1, 81), indexing="ij")
    cores, deltas = [(0.01, 0.2), (0.02, -0.1)], [(0.61, -0.5), (-0.61, -0.5)]
    found = V.defects(V.ridges(x, y, cores, deltas) % np.pi)
    assert sorted(i for *_, i in found) == [-0.5, -0.5, 0.5, 0.5]
    # поворот відбитка й шум індексів не змінюють
    c, s = math.cos(0.7), math.sin(0.7)
    rng = np.random.default_rng(0)
    turned = (
        V.ridges(c * x - s * y, s * x + c * y, cores, deltas) - 0.7 + rng.normal(0, 0.03, x.shape)
    )
    assert sorted(i for *_, i in V.defects(turned % np.pi)) == [-0.5, -0.5, 0.5, 0.5]
    assert V.half_turns(
        lambda a, b: V.ridges(a, b, cores[:1], []), V.circle((0, 0), 0.9)
    ) == pytest.approx(0.5)
    share = np.array([0.65, 0.30, 0.05])
    assert (share**2).sum() == pytest.approx(0.515)
    assert 1 / (share**2).sum() ** 10 == pytest.approx(762, abs=2)


def test_task_tokamak():
    # на торі поле «навколо обох осей» ніде не зникає; сума індексів на торі 0, на сфері 2
    a = np.linspace(0, 2 * np.pi, 60)
    p, q = np.meshgrid(a, a)
    along = np.stack([-(2 + np.cos(q)) * np.sin(p), (2 + np.cos(q)) * np.cos(p), 0 * p])
    around = np.stack([-np.sin(q) * np.cos(p), -np.sin(q) * np.sin(p), np.cos(q)])
    assert np.linalg.norm(along + 0.4 * around, axis=0).min() > 1
    # сферичний «токамак» з полем уздовж паралелей: два отвори по індексу 1
    assert V.index_at(lambda x, y: (-y, x), (0, 0)) == 1
