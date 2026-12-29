"""Шабат, ч. 1, §14: гармонічні функції, інтеграл Пуассона, субгармонічність, теорема Гартогса;
дендрити, безшовна вставка, електроди, мітки на графі, обертове сідло."""

import math

import numpy as np
import pytest
from hypothesis import given, settings
from hypothesis import strategies as st

from mathkit.core import harmonic as H

inside = st.builds(lambda r, t: r * np.exp(1j * t), st.floats(0, 0.9), st.floats(0, 6.28))
coefs = st.lists(st.floats(-2, 2), min_size=6, max_size=6)


def _wave(c, t):
    return (
        c[0]
        + c[1] * np.cos(t)
        + c[2] * np.sin(t)
        + c[3] * np.cos(3 * t)
        + c[4] * np.sin(4 * t)
        + c[5] * np.cos(7 * t)
    )


# ── П. 44 ───────────────────────────────────────────────────────────────────────────────────


@given(coefs, st.floats(0.05, 0.3))
def test_mean_value(c, r):
    u = lambda z: (c[0] + c[1] * z + c[2] * z**2 + c[3] * np.exp(z)).real  # noqa: E731
    z0 = 0.4 - 0.3j
    assert H.circle_mean(u, z0, r) == pytest.approx(u(z0), abs=1e-9)


def test_laplacian_is_four_times_mixed_derivative():
    h = 1e-3
    u = lambda z: (z**3 * np.conj(z) ** 2).real  # noqa: E731
    z = 0.7 + 0.4j
    lap = (u(z + h) + u(z - h) + u(z + 1j * h) + u(z - 1j * h) - 4 * u(z)) / h**2
    assert lap == pytest.approx(4 * (6 * z**2 * np.conj(z)).real, rel=1e-4)


def test_small_circles_are_not_enough():
    """Контрприклад до теореми 3 у надрукованому вигляді: r₀(z) = |y|, а функція розривна."""
    u = lambda z: np.sign(np.asarray(z).imag)  # noqa: E731
    for z in (0.3 + 0.01j, -1 - 0.2j):
        assert H.circle_mean(u, z, 0.99 * abs(z.imag)) == u(z)
    for r in (0.1, 1.0):
        assert H.circle_mean(u, 0.5 + 0j, r) == pytest.approx(0, abs=1e-12)
    assert H.circle_mean(u, 0.3 + 0.01j, 0.5) < 0.1  # більший круг викриває


def test_one_missing_point():
    """Задача 12: φ = 1 − Re 1/z дорівнює нулю на колі без точки 0."""
    t = np.linspace(0.1, 2 * np.pi - 0.1, 50) + np.pi
    z = 0.5 + 0.5 * np.exp(1j * t)
    phi = lambda q: 1 - (1 / q).real  # noqa: E731
    ok = np.abs(z) > 1e-3
    assert np.allclose(phi(z[ok]), 0, atol=1e-9) and phi(0.5 + 0j) == -1


# ── П. 45 ───────────────────────────────────────────────────────────────────────────────────


@given(inside, coefs)
def test_poisson_integral(z, c):
    n = 1024
    t = 2 * np.pi * np.arange(n) / n
    p = H.poisson_kernel(t, abs(z), np.angle(z))
    assert (p > 0).all() and p.mean() * 2 * np.pi == pytest.approx(1)
    data = _wave(c, t)
    u = (p * data).mean() * 2 * np.pi
    assert u == pytest.approx(H.extend(data, np.array(z)), abs=1e-9)
    assert data.min() - 1e-9 <= u <= data.max() + 1e-9
    r = abs(z)
    q = np.array([1.0, *np.abs(data)])  # Гарнак для додатних даних
    v = H.extend(np.abs(data) + 0.1, np.array([0j, z])) if q.size else None
    assert (1 - r) / (1 + r) * v[0] - 1e-6 <= v[1] <= (1 + r) / (1 - r) * v[0] + 1e-6


def test_boundary_values_are_attained():
    n = 4096
    t = 2 * np.pi * np.arange(n) / n
    data = np.abs(np.sin(t)) + (t > 3) * 0.0
    gaps = [
        np.abs(H.extend(data, (1 - d) * np.exp(1j * t)) - data).max() for d in (0.1, 0.01, 0.001)
    ]
    assert gaps[0] > gaps[1] > gaps[2] and gaps[2] < 0.01


def test_grid_solution():
    n = 81
    x, y = np.meshgrid(np.linspace(-1.1, 1.1, n), np.linspace(-1.1, 1.1, n))
    disc = np.hypot(x, y) < 1
    exact = x**3 - 3 * x * y**2 + 2 * x * y
    u = H.Dirichlet(disc).solve(exact)
    assert np.abs(u - exact).max() < 1e-9  # різницевий лапласіан кубічного многочлена точний
    assert u[disc].max() <= u[~disc].max()


# ── П. 46 ───────────────────────────────────────────────────────────────────────────────────


@settings(deadline=None)
@given(st.lists(inside, min_size=1, max_size=4), inside, st.floats(0.05, 0.6))
def test_log_modulus_is_subharmonic(zeros, z, r):
    def u(q):
        return np.log(np.maximum(np.abs(np.asarray(q)[..., None] - np.array(zeros)), 1e-300)).sum(
            -1
        )

    mean = H.circle_mean(u, z, r)
    exact = sum(
        max(math.log(max(abs(z - a), 1e-300)), math.log(r)) for a in zeros
    )  # формула Єнсена
    assert mean == pytest.approx(exact, abs=0.05)
    assert float(u(z)) <= mean + 0.05


def test_composition_needs_monotonicity():
    """Задача 19: опуклої функції мало — потрібна ще й неспадна."""
    phi = lambda z: np.abs(z) ** 2  # noqa: E731
    for u, good in ((lambda s: -s, False), (np.exp, True)):
        value, mean = u(phi(0.3 + 0.1j)), H.circle_mean(lambda z, u=u: u(phi(z)), 0.3 + 0.1j, 0.2)
        assert (value <= mean) == good
    assert np.exp(0.4) <= H.circle_mean(lambda z: np.exp(z.real), 0.4, 0.3)


def test_three_circles():
    rng = np.random.default_rng(3)
    c = rng.normal(size=6) + 1j * rng.normal(size=6)
    r = np.geomspace(0.05, 20, 60)
    t = np.exp(2j * np.pi * np.arange(4096) / 4096)
    m = np.log([np.abs(np.polyval(c, q * t)).max() for q in r])
    assert (np.diff(m, 2) > -1e-6).all()  # опукла за ln r
    assert (np.diff(m - 5 * np.log(r)) < 0).all()  # задача 3
    assert np.exp(m[-1] - m[0]) > 1


def test_upper_limit_theorem():
    """Теорема Гартогса: |z|ᵏ поточково → 0 у крузі, на компакті — рівномірно; без субгармонічності хибно."""
    r = np.linspace(0, 0.9, 200)
    assert (r[None] ** np.array([50, 100, 200])[:, None]).max(1) == pytest.approx(
        [0.9**50, 0.9**100, 0.9**200]
    )
    k = 1000
    bump = np.maximum(0, 1 - np.abs(k * np.linspace(0, 1, 10**5) - 1))
    assert bump.max() > 0.99  # поточково → 0, а максимум не спадає


def test_author_problems():
    n = 200000
    t = 2 * np.pi * (np.arange(n) + 0.5) / n
    ring = lambda z: 1.7 * np.log(np.abs(1.7 * np.exp(1j * t) - z)).mean() * 2 * np.pi  # noqa: E731
    assert [ring(z) for z in (0, 0.5 + 0.3j, -1.4j)] == pytest.approx(
        [2 * np.pi * 1.7 * math.log(1.7)] * 3
    )
    assert ring(4.0) == pytest.approx(2 * np.pi * 1.7 * math.log(4))
    y = np.linspace(-2, 2, 9)
    z = y[:, None] + 1j * np.abs(y)
    assert (
        np.allclose((np.exp(y + 0j)).imag, 0) and np.ptp((np.exp(z)).imag) > 1
    )  # задача 14: без знака хибно


# ── Задачі ──────────────────────────────────────────────────────────────────────────────────


def test_task_dendrites():
    assert [H.groove_reach(d) for d in (1, 2, 5)] == pytest.approx(
        [0.055, 0.0024, 1.9e-7], rel=0.02
    )
    w, depth = 33, 1
    mask = np.zeros((6 * w, w + 1), dtype=bool)
    mask[1:-1, 1:-1] = True
    lid = np.zeros(mask.shape)
    lid[0] = 1
    u = H.Dirichlet(mask).solve(lid)
    centre = u[depth * w, w // 2 : w // 2 + 2].mean()
    assert centre == pytest.approx(H.groove_reach(1), rel=0.03)
    assert math.exp(2 * math.pi * 20 / 10) == pytest.approx(2.9e5, rel=0.02)
    assert math.exp(2 * math.pi * 20 / 100) == pytest.approx(3.5, abs=0.02)


def test_growth_is_fractal():
    g = H.aggregate(700, 1, 101)
    p = np.argwhere(g > 0) - 50
    r = np.hypot(*p.T)
    count = (g > 0).sum()
    assert count < 0.25 * np.pi * r.max() ** 2  # порожніх заток більшість
    radius = np.hypot(*(np.argwhere((g > 0) & (g <= 100)) - 50).T).max()
    assert r.max() / radius > (count / 100) ** 0.5  # росте швидше, ніж суцільний круг


def test_task_paste():
    n = 60
    x, y = np.meshgrid(np.linspace(0, 1, n), np.linspace(0, 1, n))
    mask = np.hypot(x - 0.5, y - 0.5) < 0.35
    patch = np.sin(20 * x) * 0.2 + 0.3 * x
    picture = 0.8 - 0.3 * y
    done = H.paste(patch, picture, mask)
    change = done - patch
    rim = mask ^ (
        np.roll(mask, 1, 0)
        | np.roll(mask, -1, 0)
        | np.roll(mask, 1, 1)
        | np.roll(mask, -1, 1)
        | mask
    )
    gap = (picture - patch)[rim]
    assert (
        gap.min() - 1e-9 <= change[mask].min() and change[mask].max() <= gap.max() + 1e-9
    )  # принцип максимуму
    assert np.allclose(H.laplacian(done)[mask], H.laplacian(patch)[mask])
    assert np.allclose(done[~mask], picture[~mask])


def test_task_scalp():
    assert H.visible_modes(0.8, 0.01) == 20 and H.visible_modes(0.7, 0.01) == 12
    assert H.visible_modes(0.8, 0.001) == 30  # удесятеро менший шум додає лише 10 гармонік
    n = 256
    t = 2 * np.pi * np.arange(n) / n
    brain = np.exp((np.cos(t - 1) - 1) / 0.05)
    skin = H.extend(brain, 0.8 * np.exp(1j * t))
    assert np.abs(H.lift(skin, 0.8, 30) - brain).max() < 0.01
    noisy = skin + 1e-3 * np.random.default_rng(0).standard_normal(n)
    errors = [np.abs(H.lift(noisy, 0.8, m) - brain).max() for m in (5, 18, 60)]
    assert errors[1] < errors[0] and errors[1] < errors[2] / 10  # оптимум посередині


def test_task_labels():
    rng = np.random.default_rng(0)
    a, b = np.sort(rng.uniform(0, np.pi, 200)), np.sort(rng.uniform(0, np.pi, 200))
    p = (
        np.r_[np.c_[np.cos(a), np.sin(a)], np.c_[1 - np.cos(b), 0.45 - np.sin(b)]]
        + rng.normal(size=(400, 2)) * 0.07
    )
    truth = np.repeat([0, 1], 200)
    known = np.array([10, 390])
    near = np.hypot(*(p[:, None] - p[known]).transpose(2, 0, 1)).argmin(1)
    u = H.spread_labels(p, known, np.array([-1.0, 1.0]))
    assert (np.abs(u) <= 1 + 1e-9).all()
    good = ((u > np.median(u)) == truth).mean()
    assert good > 0.97 and good > (near == truth).mean() + 0.1


def test_labels_degenerate_when_rare():
    """У квадраті з двома мітками значення тягнуться до сталої, що більше точок — то дужче."""
    spread = []
    for n in (200, 1200):
        rng = np.random.default_rng(1)
        p = np.r_[[[0.2, 0.5], [0.8, 0.5]], rng.uniform(size=(n, 2))]
        u = H.spread_labels(p, np.array([0, 1]), np.array([-1.0, 1.0]), 10)
        spread.append(u.std())
    assert spread[1] < spread[0] < 0.5


@given(st.floats(0.05, 3))
def test_spinning_saddle(w):
    growth = np.linalg.eigvals(H.saddle_matrix(w)).real.max()
    if w < 0.99:
        assert growth > 0
    if w > 1.01:
        assert abs(growth) < 1e-7


def test_local_maximum_is_only_local():
    """Наслідок на с. 250: max(0, Re z) субгармонічна, має локальні максимуми, але не стала."""
    u = lambda z: np.maximum(0, np.real(z))  # noqa: E731
    for z in (-1 + 0j, 0j, 0.3 + 1j):
        assert u(z) <= H.circle_mean(u, z, 0.7) + 1e-12
    assert u(-1 + 0j) == H.circle_mean(u, -1 + 0j, 0.7) == 0 and u(1 + 0j) == 1


def test_poisson_in_space():
    """П. 45, (14): ядро в тривимірній кулі має середнє 1 і додатне."""
    s, w = np.polynomial.legendre.leggauss(200)
    for r in (0.0, 0.5, 0.9):
        kernel = (1 - r**2) / (1 - 2 * r * s + r**2) ** 1.5
        assert (kernel > 0).all() and (kernel * w).sum() / 2 == pytest.approx(1, abs=1e-6)
        assert (kernel * s * w).sum() / 2 == pytest.approx(
            r, abs=1e-6
        )  # крайові значення x дають x
