"""§06.04 Шварца (т. 2, с. 128–150): зовнішній диференціал, теореми 15–19, поля, первісна."""

from __future__ import annotations

import math

import numpy as np
import pytest
from hypothesis import given, settings
from hypothesis import strategies as st

from mathkit.core import differential_forms as W
from mathkit.core import exterior_derivative as D
from mathkit.core import exterior_forms as X

coords = st.lists(st.floats(-1.2, 1.2), min_size=3, max_size=3).map(np.array)


def field(x):
    return np.array([x[1] * x[2] + x[0] ** 2, math.sin(x[0]) * x[2], x[0] * x[1] ** 2 + x[2]])


def field2(x):
    return np.array([math.cos(x[1]), x[0] * x[2] ** 2, x[1] - x[0] ** 2])


def flux(x):
    return W.flux_form(field(x))


@given(coords)
@settings(max_examples=25, deadline=None)
def test_eq2_3_rot_and_div(x):
    assert np.allclose(W.field_of_flux(D.ext_d(field)(x)), D.rot(field, x), atol=1e-6)
    assert D.ext_d(flux)(x)[0, 1, 2] == pytest.approx(D.div(field, x), abs=1e-6)


@given(coords)
@settings(max_examples=25, deadline=None)
def test_thm15_properties(x):
    # 3°: u, v — 1-форми; 4°: dd = 0
    lhs = D.ext_d(W.wedge(field, field2))(x)
    rhs = X.wedge(D.ext_d(field)(x), field2(x)) - X.wedge(field(x), D.ext_d(field2)(x))
    assert np.allclose(lhs, rhs, atol=1e-6)
    f = lambda y: np.asarray(y[0] ** 2 * y[1] + math.sin(y[1] * y[2]))  # noqa: E731
    g = lambda y: f(y) * field(y)  # noqa: E731
    lhs = D.ext_d(g)(x)
    assert np.allclose(lhs, X.wedge(D.ext_d(f)(x), field(x)) + f(x) * D.ext_d(field)(x), atol=1e-6)
    assert np.allclose(D.ext_d(D.ext_d(field, 1e-3), 1e-3)(x), 0, atol=1e-7)
    assert np.allclose(D.ext_d(D.ext_d(f, 1e-3), 1e-3)(x), 0, atol=1e-7)


@given(coords)
@settings(max_examples=25, deadline=None)
def test_thm17_pullback(x):
    def h(y):
        return np.array([y[0] * y[1] + y[2], math.sin(y[0]) - y[2] ** 2, y[1] + 0.5 * y[0] * y[2]])

    lhs = D.ext_d(W.pull(field, h), 1e-3)(x)
    assert np.allclose(lhs, W.pull(D.ext_d(field), h)(x), atol=1e-4)


def test_ex_d_needs_both_derivatives():
    # Σ ∂A/∂x без антисиметризації не інваріантна: тензор похідних змінюється при нелінійній заміні
    h = lambda y: np.array([y[0] + y[1] ** 2, y[1]])  # noqa: E731
    w = lambda y: np.array([1.0, 0.0])  # noqa: E731  # dx, стала
    x = np.array([0.3, 0.7])
    t = D.partials(W.pull(w, h), x, 1e-3)
    assert not np.allclose(t, 0, atol=1e-3)
    assert np.allclose(D.ext_d(W.pull(w, h), 1e-3)(x), 0, atol=1e-6)


def test_thm18_identities():
    x = np.array([0.4, -0.3, 0.8])
    f = lambda y: math.exp(0.3 * y[0]) * y[1] ** 2 + y[2] ** 3  # noqa: E731
    from mathkit.core.derivatives import jacobian

    grad = lambda y: jacobian(f, y, 1e-3)[0]  # noqa: E731
    lap = 0.09 * math.exp(0.12) * 0.09 + 2 * math.exp(0.12) + 6 * 0.8
    assert D.div(grad, x) == pytest.approx(lap, abs=1e-4)
    assert np.allclose(D.rot(grad, x), 0, atol=1e-5)
    curl = lambda y: D.rot(field, y)  # noqa: E731
    # (29): ΔA = grad div A − rot rot A; для field: Δ = (2, −x₂ sin x₀, 2x₀)
    gd = np.array(
        [(D.div(field, x + 1e-3 * e) - D.div(field, x - 1e-3 * e)) / 2e-3 for e in np.eye(3)]
    )
    rr = W.field_of_flux(D.ext_d(curl, 1e-3)(x))
    assert np.allclose(gd - rr, [2, -0.8 * math.sin(0.4), 0.8], atol=1e-4)


def test_eq29_volume_rate():
    # потік x ↦ x + t·v(x): похідна якобіана при t = 0 — div v
    from mathkit.core.derivatives import jacobian

    x = np.array([0.4, -0.3, 0.8])
    dets = [np.linalg.det(jacobian(lambda y, t=t: y + t * field(y), x)) for t in (1e-3, -1e-3)]
    assert (dets[0] - dets[1]) / 2e-3 == pytest.approx(D.div(field, x), abs=1e-4)


def test_eq39_40_spherical():
    u = np.array([1.3, 0.8, 2.1])
    r, t, _p = u
    x = W.spherical(u)
    j = np.array([W.pull(lambda _y, i=i: np.eye(3)[i], W.spherical)(u) for i in range(3)])
    frame = j / np.array([1, r, r * math.sin(t)])  # стовпці i, j, k
    comp = lambda v: frame_at(v).T @ field(W.spherical(v))  # noqa: E731

    def frame_at(v):
        m = np.array([W.pull(lambda _y, i=i: np.eye(3)[i], W.spherical)(v) for i in range(3)])
        return m / np.array([1, v[0], v[0] * math.sin(v[1])])

    assert np.allclose(frame.T @ frame, np.eye(3), atol=1e-6)
    assert np.linalg.det(frame) == pytest.approx(1, abs=1e-6)
    d = D.partials(comp, u, 1e-3)
    a, b, _c = comp(u)
    val = d[0, 0] + 2 * a / r + b / r / math.tan(t) + d[1, 1] / r + d[2, 2] / (r * math.sin(t))
    assert val == pytest.approx(D.div(field, x), abs=1e-4)
    lame = lambda v: np.array([1, v[0], v[0] * math.sin(v[1])])  # noqa: E731
    f = lambda v: (lambda q: q[0] ** 2 * q[1] + q[2] ** 4)(W.spherical(v))  # noqa: E731
    assert D.laplacian_orthogonal(f, lame, u) == pytest.approx(2 * x[1] + 12 * x[2] ** 2, abs=1e-3)


@given(coords)
@settings(max_examples=15, deadline=None)
def test_thm19_primitives(x):
    w = D.ext_d(field, 1e-3)  # замкнена 2-форма
    for op in (D.primitive_book, D.primitive_cone):
        assert np.allclose(D.ext_d(op(w), 1e-3)(x), w(x), atol=1e-4)
    top = lambda y: X.wedge(*np.eye(3)) * (1 + y[0] * y[1] ** 2)  # noqa: E731
    assert np.allclose(D.ext_d(D.primitive_book(top), 1e-3)(x), top(x), atol=1e-4)
    one = lambda y: np.array([2 * y[0] * y[1], y[0] ** 2 + math.cos(y[2]), -y[1] * math.sin(y[2])])  # noqa: E731
    assert D.primitive_book(one)(x) == pytest.approx(
        x[0] ** 2 * x[1] + x[1] * math.cos(x[2]), abs=1e-8
    )


def test_ex_angle_form_closed_not_exact():
    x = np.array([0.7, -0.4])
    assert np.allclose(D.ext_d(W.angle_form)(x), 0, atol=1e-7)
    circle = lambda t: np.array([math.cos(2 * math.pi * t), math.sin(2 * math.pi * t)])  # noqa: E731
    assert D.loop_integral(W.angle_form, circle) == pytest.approx(2 * math.pi, abs=1e-6)
    assert D.loop_integral(W.angle_form, lambda t: np.add(circle(t), (2, 0))) == pytest.approx(
        0, abs=1e-6
    )


# ── задачі ────────────────────────────────────────────────────────────────────


def test_task_maxwell():
    f = W.moving_charge((0.6, 0, 0))
    p = np.array([0.2, 0.9, -0.4, 0.5])
    assert np.allclose(D.ext_d(f, 1e-4)(p), 0, atol=1e-5)
    # довільні E(t, x), B(t, x): коефіцієнти dF
    e = lambda q: np.array([q[2] * q[0], q[3] ** 2, q[1] * q[2]])  # noqa: E731
    b = lambda q: np.array([q[0] * q[1], q[3], q[0] ** 2 * q[3]])  # noqa: E731
    d = D.ext_d(lambda q: X.faraday(e(q), b(q)))(p)
    t, r = p[0], p[1:]
    curl = D.rot(lambda y: e(np.array([t, *y])), r)
    bt = D.partials(b, p)[0]
    assert d[1, 2, 3] == pytest.approx(D.div(lambda y: b(np.array([t, *y])), r), abs=1e-6)
    assert np.allclose([d[2, 3, 0], d[3, 1, 0], d[1, 2, 0]], curl + bt, atol=1e-6)


def test_task_gauges():
    b = lambda _x: W.flux_form((0, 0, 2.0))  # noqa: E731
    x = np.array([0.7, -0.3, 0.5])
    assert np.allclose(D.primitive_book(b)(x), [0, 1.4, 0])  # калібрування Ландау
    assert np.allclose(D.primitive_cone(b)(x), [0.3, 0.7, 0])  # симетричне
    # монополь: A Дірака дає поле 1/r², але потік крізь сферу 4π ≠ 0
    assert np.allclose(D.ext_d(D.dirac_potential)(x), W.solid_angle_form(x), atol=1e-6)
    ring = lambda t, th: W.spherical((1.0, th, 2 * math.pi * t))  # noqa: E731
    for th in (0.5, 1.5, 2.9):
        loop = D.loop_integral(D.dirac_potential, lambda t, th=th: ring(t, th))
        assert loop == pytest.approx(2 * math.pi * (1 - math.cos(th)), rel=1e-5)


def test_task_thermodynamics():
    # газ Ван дер Ваальса: (∂U/∂V)_T = T ∂p/∂T − p = a/V²
    a, b, r, c = 1.3, 0.1, 1.0, 1.5
    p = lambda x: r * x[0] / (x[1] - b) - a / x[1] ** 2  # noqa: E731
    ds = lambda x: np.array([c / x[0], (a / x[1] ** 2 + p(x)) / x[0]])  # noqa: E731
    x = np.array([1.4, 0.9])
    assert np.allclose(D.ext_d(ds)(x), 0, atol=1e-7)
    # dT∧dS = dp∧dV
    lhs = X.wedge(np.array([1.0, 0.0]), ds(x))
    rhs = X.wedge(D.partials(p, x), np.array([0.0, 1.0]))
    assert np.allclose(lhs, rhs, atol=1e-6)


def test_task_vortex():
    rigid = lambda x: np.array([-x[1], x[0], 0])  # noqa: E731
    vortex = lambda x: rigid(x) / (x[0] ** 2 + x[1] ** 2)  # noqa: E731
    shear = lambda x: np.array([x[1], 0, 0])  # noqa: E731
    x = np.array([0.8, 0.5, 0.0])
    assert [D.rot(v, x)[2] for v in (rigid, vortex, shear)] == pytest.approx([2, 0, -1], abs=1e-6)


def test_task_parking():
    q = np.array([0.4, -1.0, 0.7])
    top = X.wedge(D.skate_form(q), D.ext_d(D.skate_form)(q))
    assert abs(top[0, 1, 2]) == pytest.approx(1, abs=1e-6)
    path = D.parking(0.01)
    assert path[-1][2] == pytest.approx(0) and path[-1][1] == pytest.approx(0.01, rel=1e-3)
    assert abs(path[-1][0]) < 1e-4
    v, mid = np.diff(path, axis=0), (path[1:] + path[:-1]) / 2
    assert max(abs(D.skate_form(m) @ s) for m, s in zip(mid, v, strict=True)) < 1e-12


def test_task_hydrogen():
    lame = lambda v: np.array([1, v[0], v[0] * math.sin(v[1])])  # noqa: E731
    u = np.array([1.4, 0.7, 0.3])
    s = lambda v: math.exp(-v[0])  # noqa: E731
    p = lambda v: v[0] * math.exp(-v[0] / 2) * math.cos(v[1])  # noqa: E731
    for psi, energy in ((s, -1 / 2), (p, -1 / 8)):
        h = -D.laplacian_orthogonal(psi, lame, u) / 2 - psi(u) / u[0]
        assert h == pytest.approx(energy * psi(u), abs=1e-5)
