"""Шабат, ч. 1, §13: ряди Міттаг-Леффлера, добутки Вейєрштрасса, порядок росту, область голоморфності;
тепла підлога, провід, вихори, втрачені відліки."""

import math

import numpy as np
import pytest
from hypothesis import assume, given, settings
from hypothesis import strategies as st
from scipy.linalg import expm
from scipy.special import gamma, jn_zeros

from mathkit.core import entire as E

points = st.builds(complex, st.floats(-6, 6), st.floats(-3, 3))


# ── П. 42 ───────────────────────────────────────────────────────────────────────────────────


@settings(deadline=None)
@given(points)
def test_expansions_of_cotangent(z):
    assume(abs(np.sin(z)) > 0.05)
    assert E.cosec2_series(z, 20000) == pytest.approx(1 / np.sin(z) ** 2, abs=1e-4, rel=1e-6)
    assert E.cot_series(z, 20000) == pytest.approx(1 / np.tan(z), abs=5e-4, rel=1e-6)


def test_correction_is_needed():
    z = 0.7 + 0.3j
    gaps = [E.cot_series(z, n, corrected=False) - 1 / np.tan(z) for n in (100, 1000, 10000)]
    assert gaps[-1] == pytest.approx(
        -math.log(2) / math.pi, abs=1e-3
    )  # границя залежить від порядку


def test_remainder_of_theorem_2():
    f = lambda q: 1 / np.tan(q) - 1 / q  # noqa: E731
    z, t = 1 + 0.5j, 2 * np.pi * np.arange(4096) / 4096
    for n in (3, 10, 30):
        w = np.pi * (n + 0.5) * np.exp(1j * t)
        bound = np.abs(f(w)).max()
        assert bound < 1.2
        rest = (f(w) * z / (w - z)).mean()
        k = np.r_[np.arange(-n, 0), np.arange(1, n + 1)] * np.pi
        assert rest == pytest.approx(f(z) - (1 / (z - k) + 1 / k).sum(), abs=1e-10)
        assert abs(rest) <= bound * abs(z) / (abs(w[0]) - abs(z))


def test_prescribed_principal_parts():
    """Полюси в точках √n з лишками 1: ряд з поправками збігається, без них — ні."""
    a = np.sqrt(np.arange(1, 200001))
    z = 0.4 + 0.3j
    p = 2  # Σ|aₙ|^{-4} < ∞
    terms = 1 / (z - a) + sum(z**k / a ** (k + 1) for k in range(p + 1))
    s = np.cumsum(terms)
    assert abs(s[-1] - s[len(s) // 2]) < 1e-5
    raw = np.cumsum(1 / (z - a))
    assert abs(raw[-1] - raw[len(s) // 2]) > 100


# ── П. 43 ───────────────────────────────────────────────────────────────────────────────────


@given(
    st.builds(lambda r, t: r * np.exp(1j * t), st.floats(0.01, 0.9), st.floats(0, 6.28)),
    st.integers(0, 12),
)
def test_primary_factor_estimate(zeta, p):
    log = np.log(1 - zeta) + sum(zeta**k / k for k in range(1, p + 1))
    assert abs(log) <= abs(zeta) ** (p + 1) / (1 - abs(zeta)) + 1e-12
    assert np.exp(log) == pytest.approx(E.primary(zeta, p), abs=1e-12)


@settings(deadline=None)
@given(points)
def test_sine_product(z):
    k = np.arange(1, 20001) * np.pi
    assert z * E.canonical(z, np.r_[k, -k], 1) == pytest.approx(np.sin(z), abs=5e-2, rel=5e-3)
    assume(abs(z) > 0.01)
    r = np.sqrt(z + 0j)
    assert E.canonical(z, k**2, 0) == pytest.approx(np.sin(r) / r, rel=1e-4, abs=1e-4)


def test_zero_set_may_be_anything():
    """Нулі в точках ±√n: без експонент добуток не збігається, з p = 2 — ціла функція."""
    a = np.sqrt(np.arange(1, 100001))
    z = 1.3 + 0.4j
    good = np.log(E.primary(z / a, 2))
    assert abs(good[50000:].sum()) < 0.01
    assert abs(np.log(1 - z / a)[50000:].sum()) > 100
    assert abs(E.canonical(np.sqrt(7), a, 2)) < 1e-12


def test_orders():
    r = np.array([1e3, 1e6])
    assert E.growth_order(np.sqrt(r), r) == pytest.approx([0.5, 0.5])
    assert E.growth_order(np.log(np.sinh(np.array([300.0, 600.0]))), np.array([300.0, 600.0]))[
        -1
    ] == pytest.approx(1, abs=2e-3)
    q = np.array([5.0, 50.0, 500.0])
    assert (np.diff(E.growth_order(np.exp(q), q)) > 0).all()  # e^{e^z}: порядок нескінченний
    n = np.arange(1, 10**6)
    assert (1 / (n * np.pi) ** 2.0).sum() < 0.17 and (
        1 / (n * np.pi)
    ).sum() > 4  # sin z: Σ|aₙ|^{−μ} збігається при μ > 1


def test_gamma_product():
    z = 0.6 - 0.4j
    n = np.arange(1, 200001)
    value = z * np.exp(np.euler_gamma * z) * np.prod((1 + z / n) * np.exp(-z / n))
    assert value == pytest.approx(1 / gamma(z), rel=1e-5)


def test_natural_boundary_by_zeros():
    n = 2000
    r = 1 / np.arange(2, n + 2)
    posts = np.exp(1j * np.arange(n) * 2.399963)
    zeros = (1 - r) * posts
    z = 0.3 + 0.2j
    whole, half = E.fence(z, zeros, posts, 2), E.fence(z, zeros[: n // 2], posts[: n // 2], 2)
    assert whole == pytest.approx(half, rel=1e-3) and abs(whole) > 0.1
    assert abs(E.fence(zeros[17], zeros, posts, 2)) < 1e-12
    for a in np.exp(1j * np.linspace(0, 6, 40)):  # нулі підходять до кожної точки кола
        assert np.abs(zeros - a).min() < 0.1


# ── Задачі ──────────────────────────────────────────────────────────────────────────────────


def test_task_floor():
    assert E.floor_ripple(0.2, 0.05) == pytest.approx(0.083, abs=0.001)
    x = np.linspace(0, 0.2, 201)
    swing = {d: np.ptp(E.floor_temperature(x * d / 0.2, d, 0.05, 100)) for d in (0.15, 0.2, 0.3)}
    assert (
        swing[0.15] < 0.8
        and swing[0.2] == pytest.approx(1.54, abs=0.02)
        and swing[0.3] == pytest.approx(3.67, abs=0.02)
    )
    assert E.floor_temperature(x[:-1], 0.2, 0.05, 100).mean() == pytest.approx(100 / 11)
    y = 0.05  # ряд логарифмів дає замкнену формулу: Σ 2e^{−ky}cos kx/k = −ln(1 − 2e^{−ky}cos + e^{−2ky})
    k = 2 * np.pi / 0.2
    n = np.arange(1, 200)
    left = (2 * np.exp(-n * k * y) * np.cos(n * k * 0.03) / n).sum()
    assert left == pytest.approx(-math.log(abs(1 - np.exp(-k * y + 1j * k * 0.03)) ** 2))


def test_task_wire():
    t = np.linspace(1e-4, 6, 60001)
    v = E.wire_step(t)
    assert t[np.argmax(v > 0.5)] == pytest.approx(0.379, abs=0.001)
    assert np.trapezoid(1 - v, t) == pytest.approx(0.5, abs=1e-3)  # Σ1/aₙ = RC/2
    k = (np.arange(4000) + 0.5) * np.pi
    assert (1 / k**2).sum() == pytest.approx(0.5, abs=1e-4)
    s = 2.3
    assert np.prod(1 + s / k**2) == pytest.approx(math.cosh(math.sqrt(s)), rel=1e-3)
    n = 60  # драбинка з 60 ланок
    a = np.diag(-2.0 * np.ones(n)) + np.diag(np.ones(n - 1), 1) + np.diag(np.ones(n - 1), -1)
    a[-1, -1] = -1
    b = np.zeros(n)
    b[0] = 1
    end = np.linalg.solve(a, (expm(a * n**2 * 0.379) - np.eye(n)) @ b)[-1]
    assert end == pytest.approx(0.5, abs=0.01)
    pieces, delay = E.best_split(10, 1e3, 0.2e-12, 15e-12)
    assert (
        pieces == 23
        and delay == pytest.approx(0.675e-9, rel=0.01)
        and 0.38 * 1e3 * 0.2e-12 * 100 == pytest.approx(7.6e-9)
    )


def test_first_eigenvalue_from_traces():
    """Перший нуль J₀ за сумами степенів обернених нулів (без розв'язування рівняння)."""
    a = jn_zeros(0, 5000) ** 2
    s1, s2, s3 = ((1 / a**k).sum() for k in (1, 2, 3))
    assert (s1, s2, s3) == pytest.approx((1 / 4, 1 / 32, 1 / 192), rel=1e-3)
    assert s3 ** (-1 / 6) == pytest.approx(2.4, abs=0.005) and math.sqrt(s2 / s3) > 2.4048 > s3 ** (
        -1 / 6
    )


def test_task_helium():
    spots = E.lattice(14)
    assert len(spots) == pytest.approx(math.pi * 196, rel=0.02)
    core = spots[(np.abs(spots) < 8) & (np.abs(spots) > 0.5)]
    spin = E.vortex_velocity(core, spots, skip_self=True) / (1j * core)
    assert np.allclose(spin, 0.5, atol=0.01)  # Ω = κn/2: ґратка обертається як тверде тіло
    quantum = 6.62607e-34 / (4.0026 * 1.66054e-27)
    density = 2 * (2 * math.pi / 60 * 33) / quantum
    assert density / 1e6 == pytest.approx(
        69, abs=1
    ) and density * math.pi * 0.02**2 == pytest.approx(8.7e4, rel=0.01)
    assert math.sqrt(2 / math.sqrt(3) / density) == pytest.approx(0.129e-3, rel=0.01)


@settings(deadline=None, max_examples=20)
@given(st.integers(0, 10**6))
def test_task_lost(seed):
    rng = np.random.default_rng(seed)
    n = np.arange(-3000, 3000)
    a, m = rng.normal(size=5), rng.uniform(-20, 20, 5)
    x = (a * np.sinc(0.25 * (n[:, None] - m)) ** 2).sum(-1)  # смуга рівно половина
    gap = np.arange(3000, 3003)
    assert E.restore(x, gap, 0.5)[gap] == pytest.approx(x[gap], abs=1e-4)


def test_task_lost_noise():
    assert E.gap_gain(1, 0.5) == pytest.approx(2) and E.gap_gain(1, 0.907) == pytest.approx(
        1 / 0.093
    )
    assert E.gap_gain(3, 0.907) > 5e4 and E.gap_gain(4, 0.5) < 100
    assert E.gap_gain(4, 0.99) > 1e8  # на межі Найквіста відліки незалежні


def test_exercises():
    n = np.arange(1, 200001)
    assert (1 / n**2.0).sum() == pytest.approx(math.pi**2 / 6, abs=1e-5)
    assert (1 / n**4.0).sum() == pytest.approx(math.pi**4 / 90)
    assert (1 / (n**2 + 1.0)).sum() == pytest.approx(
        (math.pi / math.tanh(math.pi) - 1) / 2, abs=1e-5
    )
    z = 0.3 + 0.2j
    k = np.arange(-20000, 20001)
    assert ((-1.0) ** k / (z - k)).sum() == pytest.approx(np.pi / np.sin(np.pi * z), abs=1e-4)
    assert np.prod(1 - z**2 / (n - 0.5) ** 2) == pytest.approx(np.cos(np.pi * z), rel=1e-5)
    # ціла функція із заданими значеннями f(k) = k!: інтерполяція з поправками
    values = [1, 1, 2, 6, 24, 120]
    s = lambda q: np.sin(np.pi * q) / np.pi  # noqa: E731

    def f(q):
        return s(q) * sum(
            (-1) ** k * v / (q - k) * (q / k if k else 1) ** (3 * k) for k, v in enumerate(values)
        )

    assert [f(k + 1e-7) for k in range(6)] == pytest.approx(values, rel=1e-4)
