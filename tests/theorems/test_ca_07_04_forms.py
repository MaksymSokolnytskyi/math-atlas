"""Шабат, ч. 2, §4: співвідношення сусідства, орієнтація, шапочки й розбиття одиниці, бістепінь, інтеграл по остову;
мінімальні поверхні, рівні в ямі, склеювання моделей, корені випадкових многочленів."""

from math import comb

import numpy as np
import pytest
from hypothesis import given, settings
from hypothesis import strategies as st

from mathkit.core import complex_forms as F

part = st.floats(-2, 2)


# ── П. 9 ────────────────────────────────────────────────────────────────────────────────────


@given(st.lists(part, min_size=8, max_size=8))
def test_complex_manifolds_are_oriented(c):
    """Якобіан голоморфного відображення дорівнює |det|² ≥ 0."""
    m = np.array(c[:4]).reshape(2, 2) + 1j * np.array(c[4:]).reshape(2, 2)
    assert np.linalg.det(F.real_jacobian(m)) == pytest.approx(abs(np.linalg.det(m)) ** 2, abs=1e-9)


@given(part, part, part, part)
def test_projective_charts(a, b, c, d):
    """Карти P²: перехід ω₂/ω₁, ω₃/ω₁ → ω₁/ω₂, ω₃/ω₂ узгоджений з однорідними координатами."""
    w = np.array([1.3, a + 1j * b, c + 1j * d])
    if abs(w[1]) > 0.1:
        z = w[1:] / w[0]
        assert np.allclose(np.array([1, z[1]]) / z[0], w[[0, 2]] / w[1])


# ── П. 10 ───────────────────────────────────────────────────────────────────────────────────


@given(part, part, part, part)
def test_split_types(a, b, x, y):
    p, q = F.split_types(a, b)
    z = x + 1j * y
    assert p * z + q * z.conjugate() == pytest.approx(a * x + b * y, abs=1e-12)
    assert q == pytest.approx(np.conj(p))  # дійсна форма


@given(st.lists(part, min_size=6, max_size=6), st.lists(part, min_size=6, max_size=6))
def test_wedge_changes_by_minors(a, j):
    """(8): коефіцієнти добутку двох 1-форм від трьох змінних при заміні множаться на мінори якобіана."""
    first, second = np.array(a[:3]), np.array(a[3:])
    jac = np.array(j).reshape(3, 2)
    new = np.linalg.det(np.array([first @ jac, second @ jac]))
    old = sum(
        (first[m] * second[n] - first[n] * second[m]) * np.linalg.det(jac[[m, n]])
        for m in range(3)
        for n in range(m + 1, 3)
    )
    assert new == pytest.approx(old, abs=1e-9)


# ── П. 11 ───────────────────────────────────────────────────────────────────────────────────


def test_cap():
    x = np.linspace(-2, 2, 4001)
    y = F.cap(x, 0.5, 1.5)
    assert (
        (y[np.abs(x) <= 0.5] == 1).all()
        and (y[np.abs(x) >= 1.5] == 0).all()
        and y.min() >= 0
        and y.max() <= 1
    )
    for order in (1, 2, 3):  # похідні неперервні й нульові на краях
        d = y
        for _ in range(order):
            d = np.gradient(d, x)
        assert abs(d[np.abs(np.abs(x) - 1.5) < 5e-3]).max() < 1e-3


@given(st.integers(2, 9), st.floats(0.55, 0.95))
def test_partition_of_unity(n, share):
    centres = (np.arange(n) + 0.5) / n
    x = np.linspace(0, 1, 500)
    e = F.partition(x, centres, 0.5 / n * share, 0.5 / n * (2 - share))
    assert np.allclose(e.sum(0), 1) and e.min() >= 0
    for row, c in zip(e, centres, strict=True):
        assert (row[np.abs(x - c) >= 0.5 / n * (2 - share)] == 0).all()


def test_integral_does_not_depend_on_the_partition():
    """Теорема 3: довжина кола як сума по картах, для двох різних розбиттів."""
    t = np.linspace(0, 1, 20001)
    f = np.exp(np.sin(2 * np.pi * t))
    whole = np.trapezoid(f, t)
    for n, inner in ((3, 0.1), (7, 0.05)):
        e = F.partition(t, (np.arange(n) + 0.5) / n, inner, 1 / n - inner)
        assert sum(np.trapezoid(row * f, t) for row in e) == pytest.approx(whole, abs=1e-12)


def test_skeleton_integral_is_iterated():
    """(9): форма f dz₁∧dz₂ на торі."""
    t = 2 * np.pi * np.arange(64) / 64
    a, b = np.meshgrid(np.exp(1j * t), np.exp(1j * t), indexing="ij")
    value = (
        np.sum(np.exp(a * b) / ((a - 0.2) * (b - 0.3j)) * (1j * a) * (1j * b))
        * (2 * np.pi / 64) ** 2
    )
    assert value / (2j * np.pi) ** 2 == pytest.approx(np.exp(0.2 * 0.3j), abs=1e-12)


# ── Задачі ──────────────────────────────────────────────────────────────────────────────────


@settings(max_examples=40)
@given(st.floats(-1.2, 1.2), st.floats(-3, 3), st.floats(0, 1.57))
def test_task_film(u, v, angle):
    surface = lambda a, b: F.film(a + 1j * b, angle)  # noqa: E731
    assert np.allclose(
        F.first_form(surface, u, v), [np.cosh(u) ** 2, 0, np.cosh(u) ** 2], atol=1e-6
    )
    assert abs(F.mean_curvature(surface, u, v)) < 1e-4


def test_film_ends():
    u, v = 0.7, 1.1
    assert np.allclose(F.film(u + 1j * v), [np.cosh(u) * np.cos(v), np.cosh(u) * np.sin(v), u])
    assert np.allclose(
        F.film(u + 1j * v, np.pi / 2), [np.sinh(u) * np.sin(v), -np.sinh(u) * np.cos(v), v]
    )


def test_task_levels():
    potential = lambda t: F.well(t, 3.5)  # noqa: E731
    exact = [-((3.5 - n) ** 2) for n in range(4)]
    for energy, below in ((-13.0, 0), (-10.0, 1), (-4.0, 2), (-1.0, 3), (-0.1, 4)):
        assert F.log_derivative(potential, energy)[3] == below == sum(e < energy for e in exact)
    assert F.level(potential, 1, -13.0, -0.01, steps=30) == pytest.approx(-6.25, abs=1e-4)
    assert (
        np.abs(F.log_derivative(potential, -1.0)[2]).max() <= 1
    )  # у своїй карті значення завжди обмежене


def test_levels_of_a_matrix():
    """Дискретна версія: від'ємних q_i = a_i − E − b²/q_{i−1} стільки, скільки власних значень нижче E."""
    rng = np.random.default_rng(0)
    a, b = rng.normal(size=60), rng.normal(size=59)
    eig = np.linalg.eigvalsh(np.diag(a) + np.diag(b, 1) + np.diag(b, -1))
    for energy in (-2.0, -0.5, 0.1, 1.3):
        q, count = a[0] - energy, 0
        for k in range(60):
            if k:
                q = a[k] - energy - b[k - 1] ** 2 / q
            count += q < 0
        assert count == (eig < energy).sum()


def test_task_glue():
    x = np.linspace(0, 1, 8001)
    centres = (np.arange(10) + 0.5) / 10
    fits = F.local_fits(F.front, centres, 0.07, 5)
    y = F.glue(x, fits, centres, 0.03, 0.07)
    far = np.abs(x - 0.4) > 0.12
    s = 0.5 + 0.5 * np.cos(np.pi * (np.arange(400) + 0.5) / 400)
    whole = np.polynomial.chebyshev.Chebyshev.fit(s, F.front(s), 59, domain=(0, 1))(x)
    assert np.abs(y - F.front(x))[far].max() < 2e-4 and np.abs(whole - F.front(x))[far].max() > 1e-2
    local = max(
        np.abs(p(x) - F.front(x))[np.abs(x - c) <= 0.07].max()
        for p, c in zip(fits, centres, strict=True)
    )
    assert np.abs(y - F.front(x)).max() <= local + 1e-12


def test_seam_spoils_derivatives():
    """Похідна склейки містить e_i'·(u_i − u): вузький шов множить похибку на 1/ширину."""
    x = np.linspace(0, 1, 40001)
    worst = []
    for width in (0.08, 0.01):
        e = F.partition(x, [0.25, 0.75], 0.25 - width / 2, 0.25 + width / 2)
        y = 1e-3 * e[0] - 1e-3 * e[1]  # дві моделі нуля з похибками ±10⁻³
        assert np.abs(y).max() <= 1e-3 + 1e-15
        worst.append(np.abs(np.gradient(y, x)).max())
    assert worst[1] / worst[0] == pytest.approx(8, rel=0.02) and worst[1] > 0.3


def test_task_roots():
    n = 30
    flat, sphere = np.ones(n + 1), np.array([comb(n, k) for k in range(n + 1)], dtype=float)
    r = np.array([0.5, 0.9, 1.0, 1.1])
    assert np.allclose(F.expected_inside(sphere, r), n * r**2 / (1 + r**2))
    assert F.expected_inside(flat, 1.0)[0] == pytest.approx(n / 2)
    rng = np.random.default_rng(0)
    for w in (flat, sphere):
        z = np.abs(F.random_roots(w, rng, 300))
        assert np.allclose([(z < q).sum() / 300 for q in r], F.expected_inside(w, r), atol=0.35)
    ring = lambda w: (F.expected_inside(w, 1.1) - F.expected_inside(w, 0.9))[0] / n  # noqa: E731
    assert ring(flat) == pytest.approx(0.70, abs=0.005) and ring(sphere) == pytest.approx(
        0.10, abs=0.001
    )


def test_roots_are_uniform_on_the_sphere():
    n = 30
    z = F.random_roots(
        np.array([comb(n, k) for k in range(n + 1)], dtype=float), np.random.default_rng(1), 200
    )
    p = F.to_sphere(z)
    assert np.allclose((p**2).sum(0), 1) and np.abs(p.mean(1)).max() < 0.03
    assert np.allclose(np.cov(p), np.eye(3) / 3, atol=0.03)
