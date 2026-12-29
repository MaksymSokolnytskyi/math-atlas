"""Шабат, ч. 2, §9: оболонки труб, областей Рейнгарта й Гартогса, функціонали; задачі про ґратку з
утратами, зупинку, позу камери та графові мережі."""

import numpy as np
import pytest

from mathkit.core import envelopes as E

MARKS = np.array([[0, 0, 0], [1.2, 0, 0], [0.5, 1.0, 0]])
CAMERA = np.array([-0.4, -0.1, 2.2])


def test_two_points_are_not_enough():
    """Опукла оболонка триноги в ℝ³: середина тетраедра не лежить на відрізку між двома її точками."""
    rng = np.random.default_rng(0)
    legs = np.eye(3)[rng.integers(3, size=(2, 200_000))] * rng.uniform(size=(2, 200_000, 1))
    t = rng.uniform(size=(200_000, 1))
    points = t * legs[0] + (1 - t) * legs[1] + 0.02 * rng.uniform(-1, 1, size=(200_000, 3))
    assert np.abs(points - 0.27).max(axis=1).min() > 0.2


def test_generalised_tube():
    """1/(z₁² + z₂²) голоморфна при ½ < |x| < 1, |y_j| < ¼, але не в точці x = y = 0."""
    rng = np.random.default_rng(1)
    r, a = rng.uniform(0.5, 1, 100_000), rng.uniform(0, 2 * np.pi, 100_000)
    y = rng.uniform(-0.25, 0.25, (2, 100_000))
    z = r * np.array([np.cos(a), np.sin(a)]) + 1j * y
    assert np.abs((z**2).sum(axis=0)).min() > 0.12


def test_reinhardt_envelope():
    """Поза логарифмічно опуклою оболонкою є одночлен, більший, ніж на області."""
    corners = np.array([[1, 2], [2, 1]])  # об'єднання двох бікругів
    point = np.array([1.5, 1.5])
    k = np.array([1, 1])
    assert np.prod(point**k) > np.prod(corners**k, axis=1).max()
    inside = np.array([1.4, 1.4])
    for k in np.ndindex(9, 9):
        assert (
            np.prod(inside ** np.array(k)) <= np.prod(corners ** np.array(k), axis=1).max() + 1e-9
        )


def test_conjugation_is_a_ring_homomorphism():
    """f ↦ conj f(P) додатний і мультиплікативний, але не лінійний над ℂ."""
    h = np.conj
    f, g = 1 + 2j, 3 - 1j
    assert h(f + g) == h(f) + h(g) and h(f * g) == h(f) * h(g) and h(1j * f) != 1j * h(f)


def test_task_lattice():
    g = E.visits(0.2)
    assert g.sum() == pytest.approx(5)
    assert E.rate((1, 0), 0.2) == pytest.approx(np.arccosh(1.5))
    assert E.rate((1, 1), 0.2) == pytest.approx(2 * np.arccosh(1.25))
    assert g[5, 5] / g[10, 0] == pytest.approx(15.7, abs=0.1)
    for n in ((1, 0), (1, 1), (2, 1)):
        a, b = (np.multiply(k, n) for k in (8, 12))
        slope = np.log(g[tuple(a)] / g[tuple(b)]) / 4
        assert E.rate(n, 0.2) < slope < 1.08 * E.rate(n, 0.2)


def test_amoeba_hole_is_convex():
    low, _ = E.amoeba(0.2, np.linspace(-0.9, 0.9, 181), angles=721)
    exact = np.arccosh(np.maximum(2.5 - np.cosh(np.linspace(-0.9, 0.9, 181)), 1))
    assert np.allclose(low, exact, atol=1e-9)
    assert (np.diff(low, 2) < 1e-9).all()


def test_task_stopping():
    g = E.two_hills()
    v = E.majorant(g)
    mean = (v[2:, 1:-1] + v[:-2, 1:-1] + v[1:-1, 2:] + v[1:-1, :-2]) / 4
    assert (v >= g - 1e-12).all() and (v[1:-1, 1:-1] >= mean - 1e-8).all()
    stop = v - g < 1e-9
    assert v[20, 20] == pytest.approx(0.3355, abs=1e-3) and stop[1:-1, 1:-1].sum() == 41
    rng = np.random.default_rng(0)
    assert E.play(g, stop, (20, 20), rng, 8000) == pytest.approx(v[20, 20], abs=0.02)
    greedy = (g > 0.3) | (stop & (g == 0))
    assert E.play(g, greedy, (20, 20), rng, 8000) < 0.29


def test_task_camera():
    sides = [np.linalg.norm(MARKS[i] - MARKS[j]) for i, j in ((0, 1), (0, 2), (1, 2))]
    true, cosines = E.view(CAMERA, MARKS)
    roots = E.common_zeros(E.camera_system(sides, cosines), 4, np.random.default_rng(0))
    assert len(roots) == 8
    good = [q.real for q in roots if np.abs(q.imag).max() < 1e-6 and q.real.min() > 0]
    assert len(good) == 4 and min(np.abs(q - true).max() for q in good) < 1e-6
    poses = [E.locate(q, MARKS) for q in good]
    for p in poses:
        assert np.allclose(E.view(p, MARKS)[1], cosines, atol=1e-6)
    fourth = np.array([1.1, 0.9, 0.0])  # четверта мітка вирішує суперечку

    def ray(p):
        return (
            (fourth - p)
            @ (MARKS[0] - p)
            / np.linalg.norm(fourth - p)
            / np.linalg.norm(MARKS[0] - p)
        )

    errors = sorted(abs(ray(p) - ray(CAMERA)) for p in poses)
    assert errors[0] < 1e-6 and errors[1] > 1e-3


def test_task_molecules():
    a, b = E.adjacency(E.DECALIN), E.adjacency(E.BICYCLOPENTYL)
    assert E.histogram(E.refine(a, rounds=4)) == E.histogram(E.refine(b, rounds=4))
    for seed in range(5):
        out = [E.message_passing(m, np.random.default_rng(seed)) for m in (a, b)]
        assert np.allclose(*out, atol=1e-12)
    assert (E.closed_walks(a, 5).sum(), E.closed_walks(b, 5).sum()) == (0, 20)
    starts = [E.closed_walks(m, 5) for m in (a, b)]  # додаткова ознака — і мережа бачить
    assert E.histogram(E.refine(a, starts[0], 3)) != E.histogram(E.refine(b, starts[1], 3))
