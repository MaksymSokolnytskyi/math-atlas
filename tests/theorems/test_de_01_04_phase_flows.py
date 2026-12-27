"""Арнольд, §4: дії груп, однопараметричні групи, поле фазової швидкості; задачі."""

import itertools
import math

import numpy as np
import pytest

from mathkit.core import phase_flows as W
from mathkit.core.ode import residual, rk4

RNG = np.random.default_rng(4)
FLOWS = {
    "вузол": (W.stretch(1, 2), lambda z: np.stack([z[0], 2 * z[1]])),
    "гіперболічний поворот": (W.stretch(1, -1), lambda z: np.stack([z[0], -z[1]])),
    "поворот": (W.rotation, lambda z: np.stack([z[1], -z[0]])),
    "перевернутий маятник": (W.boost, lambda z: np.stack([z[1], z[0]])),
    "зсув": (W.drift, lambda z: np.stack([z[1], 0 * z[1]])),
    "падіння": (W.fall, lambda z: np.stack([z[1], 0 * z[1] + 1])),
    "синусний зсув": (W.sine_shear, lambda z: np.stack([np.sin(z[1]), 0 * z[1]])),
}


@pytest.mark.parametrize("name", FLOWS)
def test_group_property_and_velocity_field(name):
    flow, field = FLOWS[name]
    z = RNG.normal(size=(2, 30))
    for s, t in ((0.3, 0.9), (-1.1, 0.4)):
        assert np.allclose(flow(s + t, z), flow(s, flow(t, z)))
    assert np.allclose(flow(0, z), z)
    h = 1e-6
    assert np.allclose((flow(h, z) - flow(-h, z)) / (2 * h), field(z), atol=1e-6)
    assert np.allclose(W.push_through(field, z, 0.8), flow(0.8, z), atol=1e-6)


def test_ex_not_a_group():
    def shaky(t, x):
        return x + math.sin(t)

    assert shaky(-1, shaky(1, 0.0)) == pytest.approx(0)
    assert abs(shaky(1, shaky(1, 0.0)) - shaky(2, 0.0)) > 0.5


def test_ex_areas():
    face = W.cat()[0]
    size = abs(W.area(face))
    assert abs(W.area(W.stretch(1, 2)(0.4, face))) == pytest.approx(size * math.exp(1.2))
    for name in ("гіперболічний поворот", "поворот", "зсув", "падіння", "перевернутий маятник"):
        assert abs(W.area(FLOWS[name][0](0.7, face))) == pytest.approx(size)


def test_problem10_tetrahedron_edge_pairs():
    verts = range(4)
    edges = [frozenset(e) for e in itertools.combinations(verts, 2)]
    pairs = {frozenset(p) for p in itertools.combinations(edges, 2)}
    orbits = {
        frozenset(
            frozenset(frozenset(g[v] for v in e) for e in p) for g in itertools.permutations(verts)
        )
        for p in pairs
    }
    assert sorted(len(o) for o in orbits) == [3, 12]


def test_problem4_flows_on_the_line():
    t = np.linspace(-2, 2, 9)
    for x0 in (0.4, 2.0):
        assert (
            residual(
                lambda s, a=x0: 2 * math.atan(math.exp(s) * math.tan(a / 2)),
                lambda _, x: np.sin(x),
                t,
            )
            < 1e-6
        )
        assert residual(lambda s, a=x0: (a - 1) * math.exp(s) + 1, lambda _, x: x - 1, t) < 1e-6


def test_ex_projective_flow():
    x = np.array([0.3, -2.0, 1.7])
    assert np.allclose(W.projective(0.8, x), W.projective(0.5, W.projective(0.3, x)))
    # на колі потік визначений завжди, навіть крізь нескінченність (кут 0)
    angle = np.array([0.0, 0.4, 1.0, 3.0, -2.0])
    for s, t in ((1.0, 2.5), (-3.0, 0.7)):
        a = W.projective_on_circle(s, W.projective_on_circle(t, angle))
        b = W.projective_on_circle(s + t, angle)
        assert np.allclose(np.exp(1j * a), np.exp(1j * b))
    x = 1 / np.tan(angle[1:] / 2)
    moved = W.projective_on_circle(0.37, angle[1:])
    assert np.allclose(1 / np.tan(moved / 2), W.projective(0.37, x))


def test_problem6_linear_growth_gives_a_flow():
    # |v| ≤ 1 + |x|: розв'язок не випереджає лінійного; e^x sin x: замкнений між нулями
    _, x = rk4(lambda _, x: 1 + np.abs(x) * np.sin(x) ** 2, 0, 0.5, 6, 6000)
    assert x[-1, 0] <= 1.5 * math.exp(6) - 1
    _, x = rk4(lambda _, x: np.exp(x) * np.sin(x), 0, 1.0, 5, 20000)
    assert x[-1, 0] == pytest.approx(math.pi)


def test_problem8_taylor_shift():
    p = np.poly1d([2.0, -1.0, 0.5, 3.0])
    t = 0.7
    shifted, term = np.poly1d([0.0]), p
    for k in range(4):
        shifted = shifted + term * (t**k / math.factorial(k))
        term = term.deriv()
    x = np.linspace(-1, 1, 9)
    assert np.allclose(shifted(x), p(x + t))


def test_task_coffee():
    rate = W.stretching_rate(3.0, 200, 1000, np.random.default_rng(0))
    assert rate == pytest.approx(0.95, abs=0.03)
    # один сталий зсув розтягує лише лінійно
    line = np.stack([0 * np.linspace(0, 1, 2001), np.linspace(0, 1, 2001)])
    sizes = [np.hypot(*np.diff(W.drift(t, line))).sum() for t in (100, 200)]
    assert sizes[1] / sizes[0] == pytest.approx(2, rel=1e-3)
    ratio = 0.05 / 1e-5
    assert ratio == pytest.approx(5000)
    assert math.log(ratio) / rate == pytest.approx(9, abs=0.3)


def test_task_half_step():
    a, b = 1.6, -360.0
    half = W.affine_iterate(a, b, 0.5, np.array([1000.0, 500.0]))
    assert np.allclose(W.affine_iterate(a, b, 0.5, half), a * np.array([1000.0, 500.0]) + b)
    month = W.affine_iterate(a, b, 1 / 12, 1000.0)
    assert month == pytest.approx(1016.0, abs=0.1)
    assert 1.6 ** (1 / 12) - 1 == pytest.approx(0.0399, abs=1e-4)
    # x ↦ 2x/(1 + x) — потік логістичного рівняння за час ln 2
    x = np.linspace(0.1, 3, 7)

    def logistic_step(m, x):
        return m * x / (1 + (m - 1) * x)

    root = logistic_step(math.sqrt(2), logistic_step(math.sqrt(2), x))
    assert np.allclose(root, 2 * x / (1 + x))


def test_task_atoms():
    mass = 87 * 1.66054e-27
    size, cold = W.kick_cooling(50e-6, 1e-6, mass, 0.1)
    assert size == pytest.approx(9.8e-4, rel=0.01)
    assert cold == pytest.approx(2.6e-9, rel=0.02)
    # площа у фазовій площині незмінна: перевірка на хмарі
    rng = np.random.default_rng(1)
    z = rng.normal(size=(2, 200000))
    z = W.drift(5.0, z)
    slope = np.cov(z)[0, 1] / np.var(z[0])
    kicked = np.stack([z[0], z[1] - slope * z[0]])
    assert kicked[1].std() * kicked[0].std() == pytest.approx(1, rel=0.01)
    assert kicked[1].std() == pytest.approx(1 / math.sqrt(26), rel=0.01)


def test_task_rocket():
    # додавання швидкостей — груповий закон
    u, v = W.rocket(0.7)[0], W.rocket(1.1)[0]
    assert (u + v) / (1 + u * v) == pytest.approx(W.rocket(1.8)[0])
    assert residual(lambda s: math.tanh(s), lambda _, v: 1 - v**2, np.linspace(-1, 1, 9)) < 1e-6
    speed, path, earth = W.rocket(1.0)
    assert (speed, path, earth) == pytest.approx((0.774, 0.563, 1.187), abs=0.002)
    assert W.crew_time(4.25) == pytest.approx(3.54, abs=0.02)
    assert W.crew_time(26000) == pytest.approx(19.8, abs=0.1)
    assert W.crew_time(2.5e6) == pytest.approx(28.6, abs=0.1)
