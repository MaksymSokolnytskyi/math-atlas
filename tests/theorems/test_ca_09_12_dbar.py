"""Шабат, ч. 2, §12: вм'ятий полікруг, нулі на замкнених поверхнях, оцінка Хермандера; рівні Ландау, вихори, нулі, острови."""

import numpy as np
from hypothesis import given, settings
from hypothesis import strategies as st

from mathkit.core import dbar_problem as D
from mathkit.core.sheaves import wrap

seeds = st.integers(0, 10_000)
quick = settings(max_examples=25, deadline=None)
unit = np.exp(2j * np.pi * np.arange(96) / 96)


@quick
@given(seeds)
def test_dented_polydisc(seed):
    """Правильні частини h₂₃ і h₃₁ окремо не продовжуються на |z₃| < 1, а коцикл усе одно тривіальний."""
    rng = np.random.default_rng(seed)
    a, b, c = rng.normal(size=3) + 1j * rng.normal(size=3)
    pole = lambda z: 1 / (z[2] - 0.75)  # noqa: E731
    h23, h31 = lambda z: a / z[1] + pole(z), lambda z: b / z[0] - pole(z) + c * z[2]
    h12 = lambda z: -a / z[1] - b / z[0] - c * z[2]  # noqa: E731
    h1, h2, h3 = lambda z: b / z[0] + c * z[2], lambda z: -a / z[1], pole
    z = np.array([0.7, 0.6, 0.3]) * np.exp(1j * rng.uniform(0, 6, 3))
    assert np.isclose(h12(z) + h23(z) + h31(z), 0)
    assert (
        np.isclose(h2(z) - h1(z), h12(z))
        and np.isclose(h3(z) - h2(z), h23(z))
        and np.isclose(h1(z) - h3(z), h31(z))
    )
    assert abs(h31((0.7, 0, 0.75 + 1e-6))) > 1e5


def test_oka_example():
    """Задача 4, с. 480: обхід аргументу z − w + 1 навколо |z| = 1 дорівнює 1 при w = 1 і 0 при w = −1."""
    assert D.winding(unit - 1 + 1) == 1 and D.winding(unit + 1 + 1) == 0
    for t in np.linspace(0, np.pi, 50):
        lower = np.exp(-1j * t)
        assert np.min(np.abs(unit[1:48] - lower + 1)) > 1e-3


@quick
@given(seeds)
def test_zeros_on_a_torus_cancel(seed):
    """Гладка двоперіодична функція: сума індексів нулів нульова."""
    rng = np.random.default_rng(seed)
    x, y = np.meshgrid(*[2 * np.pi * np.arange(48) / 48] * 2)
    f = sum(
        (rng.normal() + 1j * rng.normal()) * np.exp(1j * (p * x + q * y))
        for p in (-1, 0, 1)
        for q in (-1, 0, 1)
    )
    phase = np.angle(f)
    a, b = wrap(np.roll(phase, -1, 0) - phase), wrap(np.roll(phase, -1, 1) - phase)
    index = np.rint((a + np.roll(b, -1, 0) - np.roll(a, -1, 1) - b) / (2 * np.pi))
    assert index.sum() == 0


def test_two_components_on_the_sphere():
    """z₂ − iz₁ на дійсній сфері обходить полюси в протилежних напрямках (якщо дивитися ззовні)."""
    ring = 0.1 * unit
    value = lambda x, y: y - 1j * x  # noqa: E731
    north, south = D.winding(value(ring.real, ring.imag)), D.winding(value(ring.real, -ring.imag))
    assert north == -south and abs(north) == 1


def test_problem_3_is_misprinted():
    """с. 480: z/(1 − w²) у кулі необмежена."""
    w = 1 - 1e-6
    assert np.sqrt(1 - w**2) / (1 - w**2) > 500


def test_task_landau():
    for m in (0, 1, 7, 30):
        assert np.allclose(D.levels(lambda r: 0 * r + 1, m)[0], [1, 2, 3], atol=5e-3)
    field = lambda r: 1 + 1.5 * np.exp(-((r - 3) ** 2))  # noqa: E731
    energies = np.array([D.levels(field, m)[0][0] for m in range(40)])
    assert energies.min() > 1 and energies.max() < 2.5


def test_task_vortices():
    s, t = np.meshgrid(np.arange(32) / 32, np.arange(32) / 32)
    hexagonal = np.exp(1j * np.pi / 3)
    for tau in (1j, hexagonal, 0.3 + 1.2j):
        d = D.density(s, t, tau)
        assert np.isclose((d**2).mean() / d.mean() ** 2, D.crowding(tau))
        assert d[16, 16] < 1e-20 and np.sort(d.ravel())[1] > 1e-6
        assert np.allclose(d, D.density(s + 1, t, tau)) and np.allclose(d, D.density(s, t - 1, tau))
        assert np.isclose(D.crowding(tau), D.crowding(-1 / tau)) and np.isclose(
            D.crowding(tau), D.crowding(tau + 1)
        )
    assert np.isclose(D.crowding(1j), 1.18034, atol=1e-5) and np.isclose(
        D.crowding(hexagonal), 1.159595, atol=1e-6
    )
    rng = np.random.default_rng(0)
    assert np.all(
        D.crowding(rng.uniform(-0.5, 0.5, 300) + 1j * rng.uniform(0.6, 2, 300))
        >= D.crowding(hexagonal)
    )


@quick
@given(seeds, st.integers(2, 40))
def test_task_zeros(seed, degree):
    rng = np.random.default_rng(seed)
    c = rng.normal(size=degree + 1) + 1j * rng.normal(size=degree + 1)
    points = D.zeros(c)
    assert len(points) == degree and np.abs(D.bargmann(c, points)).max() < 1e-8 * np.linalg.norm(c)
    back = D.from_zeros(points)
    assert np.isclose(abs(np.vdot(back, c)), np.linalg.norm(c))


def test_noise_has_one_zero_per_unit_area():
    rng = np.random.default_rng(1)
    noise = (rng.normal(size=81) + 1j * rng.normal(size=81) for _ in range(60))
    counts = [np.sum(np.abs(D.zeros(c)) < 3) for c in noise]
    assert abs(np.mean(counts) - 9 * np.pi) < 1


def test_bargmann_is_the_spectrogram():
    t = np.arange(-7, 7, 1 / 40)
    h = D.hermite(20, t)
    assert np.allclose(h @ h.T / 40, np.eye(20))
    c = np.random.default_rng(0).normal(size=20)
    a, w = 0.7, -1.3
    direct = np.sum((c @ h) * 2**0.25 * np.exp(-np.pi * (t - a) ** 2 - 2j * np.pi * w * t)) / 40
    assert np.isclose(abs(direct), abs(D.bargmann(c, a - 1j * w)))


def test_task_islands():
    centres, radii, turns = np.array([-1.6 + 0.3j, 1.5 - 0.5j]), (0.7, 0.9), (3.0, -2.0)
    coefficients = D.flow(centres, radii, turns)
    w = lambda z: D.velocity(z, centres, coefficients)  # noqa: E731
    for a, r, g in zip(centres, radii, turns, strict=True):
        assert np.abs(np.real(w(a + r * unit) * unit)).max() < 1e-3
        assert np.isclose(D.circulation(w, a, 1.2 * r), g)
    h = 8 / 40
    x, y = np.meshgrid(-4 + h * np.arange(41), -2.8 + h * np.arange(29))
    z = x + 1j * y
    water = np.all([np.abs(z - a) > r for a, r in zip(centres, radii, strict=True)], axis=0)
    with np.errstate(all="ignore"):
        measured = D.along_edges(w, z, h)
        whirls = [D.along_edges(lambda q, a=a: 1 / (2j * np.pi * (q - a)), z, h) for a in centres]
    size = np.sqrt(
        np.sum(measured[0][water[:, 1:] & water[:, :-1]] ** 2)
        + np.sum(measured[1][water[1:] & water[:-1]] ** 2)
    )
    lost = lambda rest: np.sqrt(sum(np.nansum(q**2) for q in rest)) / size  # noqa: E731
    assert lost(D.potential(water, *measured)[2]) > 0.15
    _, found, rest = D.potential(water, *measured, whirls)
    assert lost(rest) < 1e-3 and np.allclose(found, turns, atol=1e-2)
