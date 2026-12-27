"""§11.6 Вінберга (с. 523–536): кватерніони, максимальні підполя, Фробеніус, Веддерберн, октави; задачі."""

import itertools
import math

import numpy as np
import pytest

from mathkit.core import division_algebras as D
from mathkit.core.linear import quat_conj


def _rows(rng, *shape, top=9):
    return rng.integers(-top, top + 1, shape)


@pytest.mark.parametrize(("alpha", "beta"), [(-1, -1), (1, 1), (2, -3), (-1, 3)])
def test_quaternion_algebra(alpha, beta):
    rng = np.random.default_rng(0)
    p, q, r = _rows(rng, 3, 50, 4)

    def mul(a, b):
        return D.product(a, b, alpha, beta)

    assert np.array_equal(mul(mul(p, q), r), mul(p, mul(q, r)))
    assert np.array_equal(quat_conj(mul(p, q)), mul(quat_conj(q), quat_conj(p)))
    assert np.array_equal(
        D.norm(mul(p, q), alpha, beta), D.norm(p, alpha, beta) * D.norm(q, alpha, beta)
    )
    i, j, k = np.eye(4, dtype=int)[1:]
    assert np.array_equal(mul(i, j), k)
    assert np.array_equal(mul(k, k), [-alpha * beta, 0, 0, 0])


def test_split_algebra_has_zero_divisors():
    # D(α, 1): (1 + j)(1 − j) = 0; D(−1, 3) над ℚ — ні: x² + y² = 3(z² + u²) лише нульовий
    assert not D.product([1, 0, 1, 0], [1, 0, -1, 0], 5, 1).any()
    span = np.arange(-6, 7)
    grid = np.stack(np.meshgrid(*[span] * 4), -1).reshape(-1, 4)
    values = D.norm(grid, -1, 3)
    assert (values == 0).sum() == 1
    # а D(−1, 2) розщеплюється: 1 + 1 = 2
    assert (D.norm(grid, -1, 2) == 0).sum() > 1


def test_which_rational_algebras_split():
    span = np.arange(-9, 10)
    grid = np.stack(np.meshgrid(span, span, span), -1).reshape(-1, 3)
    grid = grid[grid.any(1)]
    for alpha, beta in itertools.product([-7, -5, -3, -2, -1, 2, 3, 5, 6, 7], repeat=2):
        x, y, z = grid.T
        found = bool((x * x == alpha * y * y + beta * z * z).any())
        places = D.ramified(alpha, beta)
        assert found == (not places)
        assert len(places) % 2 == 0  # закон взаємності


def test_thm3_maximal_subfields_of_quaternions():
    # усі корені x² = −1 — уявні одиниці, і кожна спряжена з i
    rng = np.random.default_rng(1)
    for _ in range(20):
        w = rng.normal(size=3)
        w = np.r_[0, w / np.linalg.norm(w)]
        assert np.allclose(D.product(w, w), [-1, 0, 0, 0])
        c = D.product(w, [0, 1, 0, 0]) - np.array([1, 0, 0, 0])  # c·i = w·c
        if np.linalg.norm(c) > 1e-6:
            assert np.allclose(D.product(c, [0, 1, 0, 0]), D.product(w, c))


def test_thm5_no_finite_quaternions():
    # над 𝔽_p норма завжди має ненульовий нуль, отже, D(−1, −1) не тіло
    for p in (3, 5, 7, 11):
        grid = np.stack(np.meshgrid(*[np.arange(p)] * 4), -1).reshape(-1, 4)
        assert ((D.norm(grid) % p == 0).sum()) > 1


def test_example_degree_three():
    rng = np.random.default_rng(2)
    values = [D.cubic_determinant(c) for c in _rows(rng, 400, 3, 3, top=3) if c.any()]
    assert 0 not in values
    assert min(map(abs, values)) >= 1


def test_octonions():
    e = D.SIGNS
    for a, b, c in itertools.permutations(range(1, 8), 3):
        if a ^ b ^ c == 0:
            assert e[a, b] == e[b, c] == e[c, a]
    for a, b, c, d in itertools.permutations(range(1, 8), 4):
        if a ^ b ^ c ^ d == 0:
            assert e[a, b] * e[b, c] * e[c, d] * e[d, a] == -1
    rng = np.random.default_rng(3)
    u, v, w = rng.normal(size=(3, 30, 8))
    mul = D.octonion_product
    assert np.allclose((mul(u, v) ** 2).sum(-1), (u**2).sum(-1) * (v**2).sum(-1))
    assert np.allclose(mul(mul(u, u), v), mul(u, mul(u, v)))
    assert not np.allclose(mul(mul(u, v), w), mul(u, mul(v, w)))


# ── Задачі ──────────────────────────────────────────────────────────────────────────────────


def test_task_antennas():
    rng = np.random.default_rng(4)
    q, h = rng.normal(size=(2, 10, 4))
    m = D.as_matrix(q)
    assert np.allclose(np.linalg.det(m), (q**2).sum(-1))
    assert np.allclose(m @ D.as_matrix(h), D.as_matrix(D.product(q, h)))
    assert D.error_theory(100)[0] == pytest.approx(2.5e-3, rel=0.02)
    assert D.error_theory(100)[1] == pytest.approx(7.3e-5, rel=0.02)
    for snr in (1, 10):
        for got, want in zip(D.error_rates(snr, 400_000, rng), D.error_theory(snr), strict=True):
            assert got == pytest.approx(want, rel=0.06)
    a, b = D.error_theory(1e3), D.error_theory(1e4)
    assert a[0] / b[0] == pytest.approx(10, rel=0.01)
    assert a[1] / b[1] == pytest.approx(100, rel=0.02)


def test_task_levels():
    rng = np.random.default_rng(5)
    full = np.linalg.eigvalsh(D.hermitian(3, 4, 5, rng))
    assert np.allclose(full[:, ::2], full[:, 1::2])
    s = np.linspace(0, 12, 200001)
    step = s[1] - s[0]
    for dim, close in ((1, 0.031), (2, 0.0085), (4, 0.0007)):
        p = D.spacing_density(s, dim)
        assert p.sum() * step == pytest.approx(1, abs=1e-6)
        assert (s * p).sum() * step == pytest.approx(1, abs=1e-6)
        assert p[s < 0.2].sum() * step == pytest.approx(close, rel=0.03)
        gap = np.diff(D.random_levels(2, dim, 200_000, rng))[:, 0]
        assert (gap < 0.5 * gap.mean()).mean() == pytest.approx(p[s < 0.5].sum() * step, rel=0.05)


def test_task_grains():
    assert math.degrees(2 * math.atan(1 / 3)) == pytest.approx(36.87, abs=0.01)
    assert math.degrees(2 * math.atan(1 / 2)) == pytest.approx(53.13, abs=0.01)
    table = {(2, 0, 0, 1): 5, (3, 0, 0, 1): 5, (1, 1, 1, 0): 3, (0, 1, 1, 1): 3, (3, 0, 0, 2): 13}
    table |= {(2, 1, 1, 1): 7, (1, 1, 0, 0): 1, (1, 1, 1, 1): 1, (4, 1, 0, 0): 17, (3, 1, 1, 0): 11}
    for q, sigma in table.items():
        n = int(D.norm(np.array(q)))
        while n % 2 == 0:
            n //= 2
        assert D.coincidence(q) == n == sigma


def test_task_stars():
    rng = np.random.default_rng(6)
    noise = 20 / 206265
    errors = []
    for _ in range(300):
        q = rng.normal(size=4)
        r = D.rotation(q)
        a = rng.normal(size=(10, 3))
        a /= np.linalg.norm(a, axis=1)[:, None]
        b = a @ r.T + rng.normal(0, noise, (10, 3))
        found = D.rotation(D.best_rotation(b, a))
        errors.append(np.arccos(np.clip((np.trace(found.T @ r) - 1) / 2, -1, 1)) * 206265)
    assert 8 < np.mean(errors) < 16
    exact = D.rotation(D.best_rotation(a @ r.T, a))
    assert np.allclose(exact, r)
