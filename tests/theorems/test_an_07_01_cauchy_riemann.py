"""Гл. VII §1 Шварца (с. 325–332): умови Коші — Рімана, ∂/∂z̄, гармонічні функції; задачі нотатки."""

import cmath
import math

import numpy as np
import pytest
from hypothesis import given, settings
from hypothesis import strategies as st

from mathkit.core import complex_diff as C

RNG = np.random.default_rng(701)
Z = RNG.normal(size=40) + 1j * RNG.normal(size=40)
small = st.floats(-3, 3, allow_nan=False)


def matrix(alpha, beta):
    return np.array(
        [[(alpha + beta).real, -(alpha - beta).imag], [(alpha + beta).imag, (alpha - beta).real]]
    )


# ── Теорема 1 і наслідки ────────────────────────────────────────────────────────────────────


@given(small, small, small, small)
def test_thm1_split(a, b, c, d):
    m = np.array([[a, b], [c, d]])
    alpha, beta = C.split(m)
    assert np.allclose(matrix(alpha, beta), m)
    # L(iX) = iL(X) ⇔ β = 0
    j = np.array([[0, -1], [1, 0]])
    assert math.isclose(np.linalg.norm(m @ j - j @ m), 2 * math.sqrt(2) * abs(beta), abs_tol=1e-9)


@given(small, small, small, small)
def test_ellipse_axes(a, b, c, d):
    m = np.array([[a, b], [c, d]])
    alpha, beta = C.split(m)
    top, low = np.linalg.svd(m, compute_uv=False)
    assert math.isclose(top, abs(alpha) + abs(beta), abs_tol=1e-9)
    assert math.isclose(low, abs(abs(alpha) - abs(beta)), abs_tol=1e-9)
    assert math.isclose(np.linalg.det(m), abs(alpha) ** 2 - abs(beta) ** 2, abs_tol=1e-9)


def test_cor6_dbar():
    for f, df in ((np.exp, np.exp), (lambda z: z**3, lambda z: 3 * z**2), (np.sin, np.cos)):
        d, dbar = C.wirtinger(f, Z)
        assert np.allclose(d, df(Z), rtol=1e-6)
        assert np.allclose(dbar, 0, atol=1e-6 * abs(d).max())
    d, dbar = C.wirtinger(lambda z: z * np.conj(z), Z)
    assert np.allclose(d, np.conj(Z), atol=1e-8)
    assert np.allclose(dbar, Z, atol=1e-8)


def test_counterexample_cauchy_riemann_at_a_point():
    # умови Коші — Рімана в нулі є, а ℝ-диференційовності (отже, й ℂ-) немає
    f = lambda z: 0 if z == 0 else z**5 / abs(z) ** 4  # noqa: E731
    h = 1e-6
    fx, fy = f(h) / h, f(1j * h) / h
    assert fy == pytest.approx(1j * fx)
    assert f(h * cmath.exp(0.25j * math.pi)) / (h * cmath.exp(0.25j * math.pi)) == pytest.approx(-1)


def test_counterexample_square_modulus():
    # |z|² ℂ-диференційовна лише в нулі
    dbar = C.wirtinger(lambda z: abs(z) ** 2 + 0j, np.array([0, 1, 1j]))[1]
    assert abs(dbar[0]) < 1e-9
    assert abs(dbar[1:]).min() > 0.9


# ── Теореми 2–4 ─────────────────────────────────────────────────────────────────────────────


def test_thm2_exterior_derivative():
    # ω = f dz̄: dω = ∂f/∂z dz∧dz̄, а dz∧dz̄ = −2i dx∧dy
    f = lambda z: z**2 * np.conj(z) + np.exp(z)  # noqa: E731
    h = 1e-5
    fx = (f(Z + h) - f(Z - h)) / (2 * h)
    fy = (f(Z + 1j * h) - f(Z - 1j * h)) / (2 * h)
    # ω = f dx − i f dy ⇒ коефіцієнт dx∧dy: ∂(−if)/∂x − ∂f/∂y
    assert np.allclose(-1j * fx - fy, -2j * C.wirtinger(f, Z)[0], rtol=1e-6)


def test_thm3_harmonic():
    for f in (np.exp, lambda z: z**4 - 2 * z, np.cos):
        assert np.allclose(C.laplacian(f, Z), 0, atol=1e-3 * abs(f(Z)).max())
    g = lambda z: abs(z) ** 2  # noqa: E731
    assert np.allclose(C.laplacian(g, Z), 4, atol=1e-6)


def test_thm4_conjugate():
    p = lambda z: (np.exp(z) + z**3).real  # noqa: E731
    path = np.linspace(0, 1, 4001) * (1.2 - 0.7j)
    q = C.conjugate_harmonic(p, path)
    assert q[-1] == pytest.approx((np.exp(path[-1]) + path[-1] ** 3).imag, abs=1e-6)


def test_thm4_needs_simply_connected():
    circle = 0.7 * np.exp(1j * np.linspace(0, 2 * np.pi, 4001))
    q = C.conjugate_harmonic(lambda z: np.log(abs(z)), circle)
    assert q[-1] == pytest.approx(2 * math.pi, abs=1e-4)
    # а для Re(1/z) дірка не заважає
    assert C.conjugate_harmonic(lambda z: (1 / z).real, circle)[-1] == pytest.approx(0, abs=1e-6)


def test_thm4_fails_in_two_variables():
    # P = |z₁|² − |z₂|² гармонічна, але ∂²P/∂z₁∂z̄₁ = 1 ≠ 0, а для Re f воно нуль
    p = lambda z, w: abs(z) ** 2 - abs(w) ** 2  # noqa: E731
    first = C.laplacian(lambda z: p(z, 0.3), 0.2 + 0.1j)
    second = C.laplacian(lambda w: p(0.2, w), 0.4 - 0.2j)
    assert first == pytest.approx(4, abs=1e-6)
    assert first + second == pytest.approx(0, abs=1e-6)


# ── Задачі ──────────────────────────────────────────────────────────────────────────────────


@settings(max_examples=15, deadline=None)
@given(st.floats(-0.2, -0.03), st.floats(0, 0.2), st.floats(0, 0.2))
def test_task_wing(x, y, attack):
    w = C.Wing(complex(x, y), attack)
    f = w.force(60_000)
    lift = f * cmath.exp(-1j * attack)  # поперек потоку
    assert lift.real == pytest.approx(0, abs=2e-3)
    assert lift.imag == pytest.approx(w.circulation, rel=2e-3, abs=2e-3)
    # швидкість біля гострої кромки скінченна; профіль — лінія течії
    assert abs(w.velocity(np.array([1 + 1e-5 * cmath.exp(1j * w.beta)]))[0]) < 2
    edge = w.c + w.r * np.exp(1j * np.linspace(0.01, 6.2, 200))
    assert np.ptp(w.potential(edge).imag) < 1e-9


def test_task_wing_upper_particles_win():
    from scipy.optimize import brentq

    w = C.Wing(attack=0.16)
    wall = w.potential(np.array([w.c + 1j * w.r])).imag[0]  # значення функції течії на профілі
    split = brentq(
        lambda y: w.potential(w.to_circle(np.array([-4.6 + 1j * y]))).imag[0] - wall, -2.5, 0
    )
    s = w.to_circle(-4.6 + 1j * (split + np.array([-0.1, 0.1])))
    for _ in range(200):
        s = w.drift(s, 0.035)
    z = s + 1 / s
    assert z[1].real - z[0].real > 1  # верхня частинка випереджає сусідню нижню


def test_task_landau():
    for f in (lambda z: z**4 - z + 1, np.exp):
        assert np.allclose(C.lowering(f, Z / 2), 0, atol=1e-7)
    assert abs(C.lowering(np.conj, 0.3 + 0.2j)) > 0.5
    r = np.linspace(0, 30, 60001)
    for m in (0, 3, 10):
        d = C.landau_density(m, r)
        assert np.trapezoid(d * 2 * np.pi * r, r) == pytest.approx(1, abs=1e-6)
        assert r[d.argmax()] == pytest.approx(math.sqrt(2 * m), abs=1e-3)
    plateau = sum(C.landau_density(m, np.linspace(0, 6, 50)) for m in range(60))
    assert np.allclose(plateau, 1 / (2 * math.pi), rtol=1e-6)
    # поле 10 Т: станів на квадратний сантиметр
    assert 1.602e-19 * 10 / 6.626e-34 / 1e4 == pytest.approx(2.42e11, rel=0.01)


def test_task_landau_lattice():
    """Незалежна перевірка: нижні рівні гамільтоніана на сітці з фазами Пайєрлса."""
    from scipy.sparse import coo_matrix
    from scipy.sparse.linalg import eigsh

    n, size = 60, 12.0
    h = size / n
    idx = np.arange(n * n).reshape(n, n)
    y = (np.arange(n) - (n - 1) / 2) * h
    right = np.exp(1j * h * np.repeat(y[:, None], n - 1, 1))  # A = (−y, 0)
    rows = [idx[:, 1:].ravel(), idx[1:].ravel()]
    cols = [idx[:, :-1].ravel(), idx[:-1].ravel()]
    vals = [right.ravel(), np.ones(n * (n - 1), complex)]
    hop = coo_matrix(
        (np.concatenate(vals), (np.concatenate(rows), np.concatenate(cols))), shape=(n * n, n * n)
    )
    ham = (4 * coo_matrix((np.ones(n * n), (idx.ravel(), idx.ravel()))) - hop - hop.conj().T) / (
        2 * h * h
    )
    low = np.sort(eigsh(ham.tocsc(), k=12, sigma=0, return_eigenvectors=False))
    assert np.allclose(low[:6], 0.5, atol=0.02)  # вироджений рівень ½ħω


def test_task_maps():
    lat = np.radians(np.linspace(-80, 80, 33))
    h = 1e-5
    assert np.allclose(
        (C.mercator(lat + h) - C.mercator(lat - h)) / (2 * h), 1 / np.cos(lat), rtol=1e-6
    )
    assert np.allclose(C.mercator(lat), np.arcsinh(np.tan(lat)), atol=1e-12)
    for t in (0.2, 0.9, 1.3):
        assert C.tissot("mercator", t)[2] == pytest.approx(0, abs=1e-12)
        assert C.tissot("plate", t)[2] == pytest.approx(math.tan(t / 2) ** 2)
        k, h, _ = C.tissot("equal_area", t)
        assert k * h == pytest.approx(1)
    assert math.degrees(2 * math.atan(math.exp(math.pi)) - math.pi / 2) == pytest.approx(
        85.0511, abs=1e-4
    )
    assert 1 / math.cos(math.radians(50.45)) == pytest.approx(1.57, abs=0.01)


def test_task_retrieval():
    rng = np.random.default_rng(1)
    y, x = np.mgrid[-1:1:16j, -1:1:16j]
    obj = np.exp(-2 * (x**2 + y**2)) * np.exp(3j * x * y)
    masks = C.coded_masks(rng, 8, obj.shape)
    shots = C.intensities(obj, masks)
    z = rng.normal(size=obj.shape) + 1j * rng.normal(size=obj.shape)
    # ∂L/∂z̄ — напрям найшвидшого зростання: dL = 2 Re⟨∂L/∂z̄, dz⟩
    _, g = C.retrieval_gradient(z, masks, shots)
    dz = rng.normal(size=obj.shape) + 1j * rng.normal(size=obj.shape)
    h = 1e-6
    up, down = (C.retrieval_gradient(z + s * h * dz, masks, shots)[0] for s in (1, -1))
    assert (up - down) / (2 * h) == pytest.approx(2 * np.vdot(g, dz).real, rel=1e-5)
    path = C.wirtinger_flow(masks, shots, 500, rng)
    err = [np.linalg.norm(C.align(path[k], obj) - obj) / np.linalg.norm(obj) for k in (0, 500)]
    assert err[1] < 1e-3 < err[0]
