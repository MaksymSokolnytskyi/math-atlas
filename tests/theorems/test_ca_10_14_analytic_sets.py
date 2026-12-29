"""Шабат, ч. 2, §14: дискримінант, контрприклад до кроку теореми 2, обернення; газ, рівні, випадкові ознаки, звірка."""

import numpy as np
from hypothesis import given, settings
from hypothesis import strategies as st

from mathkit.core import analytic_sets as A

seeds = st.integers(0, 10_000)
quick = settings(max_examples=25, deadline=None)


@quick
@given(seeds)
def test_resultant_is_product_of_differences(seed):
    rng = np.random.default_rng(seed)
    a, b = (
        rng.normal(size=3) + 1j * rng.normal(size=3),
        rng.normal(size=2) + 1j * rng.normal(size=2),
    )
    assert np.isclose(A.resultant(np.poly(a), np.poly(b)), np.prod(a[:, None] - b[None]))
    assert abs(A.resultant(np.poly([a[0], a[1]]), np.poly([a[1], b[0]]))) < 1e-12


def test_projection_step_of_theorem_two():
    """с. 514: M — одна точка, а множина M′ зі спільних нулів результантів — пряма z₁ = 0."""
    p1 = lambda z1, z2: [1, z1 - z2]  # noqa: E731
    p2 = lambda z1, z2: [1, z1 + z2]  # noqa: E731
    p3 = lambda z1, z2: [1, 0, -(z2**2)]  # noqa: E731
    for z2 in (0.3, -1 + 2j):
        assert (
            abs(A.resultant(p1(0, z2), p3(0, z2))) < 1e-12
            and abs(A.resultant(p2(0, z2), p3(0, z2))) < 1e-12
        )
        assert (
            np.roots(p1(0, z2))[0] != np.roots(p2(0, z2))[0]
        )  # спільного для всіх трьох кореня немає
        mixed = np.add(p1(0, z2), np.multiply(3, p2(0, z2)))
        assert abs(A.resultant(mixed, p3(0, z2))) > 1e-3  # загальна комбінація це бачить


@quick
@given(seeds)
def test_four_preimages(seed):
    w1, w2 = np.random.default_rng(seed).normal(size=(2, 2)) @ [1, 1j]
    z = A.preimages(w1, w2)
    assert np.allclose(A.square_map(*z.T), np.array([[w1] * 4, [w2] * 4]))
    assert np.allclose(np.polyval([1, 0, w1, 0, -(w2**2) / 4], z[:, 1]), 0)


def test_discriminant_is_larger_than_the_branch_set():
    """с. 517–518: при w₂ = 0 многочлен z₂⁴ + w₁z₂² − w₂²/4 має кратний корінь, а якобіан у прообразах не нульовий."""
    p = lambda w1, w2: [1, 0, w1, 0, -(w2**2) / 4]  # noqa: E731
    assert abs(A.discriminant_form(p(2, 0))) < 1e-9
    z = A.preimages(2, 0)
    assert np.all(np.abs(4 * (z**2).sum(axis=1)) > 1)
    w1, w2 = 0.7 + 0.2j, 0.5 - 0.3j
    assert np.isclose(A.discriminant_form(p(w1, w2)), -4 * w2**2 * (w1**2 + w2**2) ** 2)


def test_branches_swap_in_pairs():
    t = np.linspace(0, 2 * np.pi, 200)
    path = A.follow([(1j + 0.75 * np.exp(1j * s), 1) for s in t])
    first, last = path[0], path[-1]
    order = np.abs(last[:, None] - first[None]).sum(axis=2).argmin(axis=1)
    assert sorted(order) == [0, 1, 2, 3] and all(order[order[k]] == k != order[k] for k in range(4))
    empty = A.follow([(3 + 0.75 * np.exp(1j * s), 1) for s in t])
    assert np.allclose(empty[0], empty[-1])


def test_task_gas():
    assert np.allclose(A.fold(1.0), (1, 1))
    v = np.linspace(0.7, 3, 400)
    t, p = A.fold(v)
    assert np.allclose(A.pressure(v, t), p) and t.max() <= 1
    assert len(A.volumes(0.8, 0.95)) == 3
    for temperature in (1.01, 1.2):
        assert all(len(A.volumes(q, temperature)) == 1 for q in np.linspace(0.05, 5, 60))
    assert np.allclose(A.fold(2 / 3), (27 / 32, 0))
    assert 270 < 27 / 32 * 647.1 - 273.15 < 275


def test_task_levels():
    turn = A.carry(np.linspace(0, 2 * np.pi, 200))
    assert np.allclose(turn[0], -turn[-1])
    assert np.allclose(A.carry(np.linspace(0, 4 * np.pi, 400))[-1], turn[0])
    w = np.random.default_rng(0).normal(size=(2, 200_000))
    low, high = A.levels(*w)
    for d in (0.1, 0.4):
        assert np.isclose(np.mean(high - low < d), 1 - np.exp(-(d**2) / 8), rtol=0.15)


def test_task_features():
    rng = np.random.default_rng(1)
    points = np.random.default_rng(0).normal(size=(8, 2))

    def smallest(act):
        return np.array(
            [
                np.linalg.svd(A.features(points, 8, act, rng), compute_uv=False)[-1]
                for _ in range(800)
            ]
        )

    assert smallest(np.tanh).min() > 1e-9
    assert 0.65 < np.mean(smallest(A.relu) < 1e-12) < 0.82
    y = np.sign(points[:, 0] * points[:, 1])
    norms = []
    for m in (8, 40, 1000):
        f = [A.features(points, m, np.tanh, rng) for _ in range(100)]
        w = [np.linalg.pinv(g) @ y for g in f]
        assert all(np.allclose(g @ v, y, atol=1e-6) for g, v in zip(f, w, strict=True))
        norms.append(np.median([np.linalg.norm(v) for v in w]))
    assert norms[0] > 10 * norms[1] > 30 * norms[2]


@quick
@given(st.integers(0, 6), st.integers(0, 6), seeds)
def test_task_reconcile(missing, extra, seed):
    rng = np.random.default_rng(seed)
    keys = [int(k) for k in np.unique(rng.integers(1, A.PRIME, 300))]
    mine, theirs = set(keys[missing:]), set(keys[: len(keys) - extra])
    points = [int(x) for x in rng.integers(1, A.PRIME, 20)]
    found, lacking = A.reconcile(mine, A.fingerprint(theirs, points), points, len(theirs), 12)
    assert found == mine - theirs and {k for k in theirs if lacking(k)} == theirs - mine
