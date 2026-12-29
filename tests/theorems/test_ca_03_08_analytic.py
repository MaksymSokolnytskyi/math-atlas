"""Шабат, ч. 1, §8: вітки кореня, логарифма й степеня, перестановки при обході, ряди Пюізо; радарний знімок,
критична точка, повне внутрішнє відбиття, платформа на трьох ногах."""

import math
from itertools import pairwise

import numpy as np
import pytest
from hypothesis import given, settings
from hypothesis import strategies as st

from mathkit.core import multivalued as M
from mathkit.core.residues import laurent

part = st.floats(-2, 2)
points = st.builds(complex, part, part).filter(lambda z: abs(z) > 0.1)


def roots_of(n):
    return lambda z: complex(z) ** (1 / n) * np.exp(2j * np.pi * np.arange(n) / n)


# ── П. 28 ───────────────────────────────────────────────────────────────────────────────────


def test_same_value_different_germs():
    a = -(np.pi**2)
    f = lambda phi: np.exp(np.pi * np.exp(0.5j * phi))  # noqa: E731
    assert f(np.pi) == pytest.approx(-1) and f(-np.pi) == pytest.approx(-1)
    slopes = [np.exp(s) / (2 * s) for s in (1j * np.pi, -1j * np.pi)]  # похідна e^{√z}
    assert abs(slopes[0] - slopes[1]) > 0.1 and slopes[0] ** 2 * 4 * a == pytest.approx(1)


@given(points, st.integers(2, 6))
def test_monodromy_without_the_branch_point(z, n):
    loop = z + 0.8 * abs(z) * np.exp(1j * np.linspace(0, 2 * np.pi, 300))  # нуль зовні
    assert M.monodromy(roots_of(n), loop) == tuple(range(n))
    assert M.cycles(M.monodromy(roots_of(n), M.circle(0, abs(z), 0.3))) == [n]


def test_logarithm_climbs():
    path = np.concatenate([M.circle(0, 1, 0.2)] * 3)
    turn = np.cumsum(np.angle(path[1:] / path[:-1]))[-1]
    assert turn == pytest.approx(6 * np.pi)


# ── П. 29 ───────────────────────────────────────────────────────────────────────────────────


@given(points, st.integers(1, 7), st.integers(1, 7))
def test_rational_power_has_q_values(z, p, q):
    g = math.gcd(p, q)
    w = M.power_values(z, p / q, np.arange(3 * q))
    same = np.abs(w[:, None] - w) < 1e-6 * abs(
        w[0]
    )  # не округлення: воно ділить рівні на межі розряду
    assert len(np.unique(same.argmax(axis=1))) == q // g
    assert np.allclose(w ** (q // g), z ** (p // g))


def test_irrational_and_complex_powers():
    w = M.power_values(1, math.sqrt(2), np.arange(400))
    assert np.allclose(np.abs(w), 1) and len(np.unique(np.round(w, 9))) == 400
    angles = np.sort(np.angle(w))
    assert np.diff(angles).max() < 0.05  # щільно на колі
    v = M.power_values(1j, 1j, [-1, 0, 1])
    assert np.allclose(v, np.exp(-(np.pi / 2 + 2 * np.pi * np.array([-1, 0, 1]))))
    u = np.abs(M.power_values(2, 0.3 + 0.1j, np.arange(5)))
    assert np.allclose(u[1:] / u[:-1], math.exp(-0.2 * np.pi))


@given(points)
def test_arccosine(z):
    for s in (np.sqrt(z * z - 1), -np.sqrt(z * z - 1)):
        assert np.cos(1j * np.log(z + s)) == pytest.approx(z, abs=1e-9)
        assert np.sin(-1j * np.log(1j * z + 1j * s * 1)) == pytest.approx(z, abs=1e-9)


# ── П. 30 ───────────────────────────────────────────────────────────────────────────────────


def test_nested_root_permutations():
    f = M.nested_root
    assert M.cycles(M.monodromy(f, M.circle(0, 0.5, 0.3))) == [2, 2]
    assert M.cycles(M.monodromy(f, M.circle(1, 0.5, 0.3))) == [2, 1, 1]
    assert M.cycles(M.monodromy(f, M.circle(0, 2, 0.3))) == [4]
    assert M.cycles(M.monodromy(f, M.circle(0.5 + 1.5j, 0.5))) == [1, 1, 1, 1]


def test_puiseux_series():
    c = laurent(lambda s: np.sqrt(1 + s), 0, 0.5, [0, 1, 2, 3])  # s = √z
    assert np.allclose(c, [1, 1 / 2, -1 / 8, 1 / 16])
    d = laurent(
        lambda s: 1j * np.sqrt((np.sqrt(1 + s * s) - 1) / (s * s)), 0, 0.5, [0, 1, 2]
    )  # s = √(z − 1)
    assert np.allclose(d / d[0], [1, 0, -1 / 8]) and abs(d[0]) == pytest.approx(1 / math.sqrt(2))
    e = laurent(lambda s: np.sqrt((1 + np.sqrt(1 + s)) / 2), 0, 0.5, [0, 1])  # s = z − 1
    assert np.allclose(e, [1, 1 / 8])


def test_removable_after_all():
    z = 0.4 * np.exp(1j * np.linspace(0, 2 * np.pi, 9))
    s = np.sqrt(z)
    assert np.allclose(np.sin(s) / s, np.sin(-s) / -s)
    c = laurent(lambda z: np.sin(np.sqrt(z)) / np.sqrt(z), 0, 1.0, [-1, 0, 1, 2])
    assert np.allclose(c, [0, 1, -1 / 6, 1 / 120])


# ── Задачі ──────────────────────────────────────────────────────────────────────────────────


def scene():
    n, wave = 96, 0.0555
    y, x = np.mgrid[:n, :n]
    depth = 0.14 * np.exp(-((x - 50) ** 2 + (y - 46) ** 2) / (2 * 17**2))
    noise = 0.15 + 1.6 * np.exp(-((x - 70) ** 2 + (y - 30) ** 2) / (2 * 7**2))
    true = 4 * np.pi * depth / wave
    return true, M.wrap(true + noise * np.random.default_rng(5).standard_normal((n, n))), noise


def test_task_radar():
    true, phase, noise = scene()
    assert true.max() / (2 * np.pi) == pytest.approx(5.05, abs=0.01)
    turns = M.winding(phase)
    assert (turns > 0).sum() == (turns < 0).sum() == 26
    assert not M.winding(M.wrap(true)).any()
    assert np.allclose(M.unwrap(M.wrap(true)), true, atol=1e-6)

    def wrong(q):
        e = q - true
        e -= 2 * np.pi * np.round(np.median(e) / (2 * np.pi))
        return (np.abs(e[noise < 0.4]) > np.pi).mean()

    assert wrong(M.unwrap(phase, M.cuts(turns))) == 0
    assert wrong(M.unwrap(phase)) > 0.05
    assert np.abs(phase).max() * 0.0555 / (4 * np.pi) < 0.014


def test_task_critical():
    assert np.allclose(M.volumes(1, 1), 1, atol=1e-4)
    for d in (1e-4, -1e-4, 1e-3):
        v = min(M.volumes(1 + d, 1), key=lambda w: abs(w.imag)).real
        assert v - 1 == pytest.approx(-math.copysign((2 * abs(d) / 3) ** (1 / 3), d), rel=0.1)
    assert min(M.volumes(1.01, 1).real) == pytest.approx(0.846, abs=1e-3)
    assert np.isreal(M.spinodal(0.95)).all() and not np.isreal(M.spinodal(1.05)).any()
    p, liquid, vapour = M.boiling(0.9)
    assert p == pytest.approx(0.647, abs=1e-3) and vapour / liquid > 3
    corners = [(0.9, 0.87), (0.9, 1.35), (1.1, 1.35), (1.1, 0.53), (0.9, 0.53)]
    route = np.concatenate([np.linspace(a, b, 400) for a, b in pairwise(corners)])
    now = volume = [min(M.volumes(0.87, 0.9).real)]
    for t, q in route:
        w = M.volumes(q, t)
        volume = [*volume, w[np.abs(w - volume[-1]).argmin()].real]
    volume = np.array(volume)
    assert volume[0] == now[0] and np.abs(np.diff(np.log(volume))).max() < 0.02
    assert volume[-1] == pytest.approx(max(M.volumes(0.53, 0.9).real), rel=1e-6)


def test_task_gap():
    args = (1.5, math.pi / 4, 0.85e-6)
    d = np.array([0, 1e-7, 5e-7, 1e-6, 5e-5])
    t = M.passed(d, *args)
    assert t[:4] == pytest.approx([1, 0.837, 0.109, 0.0078], abs=1e-3) and t[4] < 1e-100
    assert np.allclose(t, M.passed(d, *args, sign=-1))
    kappa = 2 * np.pi / 0.85e-6 * math.sqrt(0.125)
    assert 1 / kappa == pytest.approx(0.383e-6, rel=1e-2)
    below = M.passed(np.array([1e-7, 1e-6]), 1.5, 0.5, 0.85e-6)
    assert (below > 0.7).all()  # кут менший за граничний: згасання немає


def test_task_platform():
    p = M.Platform([0, 8, 3 + 6j], [0, 4, 2 + 3.2j])
    x = p.pose(5.3 + 3.5j, -0.2)
    poses, counts = p.all_poses(x, np.random.default_rng(2), 9)
    assert counts[0] == 1 and counts[-1] == 6
    assert sum(p.is_real(q) for q in poses) == 4
    assert np.allclose(
        [np.sqrt(np.abs(p.squares(q))) for q in poses], [6.351, 2.968, 4.902], atol=1e-3
    )
    rng = np.random.default_rng(0)
    for _ in range(60):  # незалежно: Ньютон із випадкових точок не знаходить нічого нового
        y = rng.standard_normal((4, 2)) @ [6, 6j]
        try:
            y = p.newton(y, p.squares(x), 60)
        except np.linalg.LinAlgError:
            continue
        if np.isfinite(y).all() and np.abs(p.squares(y) - p.squares(x)).max() < 1e-8:
            assert min(np.abs(y - q).max() for q in poses) < 1e-5


@settings(max_examples=30)
@given(st.permutations(range(6)))
def test_cycle_lengths(p):
    lengths = M.cycles(tuple(p))
    assert sum(lengths) == 6
    q = np.arange(6)
    for _ in range(math.lcm(*lengths)):
        q = np.array(p)[q]
    assert (q == np.arange(6)).all()


def test_exercises():
    f = lambda z: np.sqrt(complex(z)) * np.array([1, -1]) * 1.0  # noqa: E731
    assert M.cycles(M.monodromy(f, M.circle(0, 1))) == [2]
    g = lambda z: np.sqrt(complex(z * (z - 1))) * np.array([1, -1])  # noqa: E731
    assert M.cycles(M.monodromy(g, M.circle(0, 3, 0.1))) == [1, 1]
    assert M.cycles(M.monodromy(g, M.circle(0, 0.5, 0.1))) == [2]
    h = lambda z: (np.sqrt(complex(z)) * np.array([[1], [-1]]) + roots_of(3)(z)).ravel()  # noqa: E731
    assert M.cycles(M.monodromy(h, M.circle(0, 1, 0.1))) == [6]
    assert np.exp(1j * (np.log(1 + 0j) + 2j * np.pi * -1)).real == pytest.approx(535.49, abs=0.01)
