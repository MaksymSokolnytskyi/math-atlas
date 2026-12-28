"""Арнольд, §22: топологічна класифікація, функція Ляпунова, гомеоморфізм h, вуса; задачі."""

import math

import numpy as np
import pytest
from hypothesis import assume, given
from hypothesis import strategies as st
from scipy.integrate import solve_ivp
from scipy.linalg import expm

from mathkit.core import topological_type as T

seeds = st.integers(0, 10_000)


def _source(seed, n=3):
    """Випадковий оператор, усі Re λ у [0.3, …)."""
    a = np.random.default_rng(seed).normal(size=(n, n))
    return a + (0.3 - np.linalg.eigvals(a).real.min()) * np.eye(n)


@given(seeds)
def test_lyapunov_form_exists(seed):
    a = _source(seed)
    p = T.lyapunov_form(a)
    assert np.linalg.eigvalsh(p).min() > 0
    assert np.allclose(a.T @ p + p @ a, np.eye(3), atol=1e-7)
    alpha, beta = T.growth_bounds(a, p)
    assert 0 < alpha <= beta


def test_sphere_may_fail_but_ellipsoid_works():
    a = np.array([[1.0, 9], [0, 1]])
    assert np.linalg.eigvalsh(a + a.T).min() < 0  # на колі поле десь дивиться всередину
    assert T.growth_bounds(a, T.lyapunov_form(a))[0] > 0


@given(seeds)
def test_almost_eigenbasis(seed):
    a = _source(seed)
    z = T.almost_eigenbasis(a, 0.05)
    m = np.linalg.solve(z, a @ z)
    assert np.abs(np.tril(m, -1)).max() < 1e-8
    assert np.abs(np.triu(m, 1)).max() < 0.05
    # сума квадратів модулів координат — функція Ляпунова
    zi = np.linalg.inv(z)
    p = np.real(zi.conj().T @ zi)
    assert T.growth_bounds(a, p)[0] > 0


@given(seeds)
def test_eigenvalues_of_the_form_operator(seed):
    a = np.random.default_rng(seed).normal(size=(3, 3))
    w = np.linalg.eigvals(a)
    sums = np.array([w[i] + w[j] for i in range(3) for j in range(i, 3)])
    got = np.linalg.eigvals(T.derivative_operator(a))
    assert max(np.abs(got - s).min() for s in sums) < 1e-5
    assert np.sum(got).real == pytest.approx(4 * np.trace(a))


@given(seeds, st.floats(-2, 2))
def test_homeomorphism_carries_flow_to_flow(seed, t):
    a = _source(seed, 2)
    assume(np.linalg.cond(np.linalg.eig(a)[1]) < 50)
    h = T.Straightener(a)
    x = np.random.default_rng(seed + 1).normal(size=(2, 6))
    assert np.allclose(h(expm(t * a) @ x), math.exp(t) * h(x), rtol=1e-6)
    _, x0 = h.split(x)
    assert np.allclose(h.radius2(x0), 1)
    assert np.allclose(h(x0), x0)


def test_squeeze_near_zero():
    # (r²)^{2/α} ≤ r²(h) ≤ (r²)^{2/β} при r² ≤ 1: звідси неперервність у нулі
    a = np.array([[1.0, 3], [-0.5, 0.4]])
    h = T.Straightener(a)
    alpha, beta = T.growth_bounds(a, h.p)
    x = np.random.default_rng(0).normal(size=(2, 200))
    x = x / np.sqrt(h.radius2(x)) * np.random.default_rng(1).uniform(0.01, 1, 200)
    r, image = h.radius2(x), h.radius2(h(x))
    assert np.all(r ** (2 / alpha) <= image * (1 + 1e-9))
    assert np.all(image <= r ** (2 / beta) * (1 + 1e-9))


@given(seeds)
def test_whiskers(seed):
    a = np.random.default_rng(seed).normal(size=(4, 4))
    w = np.linalg.eigvals(a).real
    assume(np.abs(w).min() > 0.15)
    minus, plus = T.whiskers(a)
    assert (minus.shape[1], plus.shape[1]) == T.indices(a)
    assert np.linalg.matrix_rank(np.concatenate([minus, plus], 1)) == 4
    if minus.shape[1]:
        inside = np.linalg.lstsq(minus, a @ minus, rcond=None)[0]
        assert np.allclose(minus @ inside, a @ minus)
        assert np.linalg.eigvals(inside).real.max() < 0


def test_nonlinear_saddle_is_straightened():
    # ẋ = x, ẏ = −y + x²; h(x, y) = (x, y − x²/3)
    t = 0.9
    x, y = 0.7, -0.4
    u = y - x * x / 3
    xt = x * math.exp(t)
    yt = u * math.exp(-t) + xt**2 / 3
    r = solve_ivp(lambda _, z: [z[0], -z[1] + z[0] ** 2], (0, t), [x, y], rtol=1e-10, atol=1e-12)
    assert np.allclose(r.y[:, -1], [xt, yt])


def test_types_of_maps():
    kinds = {T.map_type(np.array([[m]])) for m in (0.5, -0.5, 2, -2)}
    assert len(kinds) == 4
    # неперервно деформовні стискання: diag(−½, −½) і diag(½, ½) мають однаковий тип
    assert T.map_type(-0.5 * np.eye(2)) == T.map_type(0.5 * np.eye(2))
    assert T.map_type(np.diag([0.5, -0.5])) != T.map_type(0.5 * np.eye(2))
    # на площині: (2,±), (0,±), (1,±;1,±) — вісім типів
    vals = [0.5, -0.5, 2, -2]
    assert len({T.map_type(np.diag([p, q])) for p in vals for q in vals}) == 8


def test_task_barrier():
    minus, plus = T.barrier_rates(1.5)
    assert (minus, plus) == (pytest.approx(-2.0), pytest.approx(0.5))
    assert T.kramers_factor(1.5) == pytest.approx(0.5)
    assert T.kramers_factor(10) == pytest.approx(0.099, abs=0.001)  # ≈ ω/γ
    # перевірка випадковими поштовхами: потік через вершину з тепловими швидкостями
    rng = np.random.default_rng(5)
    n, dt, g = 40_000, 0.01, 1.5
    v0 = rng.rayleigh(size=n)
    signs = []
    for start in (v0, -v0):
        q, v = np.zeros(n), start.copy()
        for _ in range(700):
            q, v = q + v * dt, v + (q - g * v) * dt + math.sqrt(2 * g * dt) * rng.normal(size=n)
        signs.append(np.mean(v - minus * q > 0))
    assert signs[0] - signs[1] == pytest.approx(0.5, abs=0.015)


def test_task_cold_cache():
    f = T.cache_field()

    def end(c0, q0=0.007):
        r = solve_ivp(f, (0, 5000), [c0, math.log(q0)], method="LSODA", rtol=1e-8, atol=1e-10)
        return r.y[0, -1], math.exp(r.y[1, -1])

    assert end(0.90)[0] == pytest.approx(0.897, abs=0.001)
    assert end(0.81)[0] == pytest.approx(0.897, abs=0.001)
    assert end(0.80)[0] < 0.11
    assert T.served(math.sqrt(0.001)) == pytest.approx(0.1766, abs=0.001)
    # сідло
    q = 0.16135
    c = 9 * T.served(q)
    e = 1e-6
    base = np.array([c, math.log(q)])
    j = np.stack(
        [(np.array(f(0, base + e * d)) - f(0, base - e * d)) / (2 * e) for d in np.eye(2)], 1
    )
    assert T.indices(j) == (1, 1)
    assert c == pytest.approx(0.827, abs=0.001)
    # прогрів: допускати до бази не більше 0.17
    assert 900 * math.log(1.53 / (1.53 - 0.83)) == pytest.approx(704, abs=2)


def test_task_plateau():
    a = np.array([[0.0, 1], [1, 0]])
    assert T.indices(a) == (1, 1)
    times = []
    for eps in (1e-2, 1e-4, 1e-6):
        r = solve_ivp(
            lambda _, w: T.two_layer(w), (0, 60), [eps, eps], rtol=1e-9, atol=1e-13, max_step=0.05
        )
        loss = (r.y[0] * r.y[1] - 1) ** 2 / 2
        times.append(r.t[np.argmax(loss < 0.25)])
    assert np.allclose(np.diff(times), math.log(100), atol=0.01)
    assert times[2] == pytest.approx(13.42, abs=0.02)
    # на вхідному вусі w₁ = −w₂ спуск приходить у сідло
    r = solve_ivp(lambda _, w: T.two_layer(w), (0, 12), [1, -1], rtol=1e-10, atol=1e-13)
    assert np.abs(r.y[:, -1]).max() < 1e-3


def test_task_pipe():
    big = 1000.0
    a = T.pipe(big)
    assert T.indices(a) == (2, 0)
    t = big * math.log(2)
    x = expm(t * a) @ [0, 1]
    assert x[0] == pytest.approx(big / 4)
    assert T.lyapunov_form(-a).shape == (2, 2)
    p = T.lyapunov_form(-a)
    bound = math.sqrt(np.linalg.cond(p))
    worst = max(np.linalg.norm(expm(s * a), 2) for s in np.linspace(0, 5000, 200))
    assert worst < bound
    assert bound == pytest.approx(big / math.sqrt(2), rel=0.01)
