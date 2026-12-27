"""Шварц, т. 2, гл. V §2 (с. 8–37) як тести: теореми 1–8₂ — існування, єдиність, продовження,
апріорна оцінка, глобальні розв'язки, залежність від параметра, гладкість, перші інтеграли, поля на
многовидах; контрприклади на умови й задачі нотатки."""

from __future__ import annotations

import math

import numpy as np
import pytest
from hypothesis import given, settings
from hypothesis import strategies as st

from mathkit.core import cauchy_problem as C
from mathkit.core import ode as D

SEEDS = st.integers(0, 10_000)
FAST = settings(max_examples=15, deadline=None)


@given(SEEDS)
@FAST
def test_thm1_picard_and_bound(seed):
    """Теорема 1 і (14): наближення для лінійної системи збігаються з факторіальною швидкістю."""
    rng = np.random.default_rng(seed)
    a = rng.uniform(-1, 1, (2, 2))
    k = np.linalg.norm(a, 2)
    xs = np.linspace(-1, 1.5, 101)
    y0 = rng.normal(size=2)
    fs = C.picard(lambda x, y: a @ y + np.array([math.sin(x), 1.0]), xs, 40, y0, 22)
    d = [np.linalg.norm(u - v, axis=1).max() for u, v in zip(fs[1:], fs[:-1], strict=True)]
    for n in range(1, 12):
        assert d[n - 1] <= C.picard_bound(k, 1.5, d[0], n) * (1 + 1e-6) + 1e-9
    _, z = D.rk4(lambda x, y: a @ y + np.array([math.sin(x), 1.0]), xs[40], y0, 1.5, 400)
    assert fs[-1][-1] == pytest.approx(z[-1], abs=1e-5)


def test_thm1_factorial_estimate_is_sharp():
    """(12) точна: для y' = ky оператор Φⁿ розтягує сталу функцію рівно в (kx)ⁿ/n! разів."""
    xs = np.linspace(0, 2, 201)
    fs = C.picard(lambda x, y: 3 * y, xs, 0, 1.0, 6)
    for n in range(1, 7):
        gap = (fs[n] - fs[n - 1])[-1, 0]
        assert gap == pytest.approx(6.0**n / math.factorial(n), rel=1e-4)


def test_safety_system():
    """y' = −y², y(0) = −1/c: найбільша довжина безпеки c/4 (при R = 1/c), а розв'язок живе до c."""
    for c in (0.5, 1.0, 3.0):
        length, r = C.safe_length(lambda R, c=c: (1 / c + R) ** 2, np.linspace(0.01, 5, 5000))
        assert length == pytest.approx(c / 4, rel=1e-4) and r == pytest.approx(1 / c, abs=2e-3)


def test_remark1_nonuniqueness():
    """(15)–(16₂): y' = 3y^{2/3}, чотири й більше розв'язків з y(0) = 0."""
    inf = 1e9
    xs = np.linspace(-1.5, 1.5, 41)
    for a, b in ((-inf, inf), (-inf, 0), (0, inf), (0, 0), (-0.5, 0.7)):
        h = 1e-6
        d = (C.cubic_family(xs + h, a, b) - C.cubic_family(xs - h, a, b)) / (2 * h)
        assert np.allclose(d, 3 * np.cbrt(C.cubic_family(xs, a, b)) ** 2, atol=1e-5)
        assert C.cubic_family(0.0, a, b) == 0


def test_remark1_peano_fails_in_c0():
    """Дьєдонне: y_n' = √|y_n| + 1/n у c₀, y(0) = 0. Кожна координата ≥ x²/4, тож y(x) ∉ c₀."""
    for n in (10, 1000, 10**5):
        _, y = D.rk4(lambda x, y, n=n: np.sqrt(np.abs(y)) + 1 / n, 0, 0.0, 1.0, 4000)
        assert y[-1, 0] >= 0.25


def test_thm1_2_volterra():
    """(19): f = 1 − ∫₀ˣ (x − ξ) f(ξ) dξ має розв'язок cos x."""
    xs = np.linspace(0, 2, 41)
    f = C.volterra(lambda x, s, y: -(x - s) * y, lambda x: 1.0, xs, 10)
    assert np.allclose(f, np.cos(xs), atol=1e-5)


@given(SEEDS)
@FAST
def test_thm2_uniqueness_separates(seed):
    """Теорема 2: розв'язки скалярного рівняння не перетинаються, тож порядок зберігається."""
    y = np.sort(np.random.default_rng(seed).uniform(-2, 2, 2))
    ends = [D.rk4(lambda x, y: np.sin(x * y) + np.cos(y), 0, v, 3.0, 300)[1][:, 0] for v in y]
    assert np.all(ends[0] <= ends[1])


def test_cor2_limit_on_the_boundary():
    """Ω = ]0, ∞[, y' = −1/(2y), y(0) = 1: y = √(1 − x) має границю при x → 1, але вона поза Ω."""
    xs = np.linspace(0, 0.99, 8)
    assert D.residual(lambda x: math.sqrt(1 - x), lambda x, y: -1 / (2 * y), xs) < 1e-3
    assert math.sqrt(1 - (1 - 1e-12)) < 1e-5


@given(SEEDS)
@FAST
def test_thm3_a_priori(seed):
    """Теорема 3 з M = μz + ν: ‖f(x)‖ не перевищує g(x)."""
    rng = np.random.default_rng(seed)
    a, b = rng.uniform(-1, 1, (2, 2)), rng.normal(size=2)
    mu, nu = np.linalg.norm(a, 2), np.linalg.norm(b)
    xs, z = D.rk4(
        lambda x, y: a @ y * math.cos(3 * x) + b * math.sin(x), 0, rng.normal(size=2), 3.0
    )
    bound = C.gronwall(np.linalg.norm(z[0]), mu, nu, xs)
    assert np.all(np.linalg.norm(z, axis=1) <= bound * (1 + 1e-9))


def test_thm3_strictness_is_needed():
    """Зауваження 1: з нестрогою нерівністю f = x³ не мажорується розв'язком g ≡ 0 того самого рівняння."""
    x = 0.5
    assert 3 * x**2 <= 3 * (x**3) ** (2 / 3) + 1e-12 and x**3 > 0


def test_gronwall_solves_its_equation():
    for mu, nu in ((0.7, 0.3), (0.0, 0.5)):
        r = D.residual(
            lambda t, m=mu, n=nu: C.gronwall(2.0, m, n, t),
            lambda t, z, m=mu, n=nu: m * z + n,
            [0, 1, 2],
        )
        assert r < 1e-6
    assert C.gronwall(2, 1e-9, 0.5, 3) == pytest.approx(C.gronwall(2, 0, 0.5, 3), abs=1e-6)


def test_thm4_growth_condition_sharp():
    """(39)–(40), знак виправлено: y' = +β y^{(β+1)/β}, y = (c − x)^{−β} вибухає при x = c."""
    for beta in (0.5, 1.0, 4.0):
        c = 2.0

        def f(x, beta=beta, c=c):
            return (c - x) ** (-beta)

        xs = [0.0, 0.7, 1.5]
        assert D.residual(f, lambda x, y, b=beta: b * y ** ((b + 1) / b), xs) < 1e-4
        assert D.residual(f, lambda x, y, b=beta: -b * y ** ((b + 1) / b), xs) > 0.1


def test_mechanics_blow_up():
    """x'' = 6x²: x = 1/(1 − t)² тікає на нескінченність за час 1; для x'' = −x рух вічний."""
    field = D.first_order(lambda t, x, v: 6 * x * x, 2)
    f = lambda t: np.array([(1 - t) ** -2, 2 * (1 - t) ** -3])  # noqa: E731
    assert D.residual(f, field, [0, 0.3, 0.6]) < 1e-3


@given(SEEDS)
@FAST
def test_thm5_6_parameter(seed):
    """(58): близькі поля й початкові дані дають близькі розв'язки."""
    rng = np.random.default_rng(seed)
    eps, d0 = rng.uniform(0, 0.1, 2)
    xs, u = D.rk4(lambda x, y: np.sin(y) + np.cos(x), 0, 0.3, 3.0)
    _, v = D.rk4(lambda x, y: np.sin(y) + np.cos(x) + eps * np.sin(5 * x), 0, 0.3 + d0, 3.0)
    assert np.all(np.abs(u - v)[:, 0] <= C.gronwall(d0, 1.0, eps, xs) + 1e-9)


def test_eq70_71_taylor():
    """(70)–(71) для y' = x² + y², y(0) = 1: f'' = 2x + 2y f' = 2, f''' = 2 + 2f'² + 2ff'' = 8."""
    _, y = D.rk4(lambda x, y: x * x + y * y, 0, 1.0, 0.05, 200)
    taylor = 1 + 0.05 + 2 * 0.05**2 / 2 + 8 * 0.05**3 / 6
    assert y[-1, 0] == pytest.approx(taylor, abs=1e-5)


def test_first_integral_from_initial_value():
    """y' = −y²: h(x, y) = y/(1 − xy) — значення розв'язку в точці 0 — стале вздовж розв'язків."""
    for y0 in (0.5, -0.4):
        f = [y0 / (1 + y0 * x) for x in (0.0, 0.5, 1.0, 2.0)]
        h = [y / (1 - x * y) for x, y in zip((0.0, 0.5, 1.0, 2.0), f, strict=True)]
        assert h == pytest.approx([y0] * 4)


def test_no_global_first_integral_on_torus():
    """Обмотка тора (1, √2): траєкторія підходить до будь-якої точки, тож неперервний H(y) сталий."""
    t = np.arange(0, 20000) * 1.0
    p = np.stack([t % 1, (math.sqrt(2) * t) % 1], 1)
    dist = np.abs(p[:, 1] - 0.37)
    assert dist.min() < 1e-3


@given(SEEDS)
@FAST
def test_thm8_2_flow_on_sphere(seed):
    """Теорема 8₂ і наслідок: поле, дотичне до сфери, не випускає з неї розв'язок."""
    rng = np.random.default_rng(seed)
    a = rng.normal(size=(3, 3))
    a = (a + a.T) / 2
    x0 = rng.normal(size=3)
    x0 /= np.linalg.norm(x0)
    assert abs(C.oja(a)(0, x0) @ x0) < 1e-12
    _, z = D.rk4(C.oja(a), 0, x0, 4.0, 800)
    assert np.allclose(np.linalg.norm(z, axis=1), 1, atol=1e-6)


# ── Вправи й задачі ────────────────────────────────────────────────────────────────────────


def test_ex_picard_exponential():
    xs = np.linspace(0, 1, 101)
    fs = C.picard(lambda x, y: y, xs, 0, 1.0, 3)
    assert fs[3][-1, 0] == pytest.approx(1 + 1 + 1 / 2 + 1 / 6, abs=1e-8)


def test_ex_global():
    """y' = y sin y + x: |L| ≤ |y| + |x|, тож розв'язок глобальний; оцінка (36) на [0, 2]."""
    xs, y = D.rk4(lambda x, y: y * np.sin(y) + x, 0, 1.0, 2.0)
    assert np.all(np.abs(y[:, 0]) <= C.gronwall(1, 1, 2, xs))


def test_task_picard_series():
    """y' = 2x(1 + y), y(0) = 0: f_n = Σ_{k≤n} x^{2k}/k! → e^{x²} − 1."""
    xs = np.linspace(0, 1, 201)
    fs = C.picard(lambda x, y: 2 * x * (1 + y), xs, 0, 0.0, 12)
    for n in (1, 2, 3):
        want = sum(xs ** (2 * k) / math.factorial(k) for k in range(1, n + 1))
        assert np.allclose(fs[n][:, 0], want, atol=1e-7)
    assert fs[12][-1, 0] == pytest.approx(math.e - 1, abs=1e-7)


def test_task_safe_box_tangent():
    """y' = 1 + y²: найкраща коробка R = 1, довжина 1/2 < π/2; за N кроків — сума → π/2."""
    length, r = C.safe_length(lambda R: 1 + R * R, np.linspace(0.01, 5, 4991))
    assert length == pytest.approx(0.5, abs=1e-6) and r == pytest.approx(1, abs=2e-3)
    x, y = 0.0, 0.0
    first = []
    for _ in range(60):
        # куля радіуса R навколо y: sup(1 + η²) = 1 + (y + R)², найкраще R = √(1 + y²)
        R = math.sqrt(1 + y * y)
        x += R / (1 + (y + R) ** 2)
        y = math.tan(x)
        first.append(x)
    assert first[1] > first[0] and x < math.pi / 2 and x == pytest.approx(math.pi / 2, abs=1e-6)


def test_task_reachable_set():
    """y' = 3y^{2/3}, y(0) = 0: значення в точці 1 заповнюють [0, 1]."""
    vals = [float(C.cubic_family(1.0, -1e9, b)) for b in np.linspace(0, 1, 50)]
    assert min(vals) == 0 and max(vals) == 1
    assert np.allclose(np.cbrt(vals), 1 - np.linspace(0, 1, 50))


def test_task_error_budget():
    """k = 1, похибка поля 0,01, даних 0,001, x = 3: межа 0,011e³ − 0,01 ≈ 0,211."""
    assert C.gronwall(0.001, 1, 0.01, 3) == pytest.approx(0.2109, abs=1e-4)


def test_task_lotka_volterra():
    _, z = D.rk4(C.lotka_volterra, 0, [2.0, 1.0], 20, 8000)
    h = C.lotka_volterra_integral(z)
    assert np.ptp(h) < 1e-8 and z.min() > 0.1 and z.max() < 5
    assert h[0] == pytest.approx(3 - math.log(2))


@given(SEEDS)
@FAST
def test_task_oja(seed):
    """x(t) = e^{t𝒜}x₀/|e^{t𝒜}x₀| і збіжність до вектора найбільшого власного числа."""
    rng = np.random.default_rng(seed)
    u = np.linalg.qr(rng.normal(size=(3, 3)))[0]
    a = u @ np.diag([2.0, 1.0, -1.0]) @ u.T
    x0 = u @ np.array([0.3, 0.8, math.sqrt(1 - 0.73)])
    _, z = D.rk4(C.oja(a), 0, x0, 2.0, 800)
    assert z[-1] == pytest.approx(C.oja_solution(a, x0, 2.0), abs=1e-6)
    assert abs(C.oja_solution(a, x0, 15.0) @ u[:, 0]) == pytest.approx(1, abs=1e-8)
