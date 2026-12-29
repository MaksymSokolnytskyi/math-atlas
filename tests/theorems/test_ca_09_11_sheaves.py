"""Шабат, ч. 2, §11: коцикли й когомології, ростки, послідовність із колом; неможливий трикутник, фаза, дірка, підрахунок."""

import numpy as np
from hypothesis import given, settings
from hypothesis import strategies as st

from mathkit.core import sheaves as S

seeds = st.integers(0, 10_000)
quick = settings(max_examples=25, deadline=None)


@quick
@given(seeds)
def test_delta_squared_is_zero(seed):
    rng = np.random.default_rng(seed)
    near = rng.random((9, 9)) < 0.6
    vertices, edges, triangles = S.cliques(9, lambda a, b: near[a, b])
    if triangles:
        assert not (S.coboundary(edges, triangles) @ S.coboundary(vertices, edges)).any()
    assert len(S.harmonic(vertices, edges, triangles)) == S.betti(vertices, edges, triangles)[1]


def test_cohomology_depends_on_the_cover():
    """Коло: три дуги дають порожній трикутник (H¹ одновимірна), а покриття всім колом — точку."""
    assert S.betti([(0,)], [], []) == (1, 0)
    for n in (4, 5, 9):
        ring = S.cliques(n, lambda a, b, n=n: (b - a) % n in (1, n - 1))
        assert S.betti(*ring) == (1, 1)
    assert S.betti([(0,), (1,), (2,)], [(0, 1), (0, 2), (1, 2)], []) == (1, 1)
    assert S.betti([(0,), (1,), (2,)], [(0, 1), (0, 2), (1, 2)], [(0, 1, 2)]) == (1, 0)


@quick
@given(seeds)
def test_refinement_homotopy(seed):
    """(11), p = 1: два вибори ρ дають когомологічні образи."""
    rng = np.random.default_rng(seed)
    h = rng.normal(size=(6, 6))
    h -= h.T
    delta = lambda a, b, c: h[b, c] - h[a, c] + h[a, b]  # noqa: E731
    r, q = rng.integers(0, 6, (2, 5))
    for i in range(5):
        for j in range(5):
            sigma_delta = delta(r[i], q[i], q[j]) - delta(r[i], r[j], q[j])
            delta_sigma = h[r[j], q[j]] - h[r[i], q[i]]
            assert np.isclose(sigma_delta + delta_sigma, h[q[i], q[j]] - h[r[i], r[j]])


def test_smooth_germs_do_not_separate():
    """Гладкі перерізи збігаються біля −1, але не біля 1: лема про єдиність правильна не для кожного пучка."""
    f = lambda x: np.where(x > 0, np.exp(-1 / np.where(x > 0, x, 1)), 0.0)  # noqa: E731
    near = np.linspace(-1e-3, 1e-3, 21)
    assert not f(-1 + near).any()
    assert (f(1 + near) > 0.3).all()


@quick
@given(st.integers(-6, 6), seeds)
def test_exponential_sequence_on_the_circle(degree, seed):
    """Перешкода підняти кут до функції — ціле число обертів."""
    rng = np.random.default_rng(seed)
    t = np.linspace(0, S.TURN, 201)
    angle = degree * t + sum(
        rng.normal() / k**2 * (np.sin(k * t + (p := rng.uniform(0, 6))) - np.sin(p))
        for k in range(1, 4)
    )
    assert np.isclose(S.wrap(np.diff(S.wrap(angle))).sum() / S.TURN, degree)


@quick
@given(seeds)
def test_smooth_phase_unwraps_exactly(seed):
    rng = np.random.default_rng(seed)
    y, x = np.mgrid[0:12, 0:14] / 5
    height = 3 * np.sin(rng.normal() * x + rng.uniform(0, 6)) + rng.normal() * x * y + 2 * y
    a, b = np.diff(height, axis=0), np.diff(height, axis=1)
    scale = max(1.0, np.abs(a).max() / 3, np.abs(b).max() / 3)
    height /= scale
    measured = S.wrap(height)
    assert not S.residues(measured).any()
    lifted = S.unwrap(measured)
    assert np.allclose(lifted - height, lifted[0, 0] - height[0, 0])


def test_task_impossible():
    corners = np.array([[0, 0, 0], [5, 0, 0], [5, 5, 0], [5, 5, 5]], float)
    picture, depth = S.gap(corners, (1, 1, 1))
    assert picture < 1e-12 and np.isclose(depth, 5 * np.sqrt(3))
    assert np.allclose(S.depth_cocycle(corners, (1, 1, 1)), 5 / np.sqrt(3))
    rng = np.random.default_rng(0)
    for _ in range(50):
        view = rng.normal(size=3)
        real = np.vstack([corners[:3], corners[:1]])
        assert np.isclose(S.depth_cocycle(real, view).sum(), 0, atol=1e-12)
        assert S.gap(corners, view)[0] > 1e-3


def test_task_phase():
    height, lake, measured = S.quake()
    residue = S.residues(measured)
    assert np.abs(residue[:, :40]).sum() >= 2
    a, b = S.steps(measured)
    p, q = S.corrections(residue)
    assert np.array_equal(p[:, :-1] + q[1:] - p[:, 1:] - q[:-1], -residue)

    def wrong(field):
        k = np.rint((field - height)[~lake] / S.TURN)
        return np.mean(k != np.median(k))

    assert wrong(S.unwrap(measured)) < 0.02
    assert wrong(S.integrate(b.T, a.T, measured[0, 0]).T) > 0.2


def test_task_hole():
    assert S.betti(*S.network(False)[1]) == (1, 0)
    p, (vertices, edges, triangles) = S.network(True)
    assert len(p) == 47 and S.betti(vertices, edges, triangles) == (1, 1)
    cocycle = np.abs(S.harmonic(vertices, edges, triangles)[0])
    strongest = [p[list(edges[k])].mean(axis=0) for k in np.argsort(cocycle)[-6:]]
    assert max(np.hypot(*(m - (5.5, 2.5))) for m in strongest) < 3.5


@quick
@given(seeds, st.integers(1, 40))
def test_task_count(seed, people):
    members = S.crowd(np.random.default_rng(seed), people)[2]
    assert S.distinct(*S.cell_counts(members)) == people


def test_count_fails_for_a_ring_and_from_nodes_alone():
    y, x = np.mgrid[0:9, 0:9] - 4
    ring = (np.hypot(x, y) < 4) & (np.hypot(x, y) > 2)
    assert S.distinct(*S.cell_counts(ring[None])) == 0
    members = S.crowd(np.random.default_rng(3))[2]
    nodes = S.cell_counts(members)[0]
    assert S.distinct(*S.from_nodes(nodes)) != 16
