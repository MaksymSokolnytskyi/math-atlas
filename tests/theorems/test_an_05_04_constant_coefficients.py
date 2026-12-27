"""§05.04 Шварца (т. 2, с. 58–77): експонента, корені кратності p, формула Гевісайда, обмеженість."""

from __future__ import annotations

import math

import numpy as np
import pytest
from hypothesis import given, settings
from hypothesis import strategies as st

from mathkit.core import constant_ode as C
from mathkit.core import ode as D

seeds = st.integers(0, 10_000)
ROOTS = [
    [(3.0, 1), (2.0, 1)],
    [(-1.0, 2), (0.5, 1)],
    [(-1 + 2j, 1), (-1 - 2j, 1), (0.0, 2)],
    [(1j, 2), (-1j, 2)],
    [(-0.5, 3)],
]


def rand(seed, n=3):
    return np.random.default_rng(seed).normal(size=(n, n))


@given(seeds)
@settings(max_examples=20, deadline=None)
def test_thm16_exponential(seed):
    a = rand(seed)
    b = a @ a - 2 * a  # комутує з a
    assert np.allclose(C.expm(a + b), C.expm(a) @ C.expm(b), rtol=1e-6, atol=1e-6)
    assert np.allclose(C.expm(a) @ C.expm(-a), np.eye(3), atol=1e-8)
    assert np.linalg.norm(C.expm(a), 2) <= math.exp(np.linalg.norm(a, 2)) * (1 + 1e-9)
    assert np.linalg.det(C.expm(a)) == pytest.approx(math.exp(np.trace(a)), rel=1e-6)
    h = 1e-5
    d = (C.expm((1 + h) * a) - C.expm((1 - h) * a)) / (2 * h)
    assert np.allclose(d, a @ C.expm(a), atol=1e-4 * (1 + np.abs(d).max()))


def test_noncommuting_exponentials():
    a, b = np.array([[0, 1], [0, 0.0]]), np.array([[0, 0], [1, 0.0]])
    assert np.max(abs(C.expm(a + b) - C.expm(a) @ C.expm(b))) > 0.4


@given(seeds)
@settings(max_examples=10, deadline=None)
def test_eq15_forced(seed):
    a = rand(seed)
    c, y0 = np.random.default_rng(seed + 1).normal(size=(2, 3))
    xs = np.linspace(0, 1, 401)
    w = np.ones(401)
    w[1:-1:2], w[2:-1:2] = 4, 2
    integral = (
        sum(wi * C.expm((1 - s) * a) @ (c * math.sin(3 * s)) for wi, s in zip(w, xs, strict=True))
        / 1200
    )
    direct = D.rk4(lambda x, y: a @ y + c * math.sin(3 * x), 0, y0, 1)[1][-1]
    assert np.allclose(C.expm(a) @ y0 + integral, direct, atol=1e-6)


def test_thm17_root_subspaces():
    # клітина порядку 2 для r = −1 і корінь 2 у «косому» базисі
    s = np.array([[1, 2, 0], [0, 1, 1], [1, 0, 1.0]])
    a = s @ np.array([[-1, 1, 0], [0, -1, 0], [0, 0, 2.0]]) @ np.linalg.inv(s)
    y0 = np.array([1, -2, 0.5])
    c = np.linalg.solve(s, y0)
    u1, u2 = s[:, :2] @ c[:2], s[:, 2] * c[2]
    for t in (0.3, 1.7):
        f = math.exp(-t) * (u1 + t * (a + np.eye(3)) @ u1) + math.exp(2 * t) * u2
        assert np.allclose(f, C.expm(t * a) @ y0)


@pytest.mark.parametrize("roots", ROOTS)
def test_thm18_independence(roots):
    # вронскіан p розв'язків (43) у нулі ненульовий: похідні x^k/k! e^{rx} — (62)
    p = sum(m for _, m in roots)
    w = [
        [math.comb(q, k) * r ** (q - k) if q >= k else 0 for q in range(p)]
        for r, m in roots
        for k in range(m)
    ]
    assert abs(np.linalg.det(np.array(w, complex))) > 1e-9


@pytest.mark.parametrize("roots", ROOTS)
def test_thm20_heaviside(roots):
    coeffs = C.poly_from_roots(roots)
    z = 1.7 + 0.9j
    assert sum(c / (z - r) ** (k + 1) for r, k, c in C.heaviside(roots)) == pytest.approx(
        1 / np.polyval(coeffs, z)
    )
    eta = C.impulse_response(roots)
    m = C.companion(coeffs)
    for x in (0.0, 0.4, 1.3):
        assert eta(x) == pytest.approx(C.expm(x * m)[0, -1], abs=1e-9)


@pytest.mark.parametrize("roots", ROOTS)
def test_eq49_basis(roots):
    coeffs = C.poly_from_roots(roots)
    p = len(coeffs) - 1
    e = C.expm(0.8 * C.companion(coeffs))
    derivs = e[:, -1]  # η, η', …, η^{(p−1)} у точці 0,8
    for i in range(p):
        assert C.basis_from_eta(derivs, coeffs, i) == pytest.approx(e[0, i], abs=1e-9)


def test_ex63_66():
    assert np.allclose(C.poly_from_roots([(3, 1), (2, 1)]), [1, -5, 6])
    eta = C.impulse_response([(3, 1), (2, 1)])
    assert eta(0.7) == pytest.approx(math.exp(2.1) - math.exp(1.4))


def test_thm21_bounded():
    j = np.array([[0, 1], [0, 0.0]])
    rot = np.array([[0, -1], [1, 0.0]])
    zero = np.zeros((2, 2))
    assert C.bounded_forward(np.block([[rot, zero], [zero, rot]]))
    assert not C.bounded_forward(np.block([[rot, np.eye(2)], [zero, rot]]))  # кратні ±i з клітиною
    assert C.bounded_forward(zero)
    assert not C.bounded_forward(j)
    assert C.bounded_forward(j - np.eye(2))
    assert not C.bounded_forward(np.diag([-1.0, 0.01]))


@given(seeds)
@settings(max_examples=20, deadline=None)
def test_thm21_agrees_with_growth(seed):
    a = rand(seed)
    top = np.linalg.eigvals(a).real.max()
    if abs(top) < 0.1:
        return
    big = np.linalg.norm(C.expm(60 / abs(top) * a), 2)
    assert (big < 1) == C.bounded_forward(a)


def test_transient_growth():
    # стійка, але ненормальна: exp(tA) спершу росте
    a = np.array([[-1, 20], [0, -2.0]])
    norms = [np.linalg.norm(C.expm(t * a), 2) for t in np.linspace(0, 10, 101)]
    assert C.bounded_forward(a)
    assert max(norms) == pytest.approx(5, abs=0.2)
    assert norms[-1] < 1e-2


# ── вправи й задачі ────────────────────────────────────────────────────────────


def test_ex_resonant_ansatz():
    # y'' − 2y' + y = e^x: частинний розв'язок x²e^x/2
    f = lambda x: np.array([x * x / 2 * math.exp(x), (x + x * x / 2) * math.exp(x)])  # noqa: E731
    assert (
        D.residual(f, lambda x, z: np.array([z[1], 2 * z[1] - z[0] + math.exp(x)]), [0, 0.5, 1])
        < 1e-6
    )


def test_task_critical_damping():
    # y'' + 2γy' + y = 0, y(0) = 1, y'(0) = 0: найповільніший показник найменший при γ = 1
    rate = lambda g: max(np.roots([1, 2 * g, 1]).real)  # noqa: E731
    gs = np.linspace(0.2, 3, 281)
    assert gs[int(np.argmin([rate(g) for g in gs]))] == pytest.approx(1)
    assert rate(2) == pytest.approx(-2 + math.sqrt(3))


def test_task_coupled_pendulums():
    k = 0.1
    w, v = C.normal_modes([[1 + k, -k], [-k, 1 + k]])
    assert np.allclose(w, [1, math.sqrt(1.2)])
    t = np.linspace(0, 60, 6001)
    x = (np.cos(w[0] * t) + np.cos(w[1] * t)) / 2  # перший маятник, x(0) = (1, 0)
    y = (np.cos(w[0] * t) - np.cos(w[1] * t)) / 2
    swap = math.pi / (w[1] - w[0])
    assert swap == pytest.approx(32.9, abs=0.1)
    i = int(np.argmin(abs(t - swap)))
    assert max(abs(x[i - 200 : i + 200])) < 0.2 < 0.95 < max(abs(y[i - 400 : i + 400]))
    assert np.allclose(v[:, 0] / v[0, 0], [1, 1])


def test_task_routh_hurwitz():
    for a, b, c in ((1, 2, 1), (1, 1, 2), (3, 1, 2.9), (2, 1, 3)):
        stable = max(np.roots([1, a, b, c]).real) < 0
        assert C.is_hurwitz([1, a, b, c]) == stable == (a * b > c)


@given(st.lists(st.floats(0.1, 5), min_size=2, max_size=5))
@settings(max_examples=60, deadline=None)
def test_hurwitz_criterion(c):
    top = max(np.roots([1, *c]).real)
    if abs(top) > 1e-6:
        assert C.is_hurwitz([1, *c]) == (top < 0)


def test_task_heaviside_rlc():
    # y''' + 4y'' + 5y' + 2y = 0 ⇒ (z + 1)²(z + 2): η = (x − 1)e^{−x} + e^{−2x}
    assert np.allclose(C.poly_from_roots([(-1, 2), (-2, 1)]), [1, 4, 5, 2])
    eta = C.impulse_response([(-1, 2), (-2, 1)])
    for x in (0.0, 0.5, 2.0):
        assert eta(x) == pytest.approx((x - 1) * math.exp(-x) + math.exp(-2 * x), abs=1e-12)


def test_task_stiff():
    a = np.array([[-1, 0], [0, -1000.0]])
    ok, bad = C.euler_path(a, [1, 1], 0.0019, 400), C.euler_path(a, [1, 1], 0.0021, 400)
    assert abs(ok[-1, 1]) < 1e-9
    assert abs(bad[-1, 1]) > 1e9
    y = C.euler_path(a, [1, 1], 0.1, 10, implicit=True)[-1]
    assert y[0] == pytest.approx(1.1**-10)
    assert abs(y[1]) < 1e-19


def test_task_phonons():
    n = 12
    w, _ = C.normal_modes(C.chain(n, periodic=True))
    assert np.allclose(w, sorted(2 * abs(math.sin(math.pi * k / n)) for k in range(n)), atol=1e-6)
    w, _ = C.normal_modes(C.chain(n))
    assert np.allclose(w, [2 * math.sin(math.pi * k / (2 * (n + 1))) for k in range(1, n + 1)])
