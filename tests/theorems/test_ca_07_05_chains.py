"""Шабат, ч. 2, §5: межа межі, формула Стокса, теорема Коші — Пуанкаре; задачі про зсув поверхні,
датчики, комплексний крок і магнітне поле на сітці."""

from itertools import combinations

import numpy as np
import pytest
from hypothesis import given
from hypothesis import strategies as st

from mathkit.core import chains as C


@given(
    st.dictionaries(
        st.sets(st.integers(0, 7), min_size=4, max_size=4).map(lambda s: tuple(sorted(s))),
        st.integers(-5, 5),
        max_size=8,
    )
)
def test_boundary_squared(chain):
    assert C.boundary(C.boundary(chain)) == {}


def test_torus_homology():
    """Тор із семи вершин: b₀ = 1, b₁ = 2, b₂ = 1; сфера — межа тетраедра: b₁ = 0."""
    triangles = sorted(
        {
            tuple(sorted(((i + a) % 7, (i + b) % 7, (i + c) % 7)))
            for i in range(7)
            for a, b, c in ((0, 1, 3), (0, 2, 3))
        }
    )
    edges = list(combinations(range(7), 2))
    assert len(triangles) == 14
    assert C.betti(range(7), edges, triangles) == (1, 2)
    assert 14 - np.linalg.matrix_rank(C.boundary_matrix(edges, triangles)) == 1
    assert C.betti(range(4), list(combinations(range(4), 2)), list(combinations(range(4), 3))) == (
        1,
        0,
    )


def test_cycle_betti():
    square = [(0, 1), (1, 2), (2, 3), (0, 3)]
    assert C.betti(range(4), square, []) == (1, 1)
    assert C.betti(range(4), [*square, (0, 2)], []) == (1, 2)
    assert C.betti(range(4), [*square, (0, 2)], [(0, 1, 2), (0, 2, 3)]) == (1, 0)


def _gauss(n=24):
    x, w = np.polynomial.legendre.leggauss(n)
    return (x + 1) / 2, w / 2


def test_stokes_on_a_simplex():
    """ω = f dt₂∧dt₃ на тетраедрі: ∫dω = ∫{f(τ, t) − f(0, t)}dt."""
    f = lambda a, b, c: np.sin(a + 2 * b) * np.exp(c * a)  # noqa: E731
    fa = lambda a, b, c: np.exp(c * a) * (np.cos(a + 2 * b) + c * np.sin(a + 2 * b))  # noqa: E731
    x, w = _gauss()
    volume = border = 0.0
    for p, wp in zip(x, w, strict=True):
        for q, wq in zip(x, w, strict=True):
            b, c, weight = p, (1 - p) * q, wp * wq * (1 - p)
            top = 1 - b - c
            volume += weight * top * (w * fa(top * x, b, c)).sum()
            border += weight * (f(top, b, c) - f(0, b, c))
    assert volume == pytest.approx(border, abs=1e-10)


def _over_prism(f, triangle, a, b):
    """∫ f dz₁∧dz₂ по межі Δ × [a, b]: працює лише бічна поверхня."""
    x, w = _gauss()
    total = 0
    for p, q in zip(triangle, [*triangle[1:], triangle[0]], strict=True):
        z1, z2 = p + (q - p) * x[:, None], a + (b - a) * x[None]
        total += (w[:, None] * w[None] * f(z1, z2)).sum() * (q - p) * (b - a)
    return total


def test_cauchy_poincare():
    triangle = [0j, 1 + 0.2j, 0.3 + 0.9j]
    area = 0.5 * (np.conj(triangle[1]) * triangle[2]).imag
    assert abs(_over_prism(lambda u, v: np.exp(u * v) + u**3 * v, triangle, 0.1j, 1 + 1j)) < 1e-12
    assert _over_prism(lambda u, v: np.conj(u) + 0 * v, triangle, 0, 1) == pytest.approx(2j * area)


def test_cycle_around_the_singularity():
    t = np.exp(2j * np.pi * np.arange(64) / 64)
    u, v = np.meshgrid(t, t)
    value = (np.exp(u + v) / (u * v) * (1j * u) * (1j * v)).mean() * (2 * np.pi) ** 2
    assert value == pytest.approx((2j * np.pi) ** 2)


def test_implicit_function():
    """w³ + zw + z² − 1 = 0 поблизу (0, 1): ∂w/∂z̄ = 0, дійсний якобіан дорівнює |f_w|²."""

    def solve(z):
        w = 1 + 0j
        for _ in range(60):
            w -= (w**3 + z * w + z * z - 1) / (3 * w * w + z)
        return w

    h, z = 1e-5, 0.1 + 0.05j
    dx, dy = (
        (solve(z + h) - solve(z - h)) / (2 * h),
        (solve(z + 1j * h) - solve(z - 1j * h)) / (2 * h),
    )
    assert abs(dx + 1j * dy) < 1e-9
    w = solve(z)
    d = 3 * w * w + z
    assert np.linalg.det([[d.real, -d.imag], [d.imag, d.real]]) == pytest.approx(abs(d) ** 2)


def test_task_wave():
    rng = np.random.default_rng(0)
    k = np.full(10, 1.7)
    value, error = C.wave_average(k, k, rng, 10)
    assert value == pytest.approx(np.exp(-k @ k / 2), rel=1e-12) and error < 1e-20
    x = np.linspace(-12, 12, 20001)
    w = np.exp(-(x**2) / 2 - x**4 / 8)
    exact = ((np.cos(1.7 * x) * w).sum() / w.sum()) ** 10
    assert exact == pytest.approx(1.14e-4, rel=5e-3)
    rough, good, far = (C.wave_average(k, s * k, rng, 20000, 0.5) for s in (0, 0.4, 0.7))
    assert rough[1] > 50 * exact and good[1] < 0.1 * exact < far[1]
    assert abs(good[0] - exact) < 5 * good[1]


def test_task_sensors():
    r = np.random.default_rng(5)
    g = np.stack(np.meshgrid(np.linspace(0, 1, 6), np.linspace(0, 1, 6)), axis=-1).reshape(-1, 2)
    g = np.clip(g + r.uniform(-0.025, 0.025, g.shape), 0, 1)
    g = g[np.hypot(*(g - 0.5).T) > 0.22]
    more = np.vstack([g, [[0.5, 0.38], [0.38, 0.6], [0.62, 0.6]]])
    assert C.betti(*C.network(g, 0.32)) == (1, 1)
    assert C.betti(*C.network(more, 0.32)) == (1, 0)


def test_task_step():
    p, v = np.array([1.0, 0.7]), np.array([0.6, 0.8])
    exact = C.complex_step(C.sample_function, p, v)
    a, b = np.exp(p[0]) * np.sin(p[1]), 1 + p[0] * p[1]
    gradient = np.array(
        [a / b - a * p[1] / b**2, np.exp(p[0]) * np.cos(p[1]) / b - a * p[0] / b**2]
    )
    assert exact == pytest.approx(gradient @ v, rel=1e-15)
    assert (
        min(abs(C.central(C.sample_function, p, v, 10.0**-k) - exact) for k in range(1, 15)) > 1e-14
    )
    assert (
        C.complex_step(np.abs, -1.0, 1.0, 1e-20) == 0
    )  # неголоморфна операція: справжня похідна −1


def test_task_grid():
    good, bad = C.monopoles(np.random.default_rng(0), 12, 200)
    assert good[-1] < 1e-12 and bad[-1] > 1
