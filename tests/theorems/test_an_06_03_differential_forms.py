"""§06.03 Шварца (т. 2, с. 110–128): диференціальні форми, теореми 12–14, прообраз, форми й поля."""

from __future__ import annotations

import math

import numpy as np
import pytest
from hypothesis import given, settings
from hypothesis import strategies as st

from mathkit.core import differential_forms as W
from mathkit.core import exterior_forms as X
from mathkit.core.derivatives import jacobian
from mathkit.core.orientation import vector_product

coords = st.lists(st.floats(-1.2, 1.2), min_size=3, max_size=3).map(np.array)


def h1(x):
    return np.array([x[0] * x[1] + x[2], math.sin(x[0]) - x[2] ** 2, x[1] + 0.5 * x[0] * x[2]])


def h2(x):
    return np.array([x[0] + x[1] ** 2, x[1] * x[2], math.cos(x[2]) + x[0]])


def one(x):
    return np.array([x[1] * x[2], x[0] ** 2, math.exp(0.3 * x[1])])


def two(x):
    return W.flux_form((x[0] * x[1], x[2], 1 + x[0] ** 2))


@given(coords)
@settings(max_examples=30, deadline=None)
def test_thm12_coordinates(x):
    u = two(x)
    a = X.coefficients(u)
    assert np.allclose(X.from_coefficients(a, 3), u)
    assert a == pytest.approx({(0, 1): 1 + x[0] ** 2, (0, 2): -x[2], (1, 2): x[0] * x[1]})


def test_eq22_products_in_space():
    a, b, c = np.random.default_rng(0).normal(size=(3, 3))
    assert np.allclose(W.field_of_flux(X.wedge(a, b)), np.cross(a, b))
    assert X.wedge(W.flux_form(a), b)[0, 1, 2] == pytest.approx(a @ b)
    assert X.wedge(a, b, c)[0, 1, 2] == pytest.approx(np.linalg.det([a, b, c]))


@given(coords)
@settings(max_examples=30, deadline=None)
def test_thm13_jacobian_minors(x):
    f = [lambda y, i=i: h1(y)[i] for i in range(3)]
    u = X.wedge(*(W.differential(g)(x) for g in f[:2]))
    j = jacobian(h1, x)[:2]
    for (p, q), v in X.coefficients(u).items():
        assert v == pytest.approx(np.linalg.det(j[:, [p, q]]), abs=1e-6)


def test_second_derivative_is_not_a_form():
    # друга похідна симетрична: антисиметризація дає нуль
    f = lambda x: x[0] ** 2 * x[1] + math.sin(x[1] * x[2])  # noqa: E731
    g = lambda x: jacobian(f, x, 1e-4)[0]  # noqa: E731
    hess = jacobian(g, np.array([0.3, -0.7, 0.4]), 1e-4)
    assert np.allclose(hess, hess.T, atol=1e-5) and not np.allclose(hess, 0)


@given(coords)
@settings(max_examples=30, deadline=None)
def test_thm14_pullback(x):
    lhs = W.pull(W.wedge(one, two), h1)(x)
    assert np.allclose(lhs, X.wedge(W.pull(one, h1)(x), W.pull(two, h1)(x)), atol=1e-6)  # (34)
    f = lambda y: y[0] * y[1] - y[2] ** 3  # noqa: E731
    assert np.allclose(
        W.pull(W.differential(f), h1)(x), W.differential(lambda y: f(h1(y)))(x), atol=1e-5
    )  # (35)
    chain = W.pull(two, lambda y: h2(h1(y)))(x)
    assert np.allclose(chain, W.pull(W.pull(two, h2), h1)(x), atol=1e-5)  # (35₂)


def test_thm14_2_loses_one_derivative():
    # H ∈ C¹ \ C², ω = dy: H*ω = H′(x) dx лише неперервна
    h = lambda x: np.array([x[0] * abs(x[0])])  # noqa: E731
    a = lambda s: W.pull(lambda _y: np.ones(1), h)(np.array([s]))[0]  # noqa: E731
    assert a(0.5) == pytest.approx(1, abs=1e-6) and a(-0.5) == pytest.approx(1, abs=1e-6)
    right, left = (a(1e-3) - a(0)) / 1e-3, (a(0) - a(-1e-3)) / 1e-3
    assert right == pytest.approx(2, abs=1e-2) and left == pytest.approx(-2, abs=1e-2)


def test_eq28_29_spherical():
    r, t, p = 1.7, 0.9, 2.3
    vol = W.pull(lambda _x: X.wedge(*np.eye(3)), W.spherical)(np.array([r, t, p]))
    assert vol[0, 1, 2] == pytest.approx(r * r * math.sin(t), rel=1e-6)
    dx = W.pull(lambda _x: np.eye(3)[0], W.spherical)(np.array([r, t, p]))
    expect = [
        math.sin(t) * math.cos(p),
        r * math.cos(t) * math.cos(p),
        -r * math.sin(t) * math.sin(p),
    ]
    assert np.allclose(dx, expect, atol=1e-6)


def test_eq42_fields():
    a = np.array([1.0, -2.0, 0.5])
    assert np.allclose(W.field_of_top_minus_one(W.flux_form(a)), a)
    for n in (2, 4):
        v = np.random.default_rng(n).normal(size=n)
        e = np.eye(n)
        # α_v(Y…) = ξ(Y…, v)
        u = np.zeros((n,) * (n - 1))
        for idx in np.ndindex(*u.shape):
            u[idx] = np.linalg.det(np.vstack([e[list(idx)], v]))
        assert np.allclose(W.field_of_top_minus_one(u), v)
    # N = 2: дві відповідності дають ортогональні поля
    w = np.array([0.6, 1.1])
    assert w @ W.field_of_top_minus_one(w) == pytest.approx(0)
    assert np.allclose(W.field_of_top_minus_one(w), -vector_product(w))


# ── вправи й задачі ────────────────────────────────────────────────────────────


def test_task_kepler():
    x = np.array([1.3, 0.8])
    radial = W.pull(lambda y: y, W.polar)(x)
    area = W.pull(lambda y: np.array([-y[1], y[0]]), W.polar)(x)
    assert np.allclose(radial, [1.3, 0], atol=1e-6) and np.allclose(area, [0, 1.69], atol=1e-6)
    # орбіта: r²φ′ сталий
    from mathkit.core.ode import rk4

    f = lambda _t, s: np.array([s[2], s[3], *(-s[:2] / np.hypot(*s[:2]) ** 3)])  # noqa: E731
    _, s = rk4(f, 0, np.array([1, 0, 0, 1.2]), 6.0)
    ell = s[:, 0] * s[:, 3] - s[:, 1] * s[:, 2]
    assert np.ptp(ell) < 1e-6 and ell[0] == pytest.approx(1.2)


def test_task_solid_angle():
    x = np.array([2.1, 0.7, 1.9])
    u = W.pull(W.solid_angle_form, W.spherical)(x)
    a = X.coefficients(u)
    assert a[(1, 2)] == pytest.approx(math.sin(0.7), rel=1e-6)
    assert a[(0, 1)] == pytest.approx(0, abs=1e-6) and a[(0, 2)] == pytest.approx(0, abs=1e-6)
    t = (np.arange(400) + 0.5) * math.pi / 400
    assert 2 * math.pi * np.sin(t).sum() * math.pi / 400 == pytest.approx(4 * math.pi, rel=1e-5)


def test_task_moving_charge():
    v = 0.8
    g = 1 / math.sqrt(1 - v * v)
    f = W.moving_charge((v, 0, 0))
    for p in ((0.0, 0.7, 0.4, -0.2), (0.3, -0.5, 0.9, 0.1)):
        t, x, y, z = p
        e, b = X.fields(f(np.array(p)))
        r = np.array([x - v * t, y, z])
        s = (g * g * r[0] ** 2 + y * y + z * z) ** 1.5
        assert np.allclose(e, g * r / s, rtol=1e-9)
        assert np.allclose(b, np.cross((v, 0, 0), e), rtol=1e-9)
    side = np.linalg.norm(X.fields(f(np.array([0.0, 0, 1, 0])))[0])
    front = np.linalg.norm(X.fields(f(np.array([0.0, 1, 0, 0])))[0])
    assert side == pytest.approx(g) and front == pytest.approx(1 / g**2)


def test_task_box_muller():
    for u in ((0.2, 0.3), (0.7, 0.9), (0.5, 0.01)):
        w = W.pull(W.gauss_form, W.box_muller)(np.array(u))
        assert w[0, 1] == pytest.approx(-1, rel=1e-5)  # du₁∧du₂ з точністю до орієнтації
    r = np.random.default_rng(0)
    s = np.array([W.box_muller(u) for u in r.uniform(size=(4000, 2))])
    assert abs(s.mean()) < 0.04 and np.allclose(np.cov(s.T), np.eye(2), atol=0.08)


def test_task_heat():
    # δQ = c dT + (RT/V) dV уздовж двох шляхів (T, V): (1, 1) → (2, 3); c = 3/2, R = 1
    heat = lambda x: np.array([1.5, x[0] / x[1]])  # noqa: E731
    entropy = lambda x: heat(x) / x[0]  # noqa: E731
    a = [lambda s: np.array([1 + s, 1.0]), lambda s: np.array([2.0, 1 + 2 * s])]
    b = [lambda s: np.array([1.0, 1 + 2 * s]), lambda s: np.array([1 + s, 3.0])]
    ts = (np.arange(200) + 0.5) / 200
    total = lambda w, legs: sum(np.mean([W.along(w, g, t) for t in ts]) for g in legs)  # noqa: E731
    assert total(heat, a) - total(heat, b) == pytest.approx(math.log(3), abs=1e-4)
    s = 1.5 * math.log(2) + math.log(3)
    assert total(entropy, a) == pytest.approx(s, abs=1e-4) and total(entropy, b) == pytest.approx(
        s, abs=1e-4
    )


def test_task_action_angle():
    # q = √(2I/ω) sin φ, p = √(2Iω) cos φ: dq∧dp = dφ∧dI, H = ωI
    w0 = 1.7

    def h(x):
        r = math.sqrt(2 * x[1])
        return np.array([r / math.sqrt(w0) * math.sin(x[0]), r * math.sqrt(w0) * math.cos(x[0])])

    x = np.array([0.6, 1.4])
    assert np.allclose(W.pull(lambda _y: X.symplectic(1), h)(x), X.symplectic(1), atol=1e-6)
    q, p = h(x)
    assert (p * p + w0**2 * q * q) / 2 == pytest.approx(w0 * 1.4)
