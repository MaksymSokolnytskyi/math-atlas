"""Арнольд, §18: оречевлення, комплексифікація, спряження; визначник, слід, експонента; задачі."""

import cmath
import math

import numpy as np
import pytest
from hypothesis import given
from hypothesis import strategies as st
from scipy.linalg import expm

from mathkit.core import complexification as C

seeds = st.integers(0, 10_000)


def matrix(seed, n=3):
    rng = np.random.default_rng(seed)
    return rng.normal(size=(n, n)) + 1j * rng.normal(size=(n, n))


@given(seeds)
def test_realification_is_a_homomorphism(seed):
    a, b = matrix(seed), matrix(seed + 1)
    z = matrix(seed + 2)[0]
    assert np.allclose(C.realify(a @ b), C.realify(a) @ C.realify(b))
    assert np.allclose(C.realify(a + b), C.realify(a) + C.realify(b))
    assert np.allclose(C.realify(a) @ C.realify_vector(z), C.realify_vector(a @ z))


@given(seeds)
def test_determinant_trace_exponential(seed):
    a = matrix(seed)
    r = C.realify(a)
    assert np.linalg.det(r) == pytest.approx(abs(np.linalg.det(a)) ** 2)
    assert np.trace(r) == pytest.approx(2 * np.trace(a).real, abs=1e-9)
    assert np.allclose(expm(r), C.realify(expm(a)))
    assert np.allclose(expm(a.conj()), expm(a).conj())
    assert np.linalg.det(expm(a)) == pytest.approx(cmath.exp(np.trace(a)))


@given(seeds)
def test_spectrum_of_realification(seed):
    a = matrix(seed)
    w = np.linalg.eigvals(a)
    both = np.concatenate([w, w.conj()])
    got = np.linalg.eigvals(C.realify(a))
    assert max(np.abs(got - x).min() for x in both) < 1e-6
    assert max(np.abs(both - x).min() for x in got) < 1e-6


def test_structure():
    i = C.structure(3)
    s = np.diag([1, 1, 1, -1, -1, -1])
    assert np.allclose(i @ i, -np.eye(6))
    assert np.allclose(s @ s, np.eye(6))
    assert np.allclose(s @ i, -i @ s)


def test_complex_linearity_means_commuting_with_i():
    a = matrix(5)
    assert C.is_complex_linear(C.realify(a))
    m = np.random.default_rng(0).normal(size=(6, 6))
    assert not C.is_complex_linear(m)
    i = C.structure(3)
    assert C.is_complex_linear((m - i @ m @ i) / 2)


def test_conjugate_operator():
    # Ā z̄ = conj(Az); формула «Az = conj(Az)» зі сторінки 182 хибна
    a = matrix(7)
    z = matrix(8)[0]
    assert np.allclose(a.conj() @ z.conj(), (a @ z).conj())
    assert not np.allclose(a @ z, (a @ z).conj())


def test_no_odd_structure():
    # I² = −E на ℝⁿ при непарному n неможливо: det I² ≥ 0, а det(−E) = −1
    assert np.linalg.det(-np.eye(3)) == pytest.approx(-1)


@given(st.lists(st.floats(-3, 3), min_size=4, max_size=4))
def test_split(entries):
    m = np.reshape(entries, (2, 2))
    a, b = C.split(m)
    assert np.allclose(C.join(a, b), m)
    s = np.linalg.svd(m, compute_uv=False)
    assert s[0] == pytest.approx(abs(a) + abs(b), abs=1e-9)
    assert s[1] == pytest.approx(abs(abs(a) - abs(b)), abs=1e-9)
    assert np.linalg.det(m) == pytest.approx(abs(a) ** 2 - abs(b) ** 2, abs=1e-9)


def test_task_motor():
    t = np.linspace(0, 7, 100)
    assert np.allclose(C.coil_field(C.phase_currents(t)), 1.5 * np.exp(1j * t))
    assert np.allclose(C.coil_field(C.phase_currents(t, order=-1)), 1.5 * np.exp(-1j * t))
    one = np.cos(t).astype(complex)
    assert np.allclose(one, (np.exp(1j * t) + np.exp(-1j * t)) / 2)
    # обрив однієї фази: обертовий назад складник
    c = C.phase_currents(t)
    c[0] = c[0] * 0
    broken = C.coil_field(c)
    assert np.allclose(broken, np.exp(1j * t) - 0.5 * np.exp(-1j * t))
    # потужність, яку дають три фази разом, стала
    assert np.allclose(sum(x**2 for x in C.phase_currents(t)), 1.5)


def test_task_lens():
    a, b = C.lens(0.1, 0.05 * cmath.exp(2j * math.radians(30)))
    inverse = np.linalg.inv(C.join(a, b))
    e = C.ellipticity(inverse)
    assert abs(e) == pytest.approx(0.05 / 0.9)
    assert cmath.phase(e) == pytest.approx(math.radians(60))
    assert np.linalg.det(inverse) == pytest.approx(1 / (0.81 - 0.0025))
    # власна еліптичність випадкова: усереднення лишає зсув
    rng = np.random.default_rng(1)
    n = 40000
    own = 0.25 * np.exp(2j * np.pi * rng.random(n))
    total = 0
    for o in own:
        shape = C.join(1, o)  # коло → еліпс з (a−b)/(a+b) = |o|
        total += C.ellipticity(np.linalg.inv(C.join(1, -0.02)) @ shape)
    assert total / n == pytest.approx(0.02, abs=0.004)
    assert (0.25 / math.sqrt(2) / 0.002) ** 2 == pytest.approx(7812, abs=1)


def test_task_complex_step():
    def f(x):
        return np.exp(x) / (np.cos(x) ** 3 + np.sin(x) ** 3) ** 0.5

    x = 0.7
    c, s = math.cos(x), math.sin(x)
    g = c**3 + s**3
    exact = math.exp(x) * g**-0.5 * (1 - 1.5 * (s * s * c - c * c * s) / g)
    assert C.complex_step(f, x) == pytest.approx(exact, rel=1e-15)
    best = min(abs((f(x + h) - f(x)) / h - exact) for h in 10.0 ** np.arange(-15, 0))
    assert best > 1e-9
    assert abs(f(complex(x, 1e-3)).imag / 1e-3 - exact) < 1e-5 * abs(exact)
    # модуль ламає спосіб: він не комплексно-лінійний
    assert abs(complex(-2, 1e-20)) == 2


def test_task_image():
    a, b = C.receiver(1.0, 0.0)
    assert (a, b) == (1, 0)
    g, d = 1.05, math.radians(3)
    assert C.image_rejection(g, d) == pytest.approx(29.0, abs=0.2)
    a, b = C.receiver(g, d)
    t = np.linspace(0, 1, 50)
    z = np.exp(2j * np.pi * 5 * t)
    # канали: I = Re z, Q = g·Im(z e^{−id})
    y = z.real + 1j * g * (z * np.exp(-1j * d)).imag
    assert np.allclose(y, a * z + b * z.conj())
    # виправлення в цифрі: лінійна комбінація y та ȳ
    fixed = (a.conjugate() * y - b * y.conj()) / (abs(a) ** 2 - abs(b) ** 2)
    assert np.allclose(fixed, z)
