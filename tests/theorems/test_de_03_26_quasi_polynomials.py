"""Арнольд, §26: простір розв'язків, зсуви, резонанс, комплексні амплітуди, слабка нелінійність; задачі."""

import math

import numpy as np
import pytest
from hypothesis import given, settings
from hypothesis import strategies as st

from mathkit.core import quasi_polynomials as Q
from mathkit.core.trajectories import trajectory

T = np.linspace(0, 3, 9)


def _apply(coeffs, lam, q, nu, t):
    """a(D)[tᵛe^{λt}q] через Тейлорові коефіцієнти a у точці λ."""
    c = Q.taylor_at(coeffs, lam)
    full = np.polynomial.Polynomial(np.concatenate([np.zeros(nu), q]))
    total = sum(cj * (full.deriv(j) if j else full) for j, cj in enumerate(c))
    return np.exp(lam * t) * total(t)


@settings(max_examples=60)
@given(
    st.lists(st.sampled_from([0, 1, -1, 2]), min_size=1, max_size=4),
    st.sampled_from([0, 1, -1, 2, 1j]),
    st.lists(st.integers(-3, 3), min_size=1, max_size=3),
)
def test_particular_solution(roots, lam, p):
    # леми 1–2 і зауваження 1: множник tᵛ, ν — кратність
    a = np.poly(roots)
    nu, q = Q.particular(a, lam, p)
    assert nu == roots.count(lam)
    want = np.exp(lam * T) * np.polynomial.polynomial.polyval(T, p)
    assert np.allclose(_apply(a, lam, q, nu, T), want, atol=1e-7)


def test_thirteen_equations():
    # задача 1, с. 239: степінь множника t у відповіді
    i = 1j
    plus, minus = [1, 0, 1], [1, 0, -1]
    cases = [
        (plus, 0, 0), (minus, 0, 0), (plus, 2, 0), (minus, 2, 0), (plus, -1, 0), (minus, -1, 1),
        (plus, i, 1), (minus, i, 0), (plus, 1 + i, 0), (minus, 1 + i, 0),
        ([1, 2 * i, 0], 1 + i, 0), ([1, 0, 0, 0, 4], 1 + i, 1), ([1, 0, 0, 0, 4], 1 - i, 1),
        ([1, 0, 2 * i], 1 - i, 1), ([1, 0, 2 * i], 1 + i, 0), ([1, 0, -2 * i], 1 + i, 1), ([1, 0, -2 * i], 1 - i, 0),
    ]  # fmt: skip
    for a, lam, nu in cases:
        assert Q.particular(a, lam, [1.0])[0] == nu


def test_shift_invariant_spaces():
    t, s = np.linspace(-1, 1, 60), np.linspace(-1, 1, 12)
    assert Q.shift_dimension(np.exp, t, s) == 1
    assert Q.shift_dimension(lambda u: np.exp(u) * u**2, t, s) == 3
    assert Q.shift_dimension(np.cos, t, s) == 2
    assert Q.shift_dimension(lambda u: u * np.sin(u), t, s) == 4
    # для e^{−t²} розмірність росте, хоч скільки зсувів узяти
    assert Q.shift_dimension(lambda u: np.exp(-(u**2)), t, s) >= 9


def test_limit_of_the_plane():
    t = np.linspace(0, 1, 50)
    gaps = [
        np.abs((np.exp((1 + h) * t) - np.exp(t)) / h - t * np.exp(t)).max() for h in (0.1, 0.01)
    ]
    assert gaps[1] < gaps[0] / 9
    assert gaps[1] < 0.02


@given(st.floats(0.2, 3), st.floats(0.05, 1.5))
def test_complex_amplitude(nu, k):
    c = complex(Q.amplitude(nu, 1, k))
    t = np.linspace(0, 5, 7)
    x = c * np.exp(1j * nu * t)
    left = (-(nu**2) + 1j * k * nu + 1) * x
    assert np.allclose(left, np.exp(1j * nu * t))
    assert -math.pi < np.angle(c) < 0  # завжди відстає


def test_height_of_the_resonance():
    nu = np.linspace(0.9, 1.1, 20001)
    for k in (0.1, 0.05, 0.025):
        r = np.abs(Q.amplitude(nu, 1, k)).max()
        assert r == pytest.approx(1 / (k * math.sqrt(1 - k**2 / 4)), rel=1e-6)


def test_beats_and_growth():
    t = np.linspace(0, 60, 2000)
    assert np.allclose(Q.from_rest(t, 1.0), t / 2 * np.sin(t))
    nu = 0.9
    want = (np.cos(nu * t) - np.cos(t)) / (1 - nu**2)
    assert np.allclose(Q.from_rest(t, nu), want)
    assert np.abs(Q.from_rest(t, nu)).max() <= 2 / (1 - nu**2)


def test_recurrence_with_right_side():
    # задача 2, с. 244: 0, 2, 7, 18, 41, 88
    x = [0]
    for n in range(2, 7):
        x.append(2 * x[-1] + n)
    assert x == [0, 2, 7, 18, 41, 88]
    assert x == [3 * 2 ** (n - 1) - n - 2 for n in range(1, 7)]


def test_period_of_the_pendulum():
    for a in (0.1, 0.2, 0.4):
        rest = Q.pendulum_period(a) / (2 * math.pi) - 1 - a**2 / 16
        assert abs(rest) < a**4 / 150  # наступний член 11A⁴/3072
    assert Q.pendulum_period(math.radians(30)) / (2 * math.pi) == pytest.approx(1.0174, abs=1e-4)
    t = np.linspace(0, 6, 61)
    miss = []
    for a in (0.3, 0.6):
        p = trajectory(lambda s: np.stack([s[1], -np.sin(s[0])]), [a, 0.0], t, 20)
        miss.append(np.abs(p[0] - Q.pendulum_cubic(a, t)).max())
    assert miss[0] < 2e-4
    assert miss[1] / miss[0] == pytest.approx(2**5, rel=0.15)  # похибка порядку A⁵


def test_period_of_a_weakly_nonlinear_oscillator():
    w, a2, a3 = 1.0, 0.7, 0.4
    for amp in (0.04, 0.08):
        t = np.linspace(0, 8, 8001)
        p = trajectory(
            lambda s: np.stack([s[1], -s[0] - a2 * s[0] ** 2 - a3 * s[0] ** 3]), [amp, 0.0], t, 2
        )
        v = p[1]
        j = np.flatnonzero((v[1:-1] > 0) & (v[2:] <= 0))[0] + 1
        period = t[j] + (t[j + 1] - t[j]) * v[j] / (v[j] - v[j + 1])
        assert period == pytest.approx(Q.weak_period(amp, w, a2, a3), abs=2 * amp**3)


@given(st.floats(0.05, 3))
def test_task_isolation(k):
    # усі криві проходять через (√2, 1); правіше тертя шкодить
    assert float(Q.transmission(math.sqrt(2), k)) == pytest.approx(1)
    assert Q.transmission(1.2, k) > 1 > Q.transmission(1.7, k)
    assert Q.transmission(4.0, k) < Q.transmission(4.0, 1.3 * k)
    assert Q.transmission(1.0, k) > Q.transmission(1.0, 1.3 * k)


def test_task_ringdown():
    rng = np.random.default_rng(4)
    step = 1 / 4096
    t = np.arange(60) * step
    clean = np.exp(-t / 0.004) * np.cos(2 * math.pi * 251 * t + 0.6)
    lam, _ = Q.prony(clean, 2, step)
    j = int(np.argmax(lam.imag))
    assert lam[j].imag / (2 * math.pi) == pytest.approx(251, rel=1e-8)
    assert -1 / lam[j].real == pytest.approx(0.004, rel=1e-8)
    mass, spin = Q.black_hole(251, 0.004)
    assert mass == pytest.approx(67, abs=1)
    assert spin == pytest.approx(0.67, abs=0.01)
    # із шумом: зайві корені забирають шум на себе
    noisy = clean + rng.normal(0, 0.01, 60)
    lam, c = Q.prony(noisy, 16, step)
    j = int(np.argmax(np.where(lam.imag > 0, np.abs(c), 0)))
    assert lam[j].imag / (2 * math.pi) == pytest.approx(251, rel=0.02)


def test_task_recursion():
    for m in (4, 10, 16):
        n = 2.0**m
        merge = Q.divide_and_conquer(2, 1, m).sum()
        assert merge == pytest.approx(n * (m + 1))  # резонанс: зайвий множник log n
        assert Q.divide_and_conquer(1, 0, m).sum() == m + 1  # двійковий пошук
        assert Q.divide_and_conquer(4, 1, m).sum() == pytest.approx(2 * n**2 - n)  # листя
        assert Q.divide_and_conquer(2, 2, m).sum() == pytest.approx(2 * n**2 - n)  # корінь
    x = 1
    for m in range(1, 12):
        x = 2 * x + 2**m
        assert x == 2**m * (m + 1)


def test_task_thermal_expansion():
    # Леннард-Джонс: U″ = 72, U‴ = −1512
    h = 1e-3
    d = [Q.lennard_jones(1 + j * h)[1] for j in (-1, 0, 1)]
    assert (d[2] - d[0]) / (2 * h) == pytest.approx(72, rel=1e-3)
    assert (d[2] - 2 * d[1] + d[0]) / h**2 == pytest.approx(-1512, rel=1e-3)
    w, a = math.sqrt(72), -756.0
    slope = Q.mean_shift(a, w, 1.0) * 2 / 72  # ⟨A²⟩ = 2T/72
    assert slope == pytest.approx(7 / 48)
    assert (Q.mean_bond(0.02) - 1) / 0.02 == pytest.approx(slope, rel=0.15)
    # коливання справді зсунуті
    t = np.linspace(0, 2 * math.pi / w * 40, 8001)
    p = trajectory(lambda s: np.stack([s[1], -Q.lennard_jones(1 + s[0])[1]]), [0.02, 0.0], t, 4)
    assert p[0].mean() == pytest.approx(Q.mean_shift(a, w, 0.02), rel=0.2)
