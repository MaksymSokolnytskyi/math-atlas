"""§06.01 Шварца (т. 2, с. 78–97): сигнатура, антисиметризація, зовнішній добуток форм."""

from __future__ import annotations

import itertools
import math

import numpy as np
import pytest
from hypothesis import given, settings
from hypothesis import strategies as st

from mathkit.core import exterior_forms as X
from mathkit.core.grassmann import is_alternating, pfaffian, sign

seeds = st.integers(0, 10_000)


def rng(s):
    return np.random.default_rng(s)


def test_thm1_signature():
    for n in (3, 4):
        perms = list(itertools.permutations(range(n)))
        for s, t in itertools.product(perms, repeat=2):
            assert sign([s[t[i]] for i in range(n)]) == sign(s) * sign(t)
    assert sign((0, 3, 2, 1)) == -1  # транспозиція
    f = [2.0, -1.0, 5.0, 0.5]  # (5): довільна функція f
    s = (2, 0, 3, 1)
    lhs = math.prod(f[s[j]] - f[s[i]] for i, j in itertools.combinations(range(4), 2))
    rhs = math.prod(f[j] - f[i] for i, j in itertools.combinations(range(4), 2))
    assert lhs == pytest.approx(sign(s) * rhs)


def test_thm2_symmetrization():
    f = lambda x, y, z: x * y**2 + math.sin(z)  # noqa: E731  # не лінійна
    a = X.antisymmetrize(f, 3)
    b = X.symmetrize(f, 3)
    p = (0.3, -1.2, 2.0)
    for s in itertools.permutations(range(3)):
        q = [p[i] for i in s]
        assert a(*q) == pytest.approx(sign(s) * a(*p))
        assert b(*q) == pytest.approx(b(*p))
    assert X.antisymmetrize(a, 3)(*p) == pytest.approx(6 * a(*p))  # (15)


def test_thm3_alternating():
    u = X.wedge(*rng(0).normal(size=(2, 4)))
    x = rng(1).normal(size=4)
    assert X.evaluate(u, x, x) == pytest.approx(0)
    # без мультилінійності альтернуюче не є антисиметричним
    g = lambda x, y: (x - y) ** 2  # noqa: E731
    assert g(1, 1) == 0
    assert g(1, 3) != -g(3, 1)


@given(seeds)
@settings(max_examples=20, deadline=None)
def test_thm4_determinant(seed):
    m = rng(seed).normal(size=(4, 4))
    diag = X.antisymmetrize(lambda *x: math.prod(x[i][i] for i in range(4)), 4)
    assert diag(*m) == pytest.approx(np.linalg.det(m), abs=1e-9)


@given(seeds)
@settings(max_examples=20, deadline=None)
def test_thm5_coordinates(seed):
    r = rng(seed)
    a = {j: float(r.normal()) for j in itertools.combinations(range(4), 2)}
    u = X.from_coefficients(a, 4)
    assert is_alternating(u)
    assert X.coefficients(u) == pytest.approx(a)
    x, y = r.normal(size=(2, 4))
    direct = sum(c * (x[i] * y[j] - x[j] * y[i]) for (i, j), c in a.items())  # (26)
    assert X.evaluate(u, x, y) == pytest.approx(direct)


def test_cor_dimensions():
    assert np.allclose(X.wedge(*rng(2).normal(size=(4, 3))), 0)  # p > N
    for n, p in ((4, 2), (5, 3)):
        forms = [X.wedge(*np.eye(n)[list(j)]).ravel() for j in itertools.combinations(range(n), p)]
        assert np.linalg.matrix_rank(np.array(forms)) == math.comb(n, p)


@given(seeds)
@settings(max_examples=20, deadline=None)
def test_eq29_wedge_is_determinant(seed):
    r = rng(seed)
    us, xs = r.normal(size=(3, 5)), r.normal(size=(3, 5))
    assert X.evaluate(X.wedge(*us), *xs) == pytest.approx(np.linalg.det(us @ xs.T), abs=1e-9)


@given(seeds)
@settings(max_examples=15, deadline=None)
def test_thm7_8_associative_graded(seed):
    r = rng(seed)
    one = lambda: r.normal(size=4)  # noqa: E731
    u = X.wedge(one(), one()) + X.wedge(one(), one())
    v, w = one(), one()
    assert np.allclose(X.wedge(X.wedge(u, v), w), X.wedge(u, X.wedge(v, w)))
    assert np.allclose(X.wedge(u, v, w), X.wedge(u, X.wedge(v, w)))
    assert np.allclose(X.wedge(u, v), X.wedge(v, u))
    assert np.allclose(X.wedge(v, w), -X.wedge(w, v))


def test_eq48_square():
    e = np.eye(4)
    u = X.wedge(e[0], e[1]) + X.wedge(e[2], e[3])
    assert np.allclose(X.wedge(u, u), 2 * X.wedge(*e))


def test_thm9_independence():
    r = rng(3)
    a, b = r.normal(size=(2, 5))
    assert np.abs(X.wedge(a, b, r.normal(size=5))).max() > 1e-3
    assert np.allclose(X.wedge(a, b, 2 * a - 3 * b), 0)


def test_eq54_vector_valued():
    # B — векторний добуток: ∧_B на 1-формах симетричний, а не антисиметричний
    r = rng(4)
    u, v = r.normal(size=(2, 3, 3))
    w1, w2 = X.wedge_b(u, v, 1, 1, np.cross), X.wedge_b(v, u, 1, 1, np.cross)
    assert np.allclose(w1, w2)
    assert np.abs(X.wedge_b(u, u, 1, 1, np.cross)).max() > 1e-3


def test_eq56_complex():
    zeta, bar = np.array([1, 1j]), np.array([1, -1j])
    w = X.wedge_b(zeta, bar, 1, 1, lambda a, b: a * b)
    assert np.allclose(w, -2j * np.array([[0, 1], [-1, 0]]))
    # e ∧ ie: залежні над C, незалежні над R
    assert abs(np.linalg.det([[1, 0], [0, 1]])) == 1


# ── вправи й задачі ────────────────────────────────────────────────────────────


@given(seeds)
@settings(max_examples=30, deadline=None)
def test_task_cross_product(seed):
    a, b, c, d = rng(seed).normal(size=(4, 3))
    w = X.wedge(a, b)
    assert np.allclose([w[1, 2], w[2, 0], w[0, 1]], np.cross(a, b))
    assert np.cross(a, b) @ np.cross(c, d) == pytest.approx(
        (a @ c) * (b @ d) - (a @ d) * (b @ c), abs=1e-9
    )


@given(seeds)
@settings(max_examples=30, deadline=None)
def test_task_faraday(seed):
    r = rng(seed)
    e, b, v = r.normal(size=(3, 3))
    v = 0.8 * v / np.linalg.norm(v)
    f = X.faraday(e, b)
    e2, b2 = X.fields(X.pullback(f, X.boost(v)))
    assert e2 @ b2 == pytest.approx(e @ b, abs=1e-9)
    assert b2 @ b2 - e2 @ e2 == pytest.approx(b @ b - e @ e, abs=1e-8)
    assert X.wedge(f, f)[0, 1, 2, 3] == pytest.approx(-2 * (e @ b))
    assert pfaffian(f) == pytest.approx(-(e @ b))


def test_task_faraday_frame():
    e, b = np.array([0, 3.0, 0]), np.array([0, 0, 5.0])
    v = np.cross(e, b) / (b @ b)
    assert np.allclose(v, [0.6, 0, 0])
    e2, b2 = X.fields(X.pullback(X.faraday(e, b), X.boost(v)))
    assert np.allclose(e2, 0)
    assert np.allclose(b2, [0, 0, 4])


def test_task_symplectic():
    for n in (1, 2, 3):
        w = X.symplectic(n)
        top = X.wedge(*[w] * n)
        order = [k for i in range(n) for k in (i, i + n)]
        assert top[tuple(order)] == pytest.approx(math.factorial(n))
    # петля: площі проєкцій змінюються, сума — ні
    t = np.linspace(0, 2 * math.pi, 400, endpoint=False)
    z = np.array(
        [0.25 + 0.12 * np.cos(t), 0.1 + 0.05 * np.cos(t), 0.12 * np.sin(t), 0.25 + 0.02 * np.sin(t)]
    )
    path = X.henon_heiles(z, 0.02, 1500)
    a1 = np.array([X.loop_area(p[0], p[2]) for p in path[::50]])
    a2 = np.array([X.loop_area(p[1], p[3]) for p in path[::50]])
    assert np.ptp(a1 + a2) < 0.01 * abs(a1[0] + a2[0])
    assert np.ptp(a1) > 0.3 * abs(a1[0])


def test_task_maxwell_relations():
    # ідеальний газ: P = T/V, S = 1,5 ln T + ln V (R = 1); базис dT, dV у точці T = 2, V = 3
    t, v = 2.0, 3.0
    dt, dv = np.array([1.0, 0]), np.array([0, 1.0])
    dp, ds = np.array([1 / v, -t / v**2]), np.array([1.5 / t, 1 / v])
    assert np.allclose(X.wedge(dt, ds), X.wedge(dp, dv))
    assert X.partial(ds, dv, dt) == pytest.approx(X.partial(dp, dt, dv))
    assert X.partial(dt, dv, ds) == pytest.approx(-X.partial(dp, ds, dv))
    assert X.partial(dp, dv, dt) * X.partial(dv, dt, dp) * X.partial(dt, dp, dv) == pytest.approx(
        -1
    )
    cp, cv = t * X.partial(ds, dt, dp), t * X.partial(ds, dt, dv)
    assert cv == pytest.approx(1.5)
    assert cp - cv == pytest.approx(1)
    assert cp - cv == pytest.approx(t * X.partial(dp, dt, dv) * X.partial(dv, dt, dp))


def test_task_carnot():
    # площа циклу в (V, P) дорівнює площі прямокутника в (S, T)
    th, tc, v1, v2 = 2.0, 1.0, 1.0, 2.0
    k = (th / tc) ** 1.5
    n = 4000
    hot = np.geomspace(v1, v2, n)
    ad1 = np.geomspace(v2, v2 * k, n)
    cold = np.geomspace(v2 * k, v1 * k, n)
    ad2 = np.geomspace(v1 * k, v1, n)
    vs = np.concatenate([hot, ad1, cold, ad2])
    ps = np.concatenate([
        th / hot, th * (v2 / ad1) ** (2 / 3) / ad1, tc / cold, th * (v1 / ad2) ** (2 / 3) / ad2
    ])  # fmt: skip
    assert abs(X.loop_area(vs, ps)) == pytest.approx((th - tc) * math.log(v2 / v1), rel=1e-4)
