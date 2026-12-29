"""Шабат, ч. 2, §10: точки невизначеності, коцикли, розбиття одиниці, ∂̄-рівняння, розклад Хефера;
задачі про годинники, число Черна, вітер та інтегратор."""

import numpy as np
import pytest

from mathkit.core import cousin as C

LINKS = [
    (0, 1),
    (0, 2),
    (0, 3),
    (1, 2),
    (1, 4),
    (2, 3),
    (2, 4),
    (2, 5),
    (3, 5),
    (3, 6),
    (4, 5),
    (4, 7),
    (5, 6),
    (5, 7),
    (6, 7),
]
TIMES = np.array([0, -26, -7, 66, 26, -66, 0, -25.0])


def test_indeterminacy_at_infinity():
    """Многочлен z₁ + z₂ у точці (∞, ∞) має границею будь-яке b."""
    t = 1e8
    for b in (0, 5 - 2j, -3e3):
        assert (b - t) + t == pytest.approx(b)


def test_gluing_with_a_partition_of_unity():
    x = np.linspace(-1.95, 1.95, 401)
    cover = ((-2, -0.2), (-0.9, 0.9), (0.2, 2))
    pieces = (np.sin, lambda x: x**2 - 1, np.exp)
    e = C.partition(x, cover)
    assert np.allclose(e.sum(axis=0), 1) and all(
        (e[i][(x <= a) | (x >= b)] == 0).all() for i, (a, b) in enumerate(cover)
    )
    fixed = np.array([f(x) for f in pieces]) + C.corrections(x, cover, pieces)
    assert np.nanmax(np.nanmax(fixed, axis=0) - np.nanmin(fixed, axis=0)) < 1e-12


def test_unsolvable_data():
    """C²∖{0}: h = 1/(z₁z₂) не є різницею: ∮∮ h dz₁dz₂ ≠ 0, а для функцій, голоморфних при z₁≠0 чи z₂≠0, — нуль."""
    t = np.exp(2j * np.pi * np.arange(64) / 64)
    z, w = np.meshgrid(t, t)
    mean = lambda f: np.mean(f * z * w)  # noqa: E731
    assert mean(1 / (z * w)) == pytest.approx(1)
    assert abs(mean(np.exp(w) / z**2 + 3 / z)) < 1e-12 and abs(mean(np.cos(z) / w)) < 1e-12


def test_task_clocks():
    rng = np.random.default_rng(0)
    clean = {(a, b): TIMES[b] - TIMES[a] + rng.normal(0, 0.05) for a, b in LINKS}
    assert max(map(abs, C.triangle_sums(clean).values())) < 0.35
    assert np.abs(C.offsets(clean) - TIMES).max() < 0.2
    for link in LINKS:
        broken = {**clean, link: clean[link] + 8}
        assert C.suspect(broken, 0.5) == link
        assert np.abs(C.offsets(broken) - TIMES).max() > 0.7
        broken.pop(link)
        assert np.abs(C.offsets(broken) - TIMES).max() < 0.3


def test_task_chern():
    assert [C.chern(m) for m in (-3, -1.5, -0.5, 0.5, 1.5, 3)] == [0, -1, -1, 1, 1, 0]
    assert all(C.chern(1, n) == 1 for n in (3, 4, 5, 8))
    phases = np.exp(2j * np.pi * np.random.default_rng(0).random((24, 24)))
    assert np.allclose(C.fluxes(1, 24), C.fluxes(1, 24, phases))
    total = C.fluxes(1, 24).sum() / (2 * np.pi)
    assert total == pytest.approx(1, abs=1e-12)


def test_task_wind():
    n, half = 128, 8.0
    h = 2 * half / n
    x = -half + h * np.arange(n)
    a, b = np.meshgrid(x, x, indexing="ij")
    r2 = (a - 1) ** 2 + b**2
    source = 2 * np.exp(-r2)
    swirl = np.where(
        r2 > 0, (1 - np.exp(-r2)) / np.maximum(r2, 1e-30), 1
    )  # точна відповідь: v = swirl·r
    u, v = C.wind(0 * source, source, h)
    assert np.abs(u + swirl * b).max() < 0.004 and np.abs(v - swirl * (a - 1)).max() < 0.004
    u, v = C.wind(source, 0 * source, h)
    assert np.abs(u - swirl * (a - 1)).max() < 0.004 and np.abs(v - swirl * b).max() < 0.004


def test_dbar_equation():
    """∂f/∂z̄ = g чисельно."""
    n, h = 128, 0.1
    x = h * (np.arange(n) - n / 2)
    a, b = np.meshgrid(x, x, indexing="ij")
    g = (1 + 1j * a) * np.exp(-((a - 0.5) ** 2) - b**2)
    f = C.cauchy_transform(g, h)
    left = (np.gradient(f, h, axis=0) + 1j * np.gradient(f, h, axis=1)) / 2
    assert np.abs(left - g)[2:-2, 2:-2].max() < 0.02


def test_hefer_identity():
    rng = np.random.default_rng(1)
    for _ in range(50):
        z, w = rng.normal(size=(2, 4))
        assert C.hefer(z, w) @ (w - z) == pytest.approx(
            C.henon_heiles(w) - C.henon_heiles(z), abs=1e-12
        )
    assert np.allclose(C.hefer(z, z), C.gradient(z))


def test_task_energy():
    z = np.array([0.1, -0.1, 0, 0])
    z[2] = np.sqrt(2 * (0.125 - C.henon_heiles(z)))
    path = C.conserve(z, 0.2, 1000)
    assert max(abs(C.henon_heiles(p) - 0.125) for p in path) < 1e-12
    assert np.abs(path[:, :2]).max() < 0.7
    other = C.heun(z, 0.2, 1000)
    assert len(other) < 900 and C.henon_heiles(other[-1]) > 1 / 6
