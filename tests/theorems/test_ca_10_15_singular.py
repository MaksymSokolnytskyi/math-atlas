"""Шабат, ч. 2, §15: голоморфність положення особливості, лема про продовження, ребро, принцип аргументу для кривих; задачі."""

import numpy as np
from hypothesis import given, settings
from hypothesis import strategies as st
from scipy.integrate import solve_ivp

from mathkit.core import singular_sets as S

seeds = st.integers(0, 10_000)
quick = settings(max_examples=25, deadline=None)
fair = {"a": 0.5, "b": 0.5}


@quick
@given(st.floats(0, 2 * np.pi), st.floats(0, 0.6))
def test_circle_potential_is_constant_inside(angle, size):
    """с. 521: ∫ln|ζ − ρe^{iθ}|dθ сталий у крузі |ζ| < ρ, а поза ним — ні."""
    t = 2 * np.pi * np.arange(400) / 400
    mean = lambda z: np.mean(np.log(np.abs(z - np.exp(1j * t))))  # noqa: E731
    assert abs(mean(size * np.exp(1j * angle))) < 1e-10
    assert np.isclose(mean(1.7 * np.exp(1j * angle)), np.log(1.7))


@quick
@given(st.floats(0.8, 1.6), st.floats(-0.5, 0.5))
def test_singularity_position_is_holomorphic(a, b):
    """Теорема Гартогса: полюс розв'язку задовольняє умови Коші — Рімана за початковим значенням."""
    h, start = 1e-4, a + 1j * b
    along = (S.explosion(start + h) - S.explosion(start - h)) / (2 * h)
    across = (S.explosion(start + 1j * h) - S.explosion(start - 1j * h)) / (2j * h)
    assert np.isclose(along, across, rtol=1e-5)


def test_radii_locate_the_pole():
    pole = 0.35 + 0.2j
    for angle in (0.2, 2.6, 4.4):
        center = 1.3 * np.exp(1j * angle)
        assert np.isclose(S.radius(S.shifted([pole], center)), abs(pole - center))


def test_extension_lemma():
    """с. 524: ряд (1) продовжується мероморфно тоді, коли від'ємні коефіцієнти мають скінченну рекурентність."""
    a, b = 0.3 + 0.1j, -0.2j
    k = np.arange(12)
    pole = a**k + 2 * b**k  # коефіцієнти при z^{-k-1} для 1/(z−a) + 2/(z−b)
    assert np.allclose(pole[2:] - (a + b) * pole[1:-1] + a * b * pole[:-2], 0)
    essential = 1 / np.array([1.0, *np.cumprod(np.arange(1.0, 12))])  # e^{1/z}
    for size in (2, 3, 4):
        table = np.array([[essential[i + j] for j in range(size)] for i in range(size)])
        assert abs(np.linalg.det(table)) > 0


@quick
@given(seeds)
def test_edge_disc_touches_only_at_the_origin(seed):
    """с. 527–528 з правильним коефіцієнтом при формі Леві: поверхня S₀ поза клином, крім однієї точки."""
    rng = np.random.default_rng(seed)
    levi = rng.uniform(-3, 3, 2)
    r, t = rng.uniform(1e-6, 0.1, 4000), rng.uniform(0, 2 * np.pi, 4000)
    x, y = r * np.cos(t), r * np.sin(t)
    one, two = 2 * x + x**2 - y**2 + 2 * levi[0] * x**2, -2 * x + x**2 - y**2 + 2 * levi[1] * x**2
    assert np.all(np.minimum(one, two) < 0)


def test_argument_principle_for_curves():
    """с. 530, задача 1: другий доданок НЕдодатний; для f = (1, ζ) у крузі радіуса R він дорівнює −R²/(1 + R²)."""
    big = 1.5
    t = 2 * np.pi * np.arange(400) / 400
    z = big * np.exp(1j * t)
    boundary = np.mean(np.conj(z) / (1 + np.abs(z) ** 2) * z)
    r = (np.arange(4000) + 0.5) / 4000 * big
    area = np.sum(2 * np.pi * r / (1 + r**2) ** 2) * big / 4000
    assert np.isclose(boundary - area / np.pi, 0, atol=1e-6) and boundary > 0


def test_osgood_triple_has_no_relation():
    """с. 531, задача 14: для (u, uv, uveᵛ) якобіан нульовий, але одночлени степеня m незалежні."""
    v = np.linspace(-1, 1, 60)
    for m in (1, 2, 3):
        monomials = [v ** (i + j) * np.exp(j * v) for i in range(m + 1) for j in range(m + 1 - i)]
        assert np.linalg.matrix_rank(np.array(monomials), tol=1e-9) == len(monomials)


def test_task_explosion():
    top = lambda t, y: y[0] - 1e6  # noqa: E731
    top.terminal = True
    for start in (0.5, 1, 2):
        run = solve_ivp(lambda t, y: y**2 + t, (0, 3), [start], events=top, rtol=1e-10, atol=1e-10)
        assert np.isclose(run.t[-1], S.explosion(start).real, atol=1e-5)
    assert np.isclose(S.explosion(1).real, 0.93056, atol=1e-5)


def test_task_critical():
    c = S.magnetization(None, 14)
    assert np.allclose(c[:8], [1, 0, -2, -8, -34, -152, -714, -3472])
    exact = (np.sqrt(2) - 1) ** 2
    assert np.isclose(1 / S.ratios(c[1:])[1][-1], exact, rtol=0.01)
    for x in (0.2, 0.4, 0.6):
        r, mu = S.ratios(S.magnetization(x, 12))
        assert np.isclose(1 / mu[-1], ((1 - x) / (1 + x)) ** 2, rtol=2e-3)
        assert np.isclose(11 * (1 - r[-1] / mu[-1]) - 1, 1 / 8, atol=0.03)


@quick
@given(st.text("ab", min_size=2, max_size=4), st.floats(0.2, 0.8))
def test_task_patterns(pattern, p):
    letters = {"a": p, "b": 1 - p}
    n = np.arange(301)
    stats = []
    for length in (200, 300):
        d = S.distribution(pattern, letters, length)
        mean = d @ n[: length + 1]
        stats.append((mean, d @ n[: length + 1] ** 2 - mean**2))
    slope = np.subtract(*stats[::-1]) / 100
    assert np.allclose(slope, S.moments(pattern, letters), rtol=1e-3)


def test_task_patterns_numbers():
    spread = {q: S.moments(q, fair)[1] for q in ("abb", "aba", "aaa")}
    assert np.allclose(
        [spread["abb"], spread["aba"], spread["aaa"]], [3 / 64, 7 / 64, 15 / 64], atol=1e-5
    )


def test_task_spins():
    g = np.linspace(-40, 40, 801)
    z = g + 1j * g[:, None]
    for first, second, degree in ((1 + 0 * z, z, 1), (z**2 - 1, z, 2), (z**3 - 1, 2 * z + 1, 3)):
        assert np.isclose(S.charge(S.spins(first, second)), degree, atol=2e-3)
    w = np.conj(z)
    assert np.isclose(
        S.charge(S.spins(w**2 - 1, w)), -2, atol=2e-3
    )  # антиголоморфне поле має протилежний заряд
