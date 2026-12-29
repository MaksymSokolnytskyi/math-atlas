"""Шабат, ч. 2, §7: продовження за Гартогсом, усувні особливості, F-опуклі оболонки; задачі про
аномалії, екстраполяцію, небачені значення та збіг власних чисел."""

import numpy as np
import pytest
from hypothesis import example, given
from hypothesis import strategies as st

from mathkit.core import holomorphic_hulls as H

CIRCLE = np.exp(2j * np.pi * np.arange(256) / 256)


def test_hartogs_extension():
    """Інтеграл Коші за z₂ по |z₂| = 1 дає продовження; для 1/(z₂ − z₁ − 1/2) голка умову порушує."""

    def extend(f, z1, z2):
        return (f(z1, CIRCLE) * CIRCLE / (CIRCLE - z2)).mean()

    entire = lambda a, b: np.exp(a * b) + b**3  # noqa: E731
    assert extend(entire, 0.4j, 0.3) == pytest.approx(entire(0.4j, 0.3))
    pole = lambda a, b: 1 / (b - a - 0.5)  # noqa: E731
    assert abs(extend(pole, 0.1, 0.2) - pole(0.1, 0.2)) > 0.1


def test_ramp_changes_the_sign():
    """Шлях у паркінгу: arg z₁ змінюється на −2π, корінь — на протилежний."""
    turn = np.radians(np.concatenate([np.linspace(45, -45, 30), np.linspace(-45, -315, 80)]))
    z = 0.65 * np.exp(1j * turn)
    root = np.sqrt(z[0]) * np.exp(0.5j * np.cumsum(np.angle(z[1:] / z[:-1])))
    assert z[-1] == pytest.approx(z[0]) and root[-1] == pytest.approx(-np.sqrt(z[0]))


def test_union_of_bidiscs():
    """1/(z₁z₂ − c) голоморфна в об'єднанні {|z₁|<1, |z₂|<2} і {|z₁|<2, |z₂|<1} лише при |c| ≥ 2."""
    r = np.random.default_rng(0)
    a, b = r.uniform(0, 1, 5000), r.uniform(0, 2, 5000)
    assert (a * b).max() < 2 and (a * b).max() > 1.9
    assert np.sqrt(1.96) * np.sqrt(1.96) < 2  # точка (1.4, 1.4) поза об'єднанням, але в оболонці


@given(st.integers(1, 25), st.floats(-3, 3), st.floats(-3, 3))
@example(1, -2.0, -0.0)
def test_bernstein_walsh(degree, x, y):
    """Для многочлена Чебишова: |T_n(z)| ≤ e^{n g(z)}, і g = 0 саме на відрізку."""
    z = complex(x, y)
    value = np.polynomial.chebyshev.chebval(z, [0] * degree + [1])
    assert abs(value) <= np.exp(degree * H.green_segment(z)) * (1 + 1e-9)
    assert H.green_segment(z) >= -1e-12


def test_exponential_class():
    """F = {c·e^z}: стійкий до похідних, ℂ — область голоморфності e^z, а оболонка нуля — півплощина."""
    z = np.array([-50, -3 + 4j, -1e-9, 1e-9, 2])
    assert ((np.abs(np.exp(z)) <= 1) == [True, True, True, False, False]).all()


def _ring():
    r = np.random.default_rng(0)
    return np.sqrt(r.uniform(0.8**2, 1, 3000)) * np.exp(2j * np.pi * r.uniform(size=3000))


def test_task_anomaly():
    z = _ring()
    for features, noticed in (
        (lambda q: H.powers(q, 8), False),
        (lambda q: H.plane_monomials(q, 8), True),
    ):
        limit = np.quantile(H.largest_square(features, z, z), 0.99)
        centre, outside, inside = H.largest_square(features, z, np.array([0, 1.3, 0.9]))
        assert outside > limit > inside
        assert (centre > limit) == noticed


def test_task_reach():
    assert [round(H.reach(d, 100), 2) for d in (3, 10, 20)] == [3.01, 1.14, 1.04]
    assert np.exp(10 * H.green_segment(H.reach(10, 100))) == pytest.approx(200, rel=1e-3)


def test_task_unseen():
    r = np.random.default_rng(1)
    size, n = 200_000, 40_000
    p = 1 / (np.arange(1, size + 1) + 50) ** 1.05
    s = r.choice(size, size=5 * n, p=p / p.sum())
    seen, phi = len(np.unique(s[:n])), H.repeats(s[:n])
    truth = {t: len(np.unique(s[: int(n * (1 + t))])) - seen for t in (0.5, 1, 2, 4)}
    assert H.unseen_series(phi, 0.5) == pytest.approx(truth[0.5], rel=0.03)
    assert abs(H.unseen_series(phi, 2)) > 1e6
    for t, tolerance in ((0.5, 0.03), (1, 0.04), (2, 0.06), (4, 0.13)):
        assert H.unseen_continued(phi, t) == pytest.approx(truth[t], rel=tolerance)


def test_continuation_is_the_same_function():
    """Точний приклад: Σ(1 − e^{−λt})e^{−λ} за експоненційного λ дає t/(2(2 + t)) — перший член за w."""
    phi = 0.5 ** (np.arange(1, 60) + 1.0)  # E Φ_i = ∫e^{−2λ}λ^i/i! dλ = 2^{−i−1}
    for t in (0.5, 5, 100):
        assert H.unseen_continued(phi, t, 8) == pytest.approx(0.5 * t / (2 + t))
    assert H.unseen_series(phi, 0.5) == pytest.approx(0.1)


def test_task_merge():
    d = np.array([0, 1e-14, 1e-9, 1e-3, 2])
    exact = np.exp(0.3 + d / 2) * np.where(d > 0, np.sinh(d / 2) / np.where(d > 0, d / 2, 1), 1)
    assert H.cauchy_difference(np.exp, 0.3 + 0 * d, 0.3 + d) == pytest.approx(exact, rel=1e-12)
    naive = H.naive_difference(np.exp, 0.3, 0.3 + d)
    assert np.isnan(naive[0]) and abs(naive[1] / exact[1] - 1) > 1e-4


def test_matrix_derivative():
    r = np.random.default_rng(0)
    v = np.linalg.qr(r.normal(size=(5, 5)))[0]
    h = (v * np.array([1, 1, 1, -0.5, 2.0])) @ v.T  # потрійне власне число
    e = r.normal(size=(5, 5))
    e = e + e.T
    step = 1e-5
    numeric = (
        H.matrix_function(np.exp, h + step * e) - H.matrix_function(np.exp, h - step * e)
    ) / (2 * step)
    assert H.matrix_derivative(np.exp, h, e) == pytest.approx(numeric, abs=1e-6)
