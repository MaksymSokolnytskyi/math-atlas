"""Вінберг, гл. 12 §4: інваріантні підпростори, представлення SL₂; задачі."""

import math

import numpy as np
import pytest
from scipy.stats import chi2

from mathkit.core import sl2_representations as S
from mathkit.core.constant_ode import expm
from mathkit.core.exponential_map import turn
from mathkit.core.lie_brackets import bracket
from mathkit.core.linear import quat_mul


def _sphere(count=24):
    z, w = np.polynomial.legendre.leggauss(count)
    phi = 2 * np.pi * np.arange(2 * count) / (2 * count)
    theta, phi = np.meshgrid(np.arccos(z), phi, indexing="ij")
    return theta, phi, np.repeat(w[:, None], 2 * count, 1) * np.pi / count


@pytest.mark.parametrize("n", range(7))
def test_formulas_26_28_satisfy_the_relations(n):
    h, up, down = S.irreducible(n)
    assert np.allclose(bracket(h, up), 2 * up)
    assert np.allclose(bracket(h, down), -2 * down)
    assert np.allclose(bracket(up, down), h)


def test_irreducible_commutant_is_scalar():
    for n in range(1, 5):
        one = np.eye(n + 1)
        rows = [np.kron(a, one) - np.kron(one, a.T) for a in S.irreducible(n)]
        assert (n + 1) ** 2 - np.linalg.matrix_rank(np.vstack(rows)) == 1


def test_binary_forms():
    rng = np.random.default_rng(0)
    g, h = (expm(np.array([[a, b], [c, -a]])) for a, b, c in rng.normal(size=(2, 3)))
    for n in (1, 2, 5):
        assert np.allclose(S.form_matrix(g @ h, n), S.form_matrix(g, n) @ S.form_matrix(h, n))
        step = 1e-6
        up = (S.form_matrix([[1, step], [0, 1]], n) - np.eye(n + 1)) / step
        assert np.allclose(np.diag(up, 1), np.arange(1, n + 1), atol=1e-4)
        # задача 5 автора: ядро
        assert np.allclose(S.form_matrix([[-1, 0], [0, -1]], n), (-1) ** n * np.eye(n + 1))


def test_thm3_complete_reducibility_by_weights():
    def weights(m, n):
        return np.diag(S.tensor(S.irreducible(m), S.irreducible(n))[0]).astype(int)

    for m in range(5):
        for n in range(5):
            assert S.highest_weights(weights(m, n)) == list(range(m + n, abs(m - n) - 1, -2))


def test_example1_so4():
    rng = np.random.default_rng(1)
    p, q = (v / np.linalg.norm(v) for v in rng.normal(size=(2, 4)))
    back = q * np.array([1, -1, -1, -1])
    r = np.array([quat_mul(quat_mul(p, e), back) for e in np.eye(4)]).T
    assert np.allclose(r @ r.T, np.eye(4))
    assert np.linalg.det(r) == pytest.approx(1)
    # ядро — (1, 1) і (−1, −1); пара (1, −1) діє як x ↦ −x (у книзі, с. 557, — друкарська помилка)
    one = np.array([1.0, 0, 0, 0])
    for a, b, sign in ((one, one, 1), (-one, -one, 1), (one, -one, -1)):
        moved = np.array([quat_mul(quat_mul(a, e), b) for e in np.eye(4)])
        assert np.allclose(moved, sign * np.eye(4))


def test_problem3_so3_has_no_ideals():
    a = np.array([0.3, -1.2, 0.4])
    images = np.array([np.cross(a, e) for e in np.eye(3)])
    second = np.array([np.cross(v, e) for v in images for e in np.eye(3)])
    assert np.linalg.matrix_rank(np.vstack([images, second])) == 3


# ── Задачі ──────────────────────────────────────────────────────────────────────────────────


def test_task_shells():
    for k in range(6):
        assert S.shell(k) == list(range(k + 1))
        assert sum(2 * m + 1 for m in S.shell(k)) == (k + 1) ** 2
    assert [2 * n * n for n in (1, 2, 3, 4)] == [2, 8, 18, 32]
    assert 13.6057 * (1 / 4 - 1 / 9) == pytest.approx(1.8897, abs=1e-3)


def test_task_aurora():
    # вектор (старша вага 2) між l = 0 і l = 2 (ваги 0 і 4) не веде
    def reach(a):
        return S.highest_weights(
            np.diag(S.tensor(S.irreducible(2), S.irreducible(a))[0]).astype(int)
        )

    assert 4 not in reach(0)
    assert reach(0) == [2]
    assert reach(4) == [6, 4, 2]
    assert 1239.84 / (4.190 - 1.967) == pytest.approx(557.7, abs=0.2)
    assert 1239.84 / 1.967 == pytest.approx(630.3, abs=0.2)


def test_task_sky():
    theta, phi, w = _sphere()
    rng = np.random.default_rng(2)
    a = rng.normal(size=5)

    def field(t, f):
        return sum(c * S.real_harmonic(2, m, t, f) for c, m in zip(a, range(-2, 3), strict=True))

    assert S.power(field(theta, phi), 2, theta, phi, w) == pytest.approx((a**2).sum())
    points = np.stack([np.sin(theta) * np.cos(phi), np.sin(theta) * np.sin(phi), np.cos(theta)])
    x, y, z = np.einsum("ij,j...->i...", turn([0.7, -0.4, 1.1]), points)
    turned = field(np.arccos(z), np.arctan2(y, x))
    assert S.power(turned, 2, theta, phi, w) == pytest.approx((a**2).sum())
    assert S.power(turned, 3, theta, phi, w) == pytest.approx(0, abs=1e-20)
    assert math.sqrt(2 / 5) == pytest.approx(0.63, abs=0.005)
    assert chi2.cdf(1.0, 5) == pytest.approx(0.037, abs=0.001)


def test_task_delta():
    # перший множник — піон (π⁺, π⁰, π⁻), другий — нуклон (p, n)
    state = S.lowering_vector(2, 1, 2)
    assert state[2, 0] ** 2 == pytest.approx(1 / 3)  # π⁻p
    assert state[1, 1] ** 2 == pytest.approx(2 / 3)  # π⁰n
    top = S.lowering_vector(2, 1, 0)[0, 0] ** 2
    elastic, charge = state[2, 0] ** 4, state[2, 0] ** 2 * state[1, 1] ** 2
    assert [top / elastic, charge / elastic] == pytest.approx([9, 2])
    assert top / (elastic + charge) == pytest.approx(3)
