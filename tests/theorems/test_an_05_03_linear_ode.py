"""§05.03 Шварца (т. 2, с. 37–58): лінійні рівняння, резольвента, варіація сталих, рівняння у варіаціях."""

from __future__ import annotations

import math

import numpy as np
import pytest
from hypothesis import given, settings
from hypothesis import strategies as st

from mathkit.core import linear_ode as R
from mathkit.core import ode as D

seeds = st.integers(0, 10_000)


def system(seed, n=3):
    rng = np.random.default_rng(seed)
    p, q, w = rng.normal(size=(n, n)) / 2, rng.normal(size=(n, n)) / 2, rng.uniform(0.5, 2)
    return lambda x: p * math.cos(w * x) + q


@given(seeds)
@settings(max_examples=10, deadline=None)
def test_thm9_global_and_bounded(seed):
    a = system(seed)
    y0 = np.random.default_rng(seed + 1).normal(size=3)
    xs, y = D.rk4(lambda x, v: a(x) @ v, 0, y0, 5, 1000)
    m = max(np.linalg.norm(a(x), 2) for x in xs)
    assert np.all(np.linalg.norm(y, axis=1) <= np.linalg.norm(y0) * np.exp(m * xs) + 1e-9)


@given(seeds)
@settings(max_examples=10, deadline=None)
def test_thm10_independence_is_decided_at_one_point(seed):
    rng = np.random.default_rng(seed)
    a = system(seed)
    v = rng.normal(size=(3, 2))
    r = R.resolvent(a, 2, 0)
    assert np.linalg.matrix_rank(r @ v) == 2
    dep = np.c_[v, v @ [1.0, -2.0]]
    assert np.linalg.matrix_rank(r @ dep, tol=1e-8) == 2


@given(seeds)
@settings(max_examples=10, deadline=None)
def test_thm11_resolvent_algebra(seed):
    a = system(seed)
    r21, r32, r31 = R.resolvent(a, 1.2, 0.3), R.resolvent(a, -0.5, 1.2), R.resolvent(a, -0.5, 0.3)
    assert np.allclose(r32 @ r21, r31, atol=1e-7)
    assert np.allclose(R.resolvent(a, 0.3, 1.2) @ r21, np.eye(3), atol=1e-7)


def test_thm12_13_derivatives_of_resolvent():
    a, h = system(5), 1e-4
    x, xi = 1.1, 0.2
    dx = (R.resolvent(a, x + h, xi) - R.resolvent(a, x - h, xi)) / (2 * h)
    dxi = (R.resolvent(a, x, xi + h) - R.resolvent(a, x, xi - h)) / (2 * h)
    r = R.resolvent(a, x, xi)
    assert np.allclose(dx, a(x) @ r, atol=1e-6)
    assert np.allclose(dxi, -r @ a(xi), atol=1e-6)


@given(seeds)
@settings(max_examples=10, deadline=None)
def test_thm15_variation_of_constants(seed):
    a = system(seed)
    rng = np.random.default_rng(seed)
    c, y0 = rng.normal(size=(2, 3))

    def b(x):
        return c * math.sin(2 * x)

    direct = D.rk4(lambda x, v: a(x) @ v + b(x), 0, y0, 2)[1][-1]
    assert np.allclose(R.variation_of_constants(a, b, 0, y0, 2), direct, atol=1e-6)
    # теорема 14: різниця двох розв'язків — розв'язок однорідного
    other = D.rk4(lambda x, v: a(x) @ v + b(x), 0, 2 * y0, 2)[1][-1]
    assert np.allclose(other - direct, R.resolvent(a, 2, 0) @ y0, atol=1e-7)


@given(seeds)
@settings(max_examples=10, deadline=None)
def test_liouville_formula(seed):
    a = system(seed)
    assert np.linalg.det(R.resolvent(a, 1.5, 0)) == pytest.approx(R.liouville(a, 0, 1.5), rel=1e-4)


def test_resolvent_is_not_exp_of_integral():
    # A(x) = [[0, 1], [x, 0]] не комутують між собою
    def a(x):
        return np.array([[0, 1], [x, 0.0]])

    def expm(m):
        out = term = np.eye(2)
        for k in range(1, 40):
            term = term @ m / k
            out = out + term
        return out

    naive = expm(np.array([[0, 2], [2, 0.0]]))  # ∫₀² A = [[0, 2], [2, 0]]
    exact = R.resolvent(a, 2, 0)
    assert np.max(abs(naive - exact)) > 0.5
    assert np.linalg.det(naive) == pytest.approx(np.linalg.det(exact)) == pytest.approx(1)
    assert np.allclose(R.peano_baker(a, 0, 2, 25, 2000), exact, atol=1e-4)
    d = np.diag([1.0, -2.0])  # комутативний випадок
    assert np.allclose(R.resolvent(lambda x: d * x, 2, 0), np.diag(np.exp([2.0, -4.0])), rtol=1e-6)


def test_wronskian_zero_without_dependence():
    # x² і x|x| незалежні на ]−1, 1[, а вронскіан тотожно нульовий: коефіцієнти мають бути неперервні
    x = np.linspace(-1, 1, 41)
    f, g, df, dg = x**2, x * abs(x), 2 * x, 2 * abs(x)
    assert np.allclose(f * dg - g * df, 0)
    assert np.linalg.matrix_rank(np.c_[f, g]) == 2


def test_eq41_green_function():
    # y'' = −y + B: η₁(x, ξ) = sin(x − ξ); y''' = B: (x − ξ)²/2
    osc = [lambda x: -1.0, lambda x: 0.0]
    assert R.green(osc, 2.0, 0.5) == pytest.approx(math.sin(1.5), abs=1e-8)
    zero = [lambda x: 0.0] * 3
    assert R.green(zero, 2.0, 0.5) == pytest.approx(1.5**2 / 2)
    xs = np.linspace(0, 2, 201)
    vals = np.array([math.sin(2 - s) * math.exp(-s) for s in xs])
    integral = np.sum((vals[1:] + vals[:-1]) / 2) * 0.01
    direct = D.rk4(lambda x, z: np.array([z[1], -z[0] + math.exp(-x)]), 0, [0, 0], 2)[1][-1, 0]
    assert integral == pytest.approx(direct, abs=1e-4)


def test_adjoint_equation_keeps_pairing():
    a = system(9)
    r = R.resolvent(a, 2, 0)
    adj = R.resolvent(lambda x: -a(x).T, 2, 0)
    assert np.allclose(adj.T @ r, np.eye(3), atol=1e-7)


@given(seeds)
@settings(max_examples=10, deadline=None)
def test_thm15_2_sensitivity(seed):
    rng = np.random.default_rng(seed)
    lam = rng.uniform(0.5, 1.5)

    def field(mu):
        return lambda x, y: np.array([y[1], -math.sin(y[0]) - mu * y[1] + math.cos(x)])

    def solve(mu):  # початкове значення теж залежить від λ
        return D.rk4(field(mu), 0, [mu**2, 1], 3)[1][-1]

    _, _, g = R.sensitivity(
        field(lam),
        lambda x, y: [[0, 1], [-math.cos(y[0]), -lam]],
        lambda x, y: [0, -y[1]],
        0,
        [lam**2, 1],
        [2 * lam, 0],
        3,
    )
    h = 1e-4
    assert np.allclose(g[-1], (solve(lam + h) - solve(lam - h)) / (2 * h), atol=1e-5)


def test_eq45_moving_initial_point():
    # y' = y, y(λ) = 1: f = e^{x−λ}, ∂f/∂λ = −e^{x−λ}; (45): z₀ = 0 − L·x₀' = −1
    lam, h = 0.3, 1e-5
    _, _, g = R.sensitivity(lambda x, y: y, lambda x, y: [[1]], lambda x, y: [0], lam, 1, -1, 2)
    assert g[-1, 0] == pytest.approx(-math.exp(2 - lam))
    assert (math.exp(2 - lam - h) - math.exp(2 - lam + h)) / (2 * h) == pytest.approx(g[-1, 0])


def test_quantum_resolvent_is_unitary():
    def h(t):
        return np.array([[0.5, np.exp(1j * t)], [np.exp(-1j * t), -0.5]])

    # iψ' = Hψ у дійсних координатах: ψ = u + iv
    def a(t):
        m = -1j * h(t)
        return np.block([[m.real, -m.imag], [m.imag, m.real]])

    r = R.resolvent(a, 4, 0, 2000)
    assert np.allclose(r.T @ r, np.eye(4), atol=1e-8)


# ── задачі ───────────────────────────────────────────────────────────────────


def test_task_reduction_of_order():
    # (1 − x²)y'' − 2xy' + 2y = 0, Y = x ⇒ другий розв'язок x·artanh x − 1
    def f(x):
        return np.array([x * math.atanh(x) - 1, math.atanh(x) + x / (1 - x * x)])

    res = D.residual(
        f, lambda x, z: np.array([z[1], (2 * x * z[1] - 2 * z[0]) / (1 - x * x)]), [0.1, 0.4, 0.7]
    )
    assert res < 1e-6
    for x in (0.1, 0.5):  # вронскіан x і цього розв'язку: 1/(1 − x²)
        assert x * f(x)[1] - f(x)[0] == pytest.approx(1 / (1 - x * x))


def test_task_resonance():
    # y'' + y = cos ωx, нульові дані
    def exact(x, w):
        return x * math.sin(x) / 2 if w == 1 else (math.cos(w * x) - math.cos(x)) / (1 - w * w)

    for w in (0.9, 1.0):
        z = D.rk4(lambda x, z, w=w: np.array([z[1], -z[0] + math.cos(w * x)]), 0, [0, 0], 20, 4000)[
            1
        ][-1, 0]
        assert z == pytest.approx(exact(20, w), abs=1e-6)
    assert max(abs(exact(x, 0.9)) for x in np.linspace(0, 200, 4001)) == pytest.approx(
        2 / 0.19, rel=0.02
    )


def test_task_kapitza_meissner():
    # y'' = ±k²y з перемиканням кожні τ: слід = 2 cos(kτ) ch(kτ)
    for s in (0.5, 1.5, 1.9, 4.0, 4.7):
        up = np.array([[math.cosh(s), math.sinh(s)], [math.sinh(s), math.cosh(s)]])
        down = np.array([[math.cos(s), math.sin(s)], [-math.sin(s), math.cos(s)]])
        assert np.trace(down @ up) == pytest.approx(2 * math.cos(s) * math.cosh(s))
    f = [abs(math.cos(s) * math.cosh(s)) < 1 for s in (0.5, 1.5, 1.8, 1.9, 4.0, 4.7)]
    assert f == [True, True, True, False, False, True]
    # межа першої смуги: cos s · ch s = −1
    lo, hi = 1.5, 2.0
    for _ in range(60):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if math.cos(mid) * math.cosh(mid) > -1 else (lo, mid)
    assert lo == pytest.approx(1.8751, abs=1e-4)


def test_mathieu_trace_limits():
    d = np.array([0.04, 0.25, 1.21])
    assert np.allclose(R.mathieu_trace(d, 0 * d), 2 * np.cos(2 * math.pi * np.sqrt(d)), atol=1e-5)
    assert abs(R.mathieu_trace(0.25, 0.1)) > 2  # параметричний резонанс при δ = 1/4
    assert (
        abs(R.mathieu_trace(-0.05, 0.45)) < 2 < abs(R.mathieu_trace(-0.05, 0.0))
    )  # перевернутий маятник


def test_task_rabi():
    om, det = 1.0, 0.7
    m = -1j * np.array([[det / 2, om / 2], [om / 2, -det / 2]])
    a = np.block([[m.real, -m.imag], [m.imag, m.real]])
    for t in (0.7, 2.0, 5.0):
        z = D.rk4(lambda x, v: a @ v, 0, [1, 0, 0, 0], t, 800)[1][-1]
        assert z[1] ** 2 + z[3] ** 2 == pytest.approx(float(R.rabi_probability(t, om, det)))
    assert R.rabi_probability(math.pi, 1, 0) == pytest.approx(1)


def test_task_adjoint_gradient():
    # y' = θy, ℓ = (y(1) − c)²/2 ⇒ dℓ/dθ = (y₀e^θ − c) y₀ e^θ
    th, y0, c = 0.4, 1.5, 1.0
    g = R.adjoint_gradient(
        lambda t, y: th * y, lambda t, y: [[th]], lambda t, y: [[y[0]]], y0, lambda y: y - c, 1.0
    )
    exact = (y0 * math.exp(th) - c) * y0 * math.exp(th)
    assert g[0] == pytest.approx(exact) == pytest.approx(2.769, abs=1e-3)


def test_adjoint_gradient_nonlinear():
    rng = np.random.default_rng(0)
    w = rng.normal(size=(2, 2))

    def solve(w):
        return D.rk4(lambda t, y: np.tanh(w @ y), 0, [1, -0.5], 2, 800)[1][-1]

    def dth(t, y):
        s = 1 - np.tanh(w @ y) ** 2
        return np.array([[s[0] * y[0], s[0] * y[1], 0, 0], [0, 0, s[1] * y[0], s[1] * y[1]]])

    g = R.adjoint_gradient(
        lambda t, y: np.tanh(w @ y),
        lambda t, y: (1 - np.tanh(w @ y) ** 2)[:, None] * w,
        dth,
        [1, -0.5],
        lambda y: y,
        2.0,
    )
    h, num = 1e-5, []
    for i in range(2):
        for j in range(2):
            e = np.zeros((2, 2))
            e[i, j] = h
            num.append((np.sum(solve(w + e) ** 2) - np.sum(solve(w - e) ** 2)) / (4 * h))
    assert np.allclose(g, num, atol=1e-6)


def test_task_logistic_sensitivity():
    # y' = λy(1 − y), y(0) = y₀: ∂y/∂λ = x·y(1 − y)
    lam, y0 = 1.3, 0.1
    ts, f, g = R.sensitivity(
        lambda x, y: lam * y * (1 - y),
        lambda x, y: [[lam * (1 - 2 * y[0])]],
        lambda x, y: y * (1 - y),
        0,
        y0,
        0,
        6,
    )
    assert np.allclose(g[:, 0], ts * f[:, 0] * (1 - f[:, 0]), atol=1e-7)
