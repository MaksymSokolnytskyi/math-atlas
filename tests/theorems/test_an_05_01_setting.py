"""Шварц, т. 2, гл. V §1 (с. 5–7) як тести: розв'язок y' = L(x, y), зведення рівняння порядку p до
системи (V, 1; 6)–(8), умова Коші, контрприклади (розривне L, нерегулярні рівняння, вибух, рівняння
в повних диференціалах) і задачі нотатки."""

from __future__ import annotations

import math

import numpy as np
import pytest
from hypothesis import given, settings
from hypothesis import strategies as st
from scipy.special import airy

from mathkit.core import ode as D

SEEDS = st.integers(0, 10_000)


@given(SEEDS)
@settings(max_examples=20, deadline=None)
def test_reduction_equivalence(seed):
    """(6)–(8): y'' = −a y' − b y; розв'язок системи — це (f, f')."""
    rng = np.random.default_rng(seed)
    r1, r2 = rng.uniform(-1.5, 1.5, 2)
    c1, c2 = rng.normal(size=2)

    def f(x):
        return c1 * math.exp(r1 * x) + c2 * math.exp(r2 * x)

    def df(x):
        return c1 * r1 * math.exp(r1 * x) + c2 * r2 * math.exp(r2 * x)

    field = D.first_order(lambda x, y, v: (r1 + r2) * v - r1 * r2 * y, 2)
    assert D.residual(lambda x: np.array([f(x), df(x)]), field, np.linspace(-1, 1, 9)) < 1e-6
    _, z = D.rk4(field, 0, [f(0), df(0)], 1.0, 200)
    assert z[-1] == pytest.approx([f(1), df(1)], abs=1e-6)


def test_reduction_third_order_vector():
    """p = 3 для вектор-функції зі значеннями в ℝ²: y''' = −y', y = (sin x, cos x)."""
    field = D.first_order(lambda x, y, v, w: -v, 3)
    z0 = [0, 1, 1, 0, 0, -1]
    _, z = D.rk4(field, 0, z0, 2.0, 400)
    assert z[-1][:2] == pytest.approx([math.sin(2), math.cos(2)], abs=1e-8)


def test_autonomous():
    def field(x, y):
        return x - y

    _, y = D.rk4(field, 0.5, 2.0, 2.0)
    _, w = D.rk4(D.autonomous(field), 0, [0.5, 2.0], 1.5)
    assert w[-1] == pytest.approx([2.0, y[-1][0]], abs=1e-10)


def test_solution_is_c1_and_smoother():
    """L ∈ C¹ ⇒ f ∈ C²: для y' = x − y друга похідна дорівнює 1 − (x − y)."""

    def f(x):
        return x - 1 + 3 * math.exp(-x)

    assert D.residual(f, lambda x, y: x - y, np.linspace(-1, 2, 7)) < 1e-6
    h = 1e-4
    for x in (0.0, 1.0):
        second = (f(x + h) - 2 * f(x) + f(x - h)) / h**2
        assert second == pytest.approx(1 - (x - f(x)), abs=1e-5)


def test_discontinuous_right_side():
    """L(y) = −1 при y ≥ 0 і 1 при y < 0: крок Ейлера з 0 вічно коливається біля 0, розв'язку немає."""

    def field(y):
        return -1.0 if y >= 0 else 1.0

    for h in (0.1, 0.01):
        y, vals = 0.0, []
        for _ in range(100):
            y += h * field(y)
            vals.append(y)
        assert max(map(abs, vals)) <= h + 1e-12
    assert field(0.0) != 0  # а границя y ≡ 0, рівняння не задовольняє


def test_blow_up():
    """y' = y², y(0) = 1: розв'язок 1/(1 − x) не продовжується до x = 1."""
    assert D.residual(lambda x: D.blow_up(x, 1.0), lambda x, y: y * y, [-3, 0, 0.5, 0.9]) < 1e-4
    assert D.blow_up(1 - 1e-6, 1.0) == pytest.approx(1e6)


def test_total_differential_needs_compatibility():
    """∂y/∂x₁ = x₂, ∂y/∂x₂ = 0: приріст залежить від шляху, розв'язку немає."""
    right_up = 0 * 1 + 0  # спершу вздовж x₁ при x₂ = 0, потім угору
    up_right = 0 + 1 * 1  # спершу вгору, потім уздовж x₁ при x₂ = 1
    assert right_up != up_right


def test_many_solutions_through_a_point_order_two():
    """y'' = −y: через (0, 1) проходять усі cos x + s sin x; умова Коші мусить містити y'."""
    for s in (-2, 0, 1.5):
        field = D.first_order(lambda x, y, v: -y, 2)
        _, z = D.rk4(field, 0, [1, s], 1.0)
        assert z[-1][0] == pytest.approx(math.cos(1) + s * math.sin(1), abs=1e-9)


def test_pendulum_energy():
    for v0 in (0.5, 1.9, 2.1):
        _, z = D.rk4(D.pendulum, 0, [0, v0], 20, 4000)
        assert np.ptp(D.pendulum_energy(z)) < 1e-8
        assert bool(np.max(z[:, 0]) > math.pi) == (v0 > 2)


# ── Вправи й задачі ────────────────────────────────────────────────────────────────────────


def test_ex_blasius():
    """y''' + y y'' = 0: система (y₁, y₂, −y₀y₂); y'(∞) = 1 при y''(0) ≈ 0,4696."""
    field = D.first_order(lambda x, y, v, w: -y * w, 3)
    assert np.allclose(field(0, [2, 3, 5]), [3, 5, -10])
    _, z = D.rk4(field, 0, [0, 0, 0.4696], 10, 2000)
    assert z[-1][1] == pytest.approx(1, abs=1e-3)


def test_ex_maximal_interval():
    for y0 in (0.5, -2.0, 0.0):
        xs = np.linspace(0, 0.9 / abs(y0) if y0 else 5, 5)
        assert D.residual(lambda x, y0=y0: D.blow_up(x, y0), lambda x, y: y * y, xs) < 1e-3


def test_task_circles():
    """x² + y² = 2cy: y' = 2xy/(x² − y²); ортогональна сім'я x² + y² = 2cx: y' = (y² − x²)/(2xy)."""
    for c in (0.5, 1.0, 3.0):
        for t in (0.4, 2.0, 4.0):
            x, y = c * math.cos(t), c + c * math.sin(t)
            assert -math.cos(t) / math.sin(t) == pytest.approx(2 * x * y / (x * x - y * y))
            slope = 2 * x * y / (x * x - y * y)
            assert slope * (y * y - x * x) / (2 * x * y) == pytest.approx(-1)


def test_task_kepler():
    """Коло r = (cos t, sin t) — розв'язок; енергія й момент зберігаються на еліпсі."""
    t = 0.7
    z = np.array([math.cos(t), math.sin(t), -math.sin(t), math.cos(t)])
    assert D.kepler(0, z) == pytest.approx([-math.sin(t), math.cos(t), -math.cos(t), -math.sin(t)])
    _, zs = D.rk4(D.kepler, 0, [1, 0, 0, 1.2], 20, 20000)
    e, m = D.kepler_invariants(zs)
    assert np.ptp(e) < 1e-8 and np.ptp(m) < 1e-8


@given(SEEDS)
@settings(max_examples=20, deadline=None)
def test_task_nonregular(seed):
    """y'² = 4y: усі склеєні параболи з a ≤ b — розв'язки класу C¹."""
    rng = np.random.default_rng(seed)
    a, b = np.sort(rng.uniform(-1, 1, 2))
    x = np.linspace(-3, 3, 200)
    h = 1e-6
    d = (D.glued_parabola(x + h, a, b) - D.glued_parabola(x - h, a, b)) / (2 * h)
    assert np.allclose(d**2, 4 * D.glued_parabola(x, a, b), atol=1e-4)


def test_task_singular_point():
    """x y' = 2y: a x² при x ≥ 0 і b x² при x < 0 — розв'язок для будь-яких a, b; y(0) = 0 завжди."""
    for a, b in ((1, 1), (2, -3), (0, 5)):
        for x in (-2.0, -0.5, 0.7, 3.0):
            c = a if x >= 0 else b
            assert x * 2 * c * x == pytest.approx(2 * c * x * x)


def test_task_riccati_airy():
    """y' = y² + x, y = −u'/u, u'' + x u = 0: вибух у першому нулі u, x ≈ 1,986."""

    def u(x):
        ai, _, bi, _ = airy(-x)
        ai0, aip0, bi0, bip0 = airy(0)
        w = ai0 * bip0 - aip0 * bi0
        return (bip0 * ai - aip0 * bi) / w  # u(0) = 1, u'(0) = 0

    lo, hi = 1.5, 2.5
    for _ in range(60):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if u(mid) > 0 else (lo, mid)
    assert lo == pytest.approx(1.9863527, abs=1e-6)
    _, y = D.rk4(lambda x, y: y * y + x, 0, 0.0, 1.5, 3000)
    h = 1e-5
    assert y[-1][0] == pytest.approx(-(u(1.5 + h) - u(1.5 - h)) / (2 * h) / u(1.5), rel=1e-6)
