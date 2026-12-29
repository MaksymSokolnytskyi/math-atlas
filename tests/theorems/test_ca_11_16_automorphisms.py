"""Шабат, ч. 2, §16: єдиність за лінійною частиною, лема Шварца, приклад Фату, автоморфізми кулі й полікруга; задачі."""

import numpy as np
from hypothesis import given, settings
from hypothesis import strategies as st

from mathkit.core import domain_automorphisms as D

seeds = st.integers(0, 10_000)
quick = settings(max_examples=25, deadline=None)


def point(rng, radius=1.0, n=2):
    v = rng.normal(size=n) + 1j * rng.normal(size=n)
    return radius * v / np.linalg.norm(v)


@quick
@given(st.complex_numbers(min_magnitude=0.01, max_magnitude=1), st.integers(2, 4))
def test_iterates_accumulate_the_first_term(c, order):
    """с. 534–535: у f = z + c·zᵏ + … ітерації мають коефіцієнт μ·c — обмеженими вони бути не можуть."""
    coefficients = np.zeros(order + 1, complex)
    coefficients[1], coefficients[order] = 1, c
    current = coefficients.copy()
    for _ in range(9):
        out, power = np.zeros(order + 1, complex), np.array([1] + [0] * order, complex)
        for k in range(1, order + 1):
            power = np.convolve(power, current)[: order + 1]
            out += coefficients[k] * power
        current = out
    assert np.isclose(current[order], 10 * c) and np.isclose(current[1], 1)


@quick
@given(seeds, st.floats(0.05, 0.95))
def test_ball_map(seed, size):
    rng = np.random.default_rng(seed)
    a, sphere, inside = point(rng, size), point(rng), point(rng, 0.4)
    assert np.allclose(D.ball_map(a[None], a), 0)
    assert np.isclose(np.linalg.norm(D.ball_map(sphere[None], a)), 1)
    b = D.ball_map(inside[None], a)
    # формула 1 − |w|² = (1 − |a|²)(1 − |z|²)/|1 − (z, a)|²
    assert np.isclose(
        1 - np.linalg.norm(b) ** 2, (1 - size**2) * (1 - 0.16) / abs(1 - np.vdot(a, inside)) ** 2
    )


@quick
@given(seeds, st.complex_numbers(max_magnitude=5))
def test_formula_five_needs_conjugate(seed, lam):
    """с. 548: з λ̄ у другій координаті сфера переходить у сферу; з самим λ — ні (якщо λ не дійсне)."""
    rng = np.random.default_rng(seed)
    a, z = point(rng, 0.6), point(rng)
    assert np.isclose(np.linalg.norm(D.ball_formula(z, a, lam, 0.3, 1.2)), 1)


def test_matrices_seven_do_not_form_a_group():
    """с. 548: добуток двох матриць (7) може мати нуль у лівому верхньому куті, а в (7) його не буває."""

    def u(lam, s, t):
        return (
            np.diag([np.exp(1j * s), np.exp(1j * t)])
            @ np.array([[1, lam], [np.conj(lam), -1]])
            / np.sqrt(1 + abs(lam) ** 2)
        )

    product = u(1, 0, 0) @ u(1, 0, np.pi)
    assert abs(product[0, 0]) < 1e-12 and np.allclose(product @ product.conj().T, np.eye(2))


def test_positive_matrices_are_not_a_group():
    """с. 546: добуток двох додатних самоспряжених матриць не самоспряжений."""
    product = np.array([[2.0, 1], [1, 1]]) @ np.diag([1.0, 3])
    assert not np.allclose(product, product.T)


def test_fatou_example():
    rng = np.random.default_rng(1)
    z1, z2 = rng.uniform(-3, 3, (2, 200))
    f = D.fatou_map(z1, z2)
    assert np.allclose(D.step(*f), D.fatou_map(-z1 / 2, z2 / 2))
    assert np.all(D.fate(*f) == 0)  # образ лежить у басейні нуля
    h = 1e-5
    a, b = z1[:20] / 3, z2[:20] / 3
    along = np.subtract(D.fatou_map(a + h, b), D.fatou_map(a - h, b)) / (2 * h)
    across = np.subtract(D.fatou_map(a, b + h), D.fatou_map(a, b - h)) / (2 * h)
    assert np.allclose(along[0] * across[1] - along[1] * across[0], 1, atol=1e-5)


@quick
@given(st.floats(5 / 3, 6), st.floats(1, 3), st.floats(0, 6.3))
def test_fatou_misses_an_open_set(a, ratio, turn):
    u, v = a, a * ratio * np.exp(1j * turn)
    for _ in range(5):
        size = abs(v)
        u, v = D.step(u, v)
        assert abs(v) >= size * (1 - 1e-9)


@quick
@given(seeds, st.integers(1, 5000), st.integers(1, 6))
def test_task_orders(seed, size, rounds):
    keys = [int(k) for k in np.random.default_rng(seed).integers(1, 2**62, rounds)]
    n = np.arange(size)
    hidden = D.disguise(n, size, keys) if size > 1 else n
    assert np.array_equal(np.sort(hidden), n)
    if size > 1:
        assert np.array_equal(D.disguise(hidden, size, keys, back=True), n)


def test_task_orders_numbers():
    n = np.arange(10**6)
    hidden = D.disguise(n, 10**6, (11, 22, 33, 44))
    assert len(np.unique(hidden)) == 10**6 and abs(np.corrcoef(n, hidden)[0, 1]) < 0.01
    assert hidden[:3].tolist() == [840187, 946719, 419399]


def test_task_turn():
    for v, degrees in ((0.5, 8.21), (0.9, 42.90)):
        assert np.isclose(np.degrees(D.turn([v, 0], [0, v])), degrees, atol=0.01)
        assert np.isclose(
            np.degrees(D.turn([v, 0], [0, v])),
            90 - 2 * np.degrees(np.arctan(np.sqrt(1 - v**2))),
            atol=1e-4,
        )
    assert np.isclose(D.turn([0.01, 0], [0, 0.01]), 0.01**2 / 2, rtol=1e-3)
    assert abs(D.turn([0.6, 0], [0.8, 0])) < 1e-9


@quick
@given(st.floats(0, 2 * np.pi), seeds)
def test_task_descent(angle, seed):
    start = np.random.default_rng(seed).normal(size=2)
    m = np.diag([25.0, 1.0])
    straight = D.rotated_descent(m, start, 0, 40, 0.03, "plain")
    assert np.allclose(D.rotated_descent(m, start, angle, 40, 0.03, "plain"), straight)
    quarter = D.rotated_descent(m, start, np.pi / 2, 40, 0.05, "adam")
    assert np.allclose(quarter, D.rotated_descent(m, start, 0, 40, 0.05, "adam"))


def test_task_descent_numbers():
    ends = [
        np.linalg.norm(D.rotated_descent(np.diag([25.0, 1.0]), np.ones(2), t, 60, 0.05, "adam")[-1])
        for t in (0, 0.4, np.pi / 4)
    ]
    assert np.allclose(ends, [0.03, 0.38, 0.71], atol=0.01)


def test_task_threshold():
    slope = (6 - np.sqrt(52)) / 8
    e = 1e-3
    assert D.fate(1 + e, 1 + slope * e - 1e-5) == 0 < D.fate(1 + e, 1 + slope * e + 1e-5)
    assert D.fate(0.9, 1.01) == 0 < D.fate(1.1, 1.01)
