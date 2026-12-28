"""Арнольд, §14: норма, ряд експоненти, зсув многочленів, нільпотентні оператори, квазімногочлени; задачі."""

import math

import numpy as np
import pytest
from hypothesis import given
from hypothesis import strategies as st
from hypothesis.extra.numpy import arrays
from scipy.linalg import expm

from mathkit.core import exponential as X

matrices = arrays(float, (3, 3), elements=st.floats(-2, 2))


@given(matrices, matrices)
def test_operator_norm(a, b):
    def norm(m):
        return np.linalg.norm(m, 2)

    assert norm(a + b) <= norm(a) + norm(b) + 1e-9
    assert norm(a @ b) <= norm(a) * norm(b) + 1e-9
    # задача 3: найдовший стовпець ≤ ‖A‖ ≤ корінь із суми квадратів
    assert (a**2).sum(0).max() <= norm(a) ** 2 + 1e-9
    assert norm(a) ** 2 <= (a**2).sum() + 1e-9


@given(matrices)
def test_series_converges_uniformly(a):
    size = np.linalg.norm(a, 2)
    for m in (12, 20):
        if size < m + 1:
            assert np.linalg.norm(expm(a) - X.partial_sum(a, m), 2) <= X.tail_bound(size, m) * (
                1 + 1e-9
            ) + 1e-9 * math.exp(size)


def test_four_exponentials():
    t = 0.7
    e, c, s = math.exp, math.cos(t), math.sin(t)
    cases = (
        ([[1, 0], [0, 2]], [[e(t), 0], [0, e(2 * t)]]),
        ([[0, 1], [0, 0]], [[1, t], [0, 1]]),
        ([[0, 1], [-1, 0]], [[c, s], [-s, c]]),
        ([[0, 1, 0], [0, 0, 1], [0, 0, 0]], [[1, t, t * t / 2], [0, 1, t], [0, 0, 1]]),
    )
    for a, answer in cases:
        assert np.allclose(X.partial_sum(t * np.array(a, float), 25), answer)


def test_example_own_basis():
    e2 = math.exp(2)
    assert np.allclose(
        X.partial_sum(np.ones((2, 2)), 40), np.array([[e2 + 1, e2 - 1], [e2 - 1, e2 + 1]]) / 2
    )


@given(
    st.lists(st.floats(-3, 3), min_size=4, max_size=4),
    st.floats(-1.5, 1.5),
    st.floats(-2, 2),
    st.floats(-2, 2),
)
def test_exponential_of_derivative_is_shift(coef, rate, t, x):
    moved = X.jordan_exp(rate, 4, t) @ np.array(coef)
    assert X.quasi_value(moved, rate, x) == pytest.approx(
        X.quasi_value(coef, rate, x + t), abs=1e-6
    )
    assert np.allclose(X.jordan_exp(rate, 4, t), expm(t * X.jordan_block(rate, 4)))


def test_shift_fails_without_analyticity():
    # усі похідні e^{−1/x²} у нулі — нулі, а зсув не нуль; ряд для 1/(1+x²) у нулі розбігається при t = 1,1
    assert math.exp(-1 / 0.5**2) > 0.01
    terms = [(-1) ** k * 1.1 ** (2 * k) for k in range(60)]
    assert abs(terms[-1]) > 1e4


def test_nilpotent():
    rng = np.random.default_rng(1)
    a = np.triu(rng.normal(size=(5, 5)), 1)
    assert np.allclose(np.linalg.matrix_power(a, 5), 0)
    assert np.allclose(X.nilpotent_exp(a), expm(a))
    # норма й спектр — різні речі
    n = np.array([[0.0, 1], [0, 0]])
    assert np.linalg.norm(n, 2) == pytest.approx(1)
    assert np.allclose(np.linalg.eigvals(n), 0)


def test_task_lift():
    total, top, parts = X.lift(100, 1, 1)
    assert total == pytest.approx(1 + math.sqrt(401))
    assert total == pytest.approx(21.02, abs=0.01)
    assert top == pytest.approx(9.51, abs=0.01)
    assert np.allclose(X.lift_state(total, parts)[:3], [100, 0, 0], atol=1e-9)
    states = np.array([X.lift_state(t, parts) for t in np.linspace(0, total, 400)])
    assert np.abs(states[:, 2]).max() <= 1 + 1e-9
    assert states[:, 1].max() == pytest.approx(top, abs=1e-3)


def test_task_rod():
    g, n0 = 0.3, 1.6
    quarter = math.pi / 2 / g
    assert quarter == pytest.approx(5.24, abs=0.01)
    assert np.allclose(X.rod(g, n0, 1.3) @ X.rod(g, n0, 2.1), X.rod(g, n0, 3.4))
    assert np.allclose(X.rod(g, n0, 4 * quarter), np.eye(2), atol=1e-12)
    assert np.allclose(X.rod(g, n0, 2 * quarter), -np.eye(2), atol=1e-12)
    d = X.working_distance(g, n0, 0.9 * quarter)
    assert d == pytest.approx(0.33, abs=0.005)
    m = X.gap(d) @ X.rod(g, n0, 0.9 * quarter)
    assert m[0, 0] == pytest.approx(0, abs=1e-12)


def test_task_edge():
    assert np.allclose(X.edge_derivative(3), [-1.5, 2, -0.5])
    c = X.edge_derivative(5)
    assert np.allclose(c, [-25 / 12, 4, -3, 4 / 3, -1 / 4])
    temps = [20.0, 28.25, 34.0, 38.75, 44.0]
    assert np.dot(c, temps) == pytest.approx(10)


def test_task_pipeline():
    x = X.chain_quantile(5, 0.99)
    assert x == pytest.approx(11.60, abs=0.01)
    assert X.chain_quantile(1, 0.99) == pytest.approx(math.log(100))
    # той самий хвіст — із матричної експоненти
    a = -np.eye(5) + np.eye(5, k=-1)
    assert expm(3.0 * a)[:, 0].sum() == pytest.approx(float(X.chain_tail(3.0, 5)))
    # заощаджені 10 мс: прибрати один етап чи пришвидшити всі на 20 % — середнє однакове, p99 різний
    assert 10 * X.chain_quantile(4, 0.99) == pytest.approx(100.5, abs=0.1)
    assert 8 * x == pytest.approx(92.8, abs=0.1)
