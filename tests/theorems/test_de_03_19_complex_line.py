"""Арнольд, §19: ż = λz, логарифмічна спіраль, фокус і центр, загальний розв'язок у ℂⁿ; задачі."""

import cmath
import math

import numpy as np
import pytest
from hypothesis import assume, given
from hypothesis import strategies as st
from scipy.linalg import expm

from mathkit.core import complex_line as K

small = st.floats(-2, 2)


@given(small, small, small, small)
def test_group_and_equation(a, w, x, y):
    r, z = complex(a, w), complex(x, y)
    assert K.flow(r, K.flow(r, z, 0.7), 0.4) == pytest.approx(K.flow(r, z, 1.1), abs=1e-9)
    h = 1e-5
    slope = (K.flow(r, z, 0.5 + h) - K.flow(r, z, 0.5 - h)) / (2 * h)
    assert slope == pytest.approx(r * K.flow(r, z, 0.5), abs=1e-6)
    # те саме — оречевлена система x' = ax − wy, y' = wx + ay
    m = expm(0.5 * np.array([[a, -w], [w, a]])) @ [x, y]
    assert complex(*m) == pytest.approx(complex(K.flow(r, z, 0.5)), abs=1e-9)


@given(st.floats(-1, 1), st.floats(0.2, 3))
def test_logarithmic_spiral(a, w):
    assume(abs(a) > 0.01)
    t = np.linspace(0, 5, 200)
    z = K.flow(complex(a, w), 1, t)
    angle = np.unwrap(np.angle(z))
    assert np.allclose(np.abs(z), np.exp(a / w * angle))


def test_kinds():
    assert K.kind(-1 + 2j) == "стійкий фокус"
    assert K.kind(1 - 2j) == "нестійкий фокус"
    assert K.kind(3j) == "центр"
    assert K.kind(-1) == "стійкий вузол"


def test_general_solution():
    rng = np.random.default_rng(2)
    a = rng.normal(size=(4, 4)) + 1j * rng.normal(size=(4, 4))
    z = rng.normal(size=4) + 1j * rng.normal(size=4)
    t = np.linspace(0, 1.5, 4)
    assert np.allclose(K.complex_solve(a, z, t), np.stack([expm(s * a) @ z for s in t], -1))


def test_real_part_is_a_damped_wave():
    # Re(z₀e^{λt}) = re^{αt} cos(φ + ωt); відстань між нулями — π/ω
    t = np.linspace(0, 30, 300001)
    x = K.flow(-0.1 + 2j, 1.5 * cmath.exp(0.4j), t).real
    zeros = t[:-1][np.sign(x[:-1]) != np.sign(x[1:])]
    assert np.allclose(np.diff(zeros), math.pi / 2, atol=3e-4)


def test_task_aurora():
    q, m = K.ELECTRON
    w = K.gyration(q, m, 5e-5)
    assert w / (2 * math.pi) == pytest.approx(1.4e6, rel=0.01)
    v = math.sqrt(2 * 5e3 * q / m)
    assert v / w == pytest.approx(4.77, abs=0.01)
    d = K.drift(0.05, 5e-5)
    assert abs(d) == pytest.approx(1000)
    assert cmath.phase(d) == pytest.approx(-math.pi / 2)
    # траєкторія справді задовольняє рівняння й зсувається на v_d за оберт
    t = np.linspace(0, 2 * math.pi / 3, 5)
    z = K.orbit(0.4, 1.0, 3.0, 0.5 + 0.2j, t)
    assert z[-1] == pytest.approx(K.drift(0.4, 1.0, 0, 3.0) * t[-1])
    # дрейф не залежить від знака заряду
    assert K.drift(0.05, 5e-5, 0, -7.0) == pytest.approx(d)
    slow = K.drift(0.05, 5e-5, 1.0, 1.0)
    assert cmath.phase(slow) == pytest.approx(-math.pi / 4)


def test_task_ekman():
    f, nu, tau = 1.03e-4, 0.05, 0.1
    depth = math.sqrt(2 * nu / f)
    assert depth == pytest.approx(31.2, abs=0.1)
    z = np.linspace(-400, 0, 400001)
    w = K.ekman(tau, nu, f, z)
    assert math.degrees(cmath.phase(w[-1])) == pytest.approx(-45)
    assert abs(w[-1]) == pytest.approx(0.043, abs=0.001)
    total = np.trapezoid(w, z)
    assert total == pytest.approx(-1j * tau / 1025 / f, rel=1e-3)
    assert abs(total) == pytest.approx(0.947, abs=0.002)
    second = np.gradient(np.gradient(w, z), z)
    assert np.allclose(nu * second[10:-10], 1j * f * w[10:-10], atol=1e-8)
    down = K.ekman(tau, nu, f, np.array([-math.pi * depth]))[0]
    assert abs(down / w[-1]) == pytest.approx(math.exp(-math.pi))


def test_task_tower():
    r = K.rate_from_peaks(12, 6.4, 10, 68)
    assert r.real == pytest.approx(-0.00924, abs=1e-5)
    assert r.imag == pytest.approx(0.924, abs=1e-3)
    assert -r.real / abs(r) == pytest.approx(0.010, abs=1e-4)
    assert math.log(2) / -r.real == pytest.approx(75, abs=0.1)
    # демпфер: частка критичного тертя 4 %
    assert math.log(2) / (0.04 * abs(r)) == pytest.approx(18.8, abs=0.1)
    assert abs(abs(r) - r.imag) / r.imag < 1e-4


def test_task_memory():
    pole = math.exp(-1 / 336) * cmath.exp(2j * math.pi / 24)
    assert abs(pole) == pytest.approx(0.99703, abs=1e-5)
    day, near = K.resonance(pole, np.array([24.0, 23.0]))
    assert day == pytest.approx(336.5, abs=0.5)
    assert near == pytest.approx(85, abs=0.5)
    n = np.arange(24 * 60)
    x = K.recall(pole, np.exp(2j * np.pi * n / 24))
    assert abs(x[-1]) == pytest.approx(day * (1 - abs(pole) ** len(n)), rel=1e-6)
    # фаза стану показує годину піку
    load = 100 + 30 * np.cos(2 * np.pi * (n - 15) / 24)
    x = K.recall(pole, load - load.mean())
    last = n[-1]
    hour = (last - cmath.phase(x[-1]) * 24 / (2 * math.pi)) % 24
    assert hour == pytest.approx(15, abs=0.1)
