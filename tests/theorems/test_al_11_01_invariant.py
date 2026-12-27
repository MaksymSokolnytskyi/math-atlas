"""§11.1 Вінберга (с. 478–491): незвідність, лема Шура, цілком звідні представлення, теорема
Бернсайда; задачі нотатки."""

import itertools

import numpy as np
import pytest
from hypothesis import given, settings
from hypothesis import strategies as st

from mathkit.core import representations as R

TAU = 2 * np.pi


def permutation(p):
    m = np.zeros((len(p), len(p)))
    m[list(p), range(len(p))] = 1
    return m


def turn(t):
    return np.array([[np.cos(t), -np.sin(t)], [np.sin(t), np.cos(t)]])


def test_ex2_rotations_real_and_complex():
    group = [turn(0.7), turn(1.9)]
    assert len(R.commutant(group)) == 2  # над ℝ незвідне, але ендоморфізми — ℂ, не лише скаляри
    v = np.array([1, -1j])
    assert np.allclose(turn(0.7) @ v, np.exp(0.7j) * v)


@pytest.mark.parametrize("n", [2, 3, 4, 5])
def test_ex4_monomial_representation(n):
    group = [permutation(p) for p in itertools.permutations(range(n))]
    assert len(R.commutant(group)) == 2
    q, _ = np.linalg.qr(np.column_stack([np.ones(n), np.eye(n)[:, 1:]]))
    inside = [q[:, 1:].T @ g @ q[:, 1:] for g in group]
    assert len(R.commutant(inside)) == 1  # лема Шура для V₀
    assert R.generated_dimension(inside) == (n - 1) ** 2  # теорема Бернсайда


def test_ex4_fails_when_characteristic_divides_n():
    # n = 3 над полем із трьох елементів: (1,1,1) лежить у V₀
    assert sum((1, 1, 1)) % 3 == 0


def test_ex7_shear_is_not_completely_reducible():
    shear = np.array([[1.0, 1.0], [0, 1]])
    # інваріантна пряма — власна; власний підпростір одновимірний
    assert np.linalg.matrix_rank(shear - np.eye(2)) == 1
    assert R.generated_dimension([shear]) == 2


@settings(max_examples=25, deadline=None)
@given(st.integers(0, 10**6))
def test_schur_scalar(seed):
    a = np.random.default_rng(seed).normal(size=(3, 3))
    mean = R.symmetrize(a, R.cube_group())
    assert np.allclose(mean, np.trace(a) / 3 * np.eye(3))


@settings(max_examples=25, deadline=None)
@given(st.integers(0, 10**6), st.integers(2, 4))
def test_burnside_two_random_matrices(seed, n):
    a, b = np.random.default_rng(seed).normal(size=(2, n, n))
    assert R.generated_dimension([a, b]) == n * n
    a[1:, 0] = b[1:, 0] = 0  # спільна інваріантна пряма
    assert R.generated_dimension([a, b]) <= n * n - (n - 1)


# ── Задачі Вінберга ─────────────────────────────────────────────────────────────────────────


def test_problem1_adjoint():
    rng = np.random.default_rng(1)
    for n in (2, 3):
        gs = rng.normal(size=(4, n, n))
        ad = [np.kron(g, np.linalg.inv(g).T) for g in gs]
        assert len(R.commutant(ad)) == 2


def test_problem2_and_3_tensor_products():
    group = [permutation(p) for p in itertools.permutations(range(3))]
    q = np.array([[1, -1, 0], [1, 1, -2]]) / np.array([[2**0.5], [6**0.5]])
    v0 = [q @ g @ q.T for g in group]
    assert len(R.commutant([np.kron(g, np.eye(3)) for g in v0])) == 9
    pairs = [np.kron(g, h) for g in v0 for h in v0]
    assert len(R.commutant(pairs)) == 1


# ── Задачі ──────────────────────────────────────────────────────────────────────────────────


def test_task_crystal():
    group = R.cube_group()
    assert len(group) == 24
    assert len(R.commutant([R.on_symmetric(g) for g in group])) == 3
    for constants in R.CRYSTALS.values():
        c = R.stiffness(*constants)
        assert all(np.allclose(R.on_symmetric(g) @ c, c @ R.on_symmetric(g)) for g in group)
        n = np.array([1, 2, 3]) / 14**0.5
        e = np.einsum("aij,i,j", R.SYM_BASIS, n, n)
        assert 1 / (e @ np.linalg.solve(c, e)) == pytest.approx(R.young(constants, n))
    copper = R.CRYSTALS["мідь"]
    assert R.young(copper, [1, 0, 0]) == pytest.approx(66.7, abs=0.1)
    assert R.young(copper, np.ones(3) / 3**0.5) == pytest.approx(191.1, abs=0.1)
    w = [
        R.young(R.CRYSTALS["вольфрам"], np.array(d) / np.linalg.norm(d))
        for d in ((1, 0, 0), (1, 1, 1))
    ]
    assert w[1] / w[0] == pytest.approx(1, abs=0.011)


def test_task_mug():
    low, high = R.rim_frequencies([0.0], 0.1)
    assert low == pytest.approx(1 / np.sqrt(1.16))
    assert high == pytest.approx(1 / np.sqrt(1.04))
    assert high / low == pytest.approx(1.056, abs=1e-3)
    for mode in (2, 3):
        for k in range(1, 14):
            f = R.rim_frequencies(TAU * np.arange(k) / k, 0.1 / k, mode)
            assert (f[1] - f[0] > 1e-9) == (2 * mode % k == 0)


def test_task_vote():
    profile = np.array([2, 3, 0, 4, 0, 1])
    winners = {s: "ABC"[(R.tally_matrix((1, s, 0)) @ profile).argmax()] for s in (0, 0.5, 1)}
    assert winners == {0: "A", 0.5: "B", 1: "C"}
    for s in np.linspace(0, 1, 11):
        assert np.allclose(R.tally_matrix((1, s, 0)) @ profile, [5, 4 + 3 * s, 1 + 7 * s])
    rng = np.random.default_rng(2)
    for _ in range(20):
        rules, goals = rng.normal(size=(2, 3)), rng.normal(size=(2, 3))
        p = R.ballots_for(rules, goals)
        for w, g in zip(rules, goals, strict=True):
            r = R.tally_matrix(w) @ p
            assert np.allclose(r - r.mean(), g - g.mean())


def test_task_channel():
    n = 7
    s, c = R.shift(n), R.clock(n)
    assert np.allclose(c @ s, np.exp(TAU * 1j / n) * s @ c)
    assert R.generated_dimension([s, c]) == n * n
    assert R.generated_dimension([s]) == n
    a = np.random.default_rng(0).normal(size=(n, n))
    k = R.spreading(a)
    total = sum(
        k[i, j] * np.linalg.matrix_power(c, j) @ np.linalg.matrix_power(s, i)
        for i in range(n)
        for j in range(n)
    )
    assert np.allclose(total, a)
    n = 53
    pilot = R.probe(n)
    table = abs(R.matched(pilot, pilot))
    assert table[0, 0] == pytest.approx(1)
    assert np.allclose(table[0, 1:], 0)
    assert np.allclose(table[1:], 1 / np.sqrt(n))
    targets = [(9, 37, 1.0), (16, 13, 0.8j), (33, 29, 0.75), (45, 6, -0.7)]
    found = abs(R.matched(R.echo(pilot, targets), pilot))
    best = {tuple(int(q) for q in divmod(i, n)) for i in np.argsort(found.ravel())[-4:]}
    assert best == {(a, b) for a, b, _ in targets}
