"""Шварц, гл. IV §11 (с. 777–810) як тести: рівномірність за множинами (теорема 110), почленне
диференціювання (теорема 111 і контрприклади), логарифмічна похідна добутку (теорема 112), інтеграли
з параметром (теореми 114–117), інтеграл Діріхле (118), подільність (119–120), задачі нотатки."""

from __future__ import annotations

import math

import numpy as np
import pytest
from hypothesis import given, settings
from hypothesis import strategies as st
from scipy.special import digamma, gamma

from mathkit.core import bounded_variation as BV
from mathkit.core import function_series as S
from mathkit.core import parametric_integrals as P

SEEDS = st.integers(0, 10_000)


def diff(f, x, h=1e-4):
    return (f(x + h) - f(x - h)) / (2 * h)


# ── Ряди: інтегрування й диференціювання ───────────────────────────────────────────────────


@given(SEEDS)
@settings(max_examples=30, deadline=None)
def test_thm110_uniform_over_sets(seed):
    """Теорема 110: |∫_Y f_n − ∫_Y f| ≤ ∫|f_n − f| для всіх Y одразу; f_n = xⁿ на [0, 1]."""
    rng = np.random.default_rng(seed)
    x = (np.arange(2000) + 0.5) / 2000
    for n in (5, 50, 500):
        y = rng.random(2000) < rng.random()
        assert abs(np.sum(x[y] ** n) / 2000) <= np.mean(x**n) + 1e-15 <= 1 / (n + 1) + 1e-6


def test_thm110_needs_majorant():
    """Без мажоранти: f_n = n·1_{]0,1/n[} → 0 просто, а інтеграл за Y = ]0,1[ завжди 1."""
    x = (np.arange(10**5) + 0.5) / 10**5
    for n in (10, 100, 1000):
        assert np.mean(n * (x < 1 / n)) == pytest.approx(1)


def test_eq2_uniform_limit_derivatives_blow_up():
    x = np.linspace(-5, 5, 301)
    for n in (1, 10, 100):
        f, d = S.fast_oscillation(x, n)
        assert np.allclose(abs(f), 1 / n)
        assert np.allclose(abs(d), n)


@pytest.mark.parametrize("x0", [0.0, 0.7, math.pi / 2, -2.2])
def test_weierstrass_term_extraction(x0):
    """Ядро вирізає один доданок: |I_n| = 2^{−n}/2, тож 3ⁿ|I_n| → ∞, і похідної в x₀ немає."""
    for n in (0, 3, 6):
        val = S.extract_term(x0, n)
        assert abs(val - 0.5**n * np.exp(1j * 3**n * x0) / 2j) < 1e-5 * 0.5**n


def test_kernel_kills_smooth_functions():
    """Для диференційовної функції той самий інтеграл — o(3^{−n})."""
    t = np.linspace(-300, 300, 12001)
    phi = S.lacunary_kernel(t)
    dt = t[1] - t[0]
    assert abs(np.sum(phi) * dt) < 1e-6
    assert abs(np.sum(phi * t) * dt) < 1e-5
    vals = [3**n * abs(np.sum(phi * np.exp(-((0.7 + t * 3.0**-n) ** 2))) * dt) for n in (1, 3, 5)]
    assert vals[2] < 1e-3 and vals[2] < vals[0]


def test_thm111_not_connected():
    """Зауваження 2°: на ℝ∖{0} похідні нульові, збіжність у точках x < 0 є, у x > 0 — ні."""

    def f(n, x):
        return n * (x > 0)

    assert all(f(n, -1.0) == 0 for n in range(20))
    assert f(1000, 1.0) - f(999, 1.0) == 1


def test_thm111_only_locally_uniform():
    """Зауваження 3°: f_n = x/n, f_n' = 1/n → 0 рівномірно на ℝ, а sup|f_n| = ∞."""
    for n in (1, 10, 1000):
        assert n * n / n >= n  # f_n(n²) = n
        assert 1 / n <= 1


@pytest.mark.parametrize("p", [1, 2, 3])
def test_eq15_fourier_smoothness(p):
    """‖a_n‖ ≤ A/n^{p+2} ⇒ клас C^p: хвіст k-ї похідної ≤ Σ_{n>N} n^{k−p−2} ≤ 1/N для k ≤ p."""
    x = np.linspace(-3, 3, 61)
    for k in range(p + 1):
        d = S.fourier_derivative(x, k, p + 2, 2000) - S.fourier_derivative(x, k, p + 2, 200)
        assert np.max(abs(d)) <= 1 / 200


def test_eq17_sawtooth_and_abel_bound():
    for delta in (0.05, 0.2):
        x = np.linspace(delta, 1 - delta, 201)
        for m in (10, 100, 1000):
            err = np.max(abs(S.sawtooth_partial(x, m) - S.sawtooth(x)))
            assert err <= S.sawtooth_remainder_bound(m, delta)


def test_sawtooth_not_uniform_and_derivative_diverges():
    """На ]0, 1[ збіжність не рівномірна (стрибок Гіббса), а ряд похідних не має границі."""
    assert (
        max(abs(S.sawtooth_partial(1 / (2 * m), m) - S.sawtooth(1 / (2 * m))) for m in (50, 500))
        > 0.05
    )
    d = [float(S.sawtooth_derivative_partial(0.3, m)) for m in range(200, 220)]
    assert max(d) - min(d) > 1.5
    x, m = np.array([0.13, 0.4, 0.71]), 37
    assert np.allclose(
        S.sawtooth_derivative_partial(x, m),
        np.sin((2 * m + 1) * np.pi * x) / np.sin(np.pi * x) - 1,
    )


# ── Добутки: теорема 112 ───────────────────────────────────────────────────────────────────


@given(SEEDS)
@settings(max_examples=25, deadline=None)
def test_eq24_26_log_derivative_bounds(seed):
    """f = e^{iax + b sin x}: (24), |f(x)/f(a)| ≤ e^{M|x−a|}, |f(x)/f(a) − 1| ≤ e^{M|x−a|} − 1."""
    rng = np.random.default_rng(seed)
    al, be, a, x = rng.uniform(-2, 2, 4)

    def f(s):
        return np.exp(1j * al * s + be * math.sin(s))

    q = f(x) / f(a)
    assert S.exp_log_derivative(lambda s: 1j * al + be * math.cos(s), a, x) == pytest.approx(q)
    m = abs(al) + abs(be)
    assert abs(q) <= math.exp(m * abs(x - a)) + 1e-12
    assert abs(q - 1) <= math.expm1(m * abs(x - a)) + 1e-12


def test_products_uniform_needs_local():
    """Зауваження 4°: f_n = x + 1/n, g_n = x на ℝ: f_n g_n − x² = x/n — не рівномірно на ℝ."""
    for n in (1, 10, 100):
        x = float(n * n)
        assert (x + 1 / n) * x - x * x == pytest.approx(n)


def test_cor112_cotangent():
    """π ctg πx = 1/x + Σ 2x/(x² − n²); хвіст ≤ 3/(m − 2) на цій сітці."""
    x = np.array([0.1, 0.25, 0.5, 0.9, 1.3, -0.4])
    for m in (100, 1000):
        err = np.max(abs(S.cotangent_partial(x, m) - np.pi / np.tan(np.pi * x)))
        assert err <= 3 / (m - 2)


def test_cor112_gamma_digamma():
    for x in (0.3, 1.0, 2.5):
        assert S.gamma_reciprocal_partial(x, 10**5) == pytest.approx(1 / gamma(1 + x), rel=1e-4)
        assert S.digamma_partial(x, 10**5) == pytest.approx(digamma(1 + x), abs=1e-4)


# ── Інтеграли з параметром ─────────────────────────────────────────────────────────────────


def test_thm115_needs_majorant():
    """h = x³e^{−x²t}: f(x) = x, f'(0) = 1, а ∫∂h/∂x(0, t)dt = 0; sup_x|∂h/∂x| не інтегровна."""
    for x in (0.2, -0.5, 1.0):
        assert P.integral(lambda s, t: float(P.escaping_mass(s, t)[0]), x, 0, np.inf) == (
            pytest.approx(x, rel=1e-6)
        )
        assert P.integral(lambda s, t: float(P.escaping_mass(s, t)[1]), x, 0, np.inf) == (
            pytest.approx(1, rel=1e-6)
        )
    assert P.escaping_mass(0.0, 5.0)[1] == 0
    for t in (10.0, 100.0, 1000.0):  # у точці x = 1/(2√t) похідна ≍ 1/t
        assert P.escaping_mass(0.5 / math.sqrt(t), t)[1] * t > 0.4


def test_thm114_needs_majorant():
    """h = x e^{−xt}, t ≥ 0: f(0) = 0, f(x) = 1 при x > 0."""
    for x in (1.0, 0.1, 0.01):
        assert P.integral(lambda s, t: s * math.exp(-s * t), x, 0, 60 / x) == pytest.approx(1)


@given(SEEDS)
@settings(max_examples=20, deadline=None)
def test_leibniz_rule(seed):
    rng = np.random.default_rng(seed)
    a, b, x = rng.uniform(0.3, 1.5, 3)

    def h(s, t):
        return math.sin(a * s * t) + s * s * t

    def hx(s, t):
        return a * t * math.cos(a * s * t) + 2 * s * t

    lo = (math.sin, math.cos)
    hi = (lambda s: 1 + b * s * s, lambda s: 2 * b * s)

    def f(s):
        return P.integral(h, s, lo[0](s), hi[0](s))

    assert P.leibniz(h, hx, lo, hi, x) == pytest.approx(diff(f, x), rel=1e-5, abs=1e-5)


def test_eq38_repeated_primitive():
    """(IV, 11; 38): d/dx F_m = F_{m−1} для первісної Коші."""

    def f(t):
        return math.exp(math.sin(t))

    for m in (2, 3, 4):
        got = diff(lambda s, m=m: np.ravel(BV.repeated_primitive(f, 0.2, m, s))[0], 1.1)
        assert got == pytest.approx(
            np.ravel(BV.repeated_primitive(f, 0.2, m - 1, 1.1))[0], abs=1e-6
        )


def test_example1_cauchy():
    """(44), (50): f(x) = πe^{−|x|}; (46), (47₂): похідна як невласний інтеграл, рівномірно для |x| ≥ δ."""
    x = np.array([-2.0, -0.5, 0.3, 1.0, 3.0])
    assert np.allclose(P.cauchy_transform(x, 200), np.pi * np.exp(-abs(x)), atol=2 / 200)
    for c in (20, 100):
        err = abs(P.cauchy_transform(x, c, 1) + np.pi * np.sign(x) * np.exp(-abs(x)))
        assert np.max(err) <= 2 * P.cauchy_tail_bound(c, 0.3)
    near = P.cauchy_transform(np.array([1 / 100]), 100, 1)[0]
    assert abs(near + np.pi) > 0.5  # біля 0 збіжність не рівномірна


@pytest.mark.parametrize("x", [0.0, 0.05, 0.5, 2.0])
def test_thm118_dirichlet(x):
    for c in (10.0, 100.0, 1000.0):
        err = abs(P.damped_dirichlet(x, c) - P.damped_dirichlet_exact(x))
        assert err <= P.damped_tail_bound(x, c) + 1e-12


def test_eq58_derivative():
    for x in (0.2, 1.0, 3.0):
        got = -P.integral(lambda s, t: math.exp(-s * t) * math.sin(t), x, 0, 60 / x)
        assert got == pytest.approx(-1 / (1 + x * x), abs=1e-7)


# ── Подільність ────────────────────────────────────────────────────────────────────────────


@given(SEEDS)
@settings(max_examples=20, deadline=None)
def test_thm119_quotient(seed):
    """U = y³e^{xy}cos x: V = U/y^k для k = 1, 2, 3, зокрема й на прямій y = 0."""
    rng = np.random.default_rng(seed)
    x, y = rng.uniform(-1.5, 1.5, 2)
    c = math.cos(x)

    def dk(k):
        def g(p):
            s, t = p
            return (
                math.cos(s)
                * math.exp(s * t)
                * sum(
                    math.comb(k, j) * math.perm(3, j) * t ** (3 - j) * s ** (k - j)
                    for j in range(min(k, 3) + 1)
                )
            )

        return g

    for k in (1, 2, 3):
        want = y ** (3 - k) * math.exp(x * y) * c
        assert float(P.hadamard_quotient(dk(k), [x, y], k)) == pytest.approx(want, abs=1e-9)
    assert float(P.hadamard_quotient(dk(3), [x, 0.0], 3)) == pytest.approx(c, abs=1e-9)


def test_eq64_class_is_sharp():
    """U = |x|^{m+1/2}, V = |x|^{m−k+1/2}: V ∉ C^{m−k+1} (m = 2, k = 1: V'' ~ |x|^{−1/2})."""

    def v(x):
        return abs(x) ** 1.5

    second = [(v(h) - 2 * v(0) + v(-h)) / h**2 for h in (1e-2, 1e-4, 1e-6)]
    assert second[0] < second[1] < second[2] and second[2] > 1e3


@given(SEEDS)
@settings(max_examples=20, deadline=None)
def test_thm120_components(seed):
    """U = e^x(y + z²) + sin(yz) = 0 на осі y = z = 0: U = yV₂ + zV₃; розклад не єдиний."""
    rng = np.random.default_rng(seed)
    p = rng.uniform(-1, 1, 3)

    def grad(q):
        x, y, z = q
        c = math.cos(y * z)
        return np.array(
            [math.exp(x) * (y + z * z), math.exp(x) + z * c, 2 * z * math.exp(x) + y * c]
        )

    v = P.hadamard_components(grad, p, 1)
    u = math.exp(p[0]) * (p[1] + p[2] ** 2) + math.sin(p[1] * p[2])
    assert p[1:] @ v == pytest.approx(u, abs=1e-9)
    assert p[1:] @ (v + np.array([p[2], -p[1]])) == pytest.approx(u, abs=1e-9)


def test_cor2_normal_equations():
    """g = fV, V ≠ 0: на колі f = x² + y² − 1 градієнти пропорційні з коефіцієнтом V."""
    for a in (0.3, 1.9):
        x, y = math.cos(a), math.sin(a)

        def g(s, t):
            return (s * s + t * t - 1) * math.exp(s)

        gx, gy = diff(lambda s, y=y: g(s, y), x), diff(lambda t, x=x: g(x, t), y)
        assert (gx, gy) == pytest.approx((2 * x * math.exp(x), 2 * y * math.exp(x)), abs=1e-6)


# ── Задачі нотатки ─────────────────────────────────────────────────────────────────────────


def test_task_sine_cubes():
    x = np.linspace(0, 2 * np.pi, 50)
    assert np.allclose(S.fourier_derivative(x, 0, 3, 3000), S.sine_cubes(x), atol=1e-6)
    h = 1e-3
    d = [diff(S.sine_cubes, h), np.pi**2 / 6 - np.pi * h / 2 + h * h / 4]
    assert d[0] == pytest.approx(d[1], abs=1e-6)


def test_task_log_integral():
    """∫₀¹ (t^x − 1)/ln t dt = ln(1 + x)."""
    for x in (-0.5, 0.5, 2.0, 7.0):
        got = P.integral(lambda s, t: (t**s - 1) / math.log(t), x, 0, 1)
        assert got == pytest.approx(math.log(1 + x), abs=1e-7)


def test_task_gaussian():
    """∫₀^∞ e^{−t²}cos 2xt dt = (√π/2)e^{−x²}."""
    for x in (0.0, 0.7, 2.0):
        got = P.integral(lambda s, t: math.exp(-t * t) * math.cos(2 * s * t), x, 0, 12)
        assert got == pytest.approx(math.sqrt(math.pi) / 2 * math.exp(-x * x), abs=1e-9)


def test_task_cosine_product():
    x = np.array([0.3, 1.0, 2.0, -2.8])
    assert np.allclose(S.cosine_product(x, 40), np.sin(x) / x)
    assert np.allclose(S.tangent_sum(x, 40), 1 / x - 1 / np.tan(x))


def test_task_sine_squared():
    """∫₀^∞ sin²(xt)/t² dt = π|x|/2 (хвіст ≤ 1/c)."""
    for x in (0.5, 1.0, -2.0):
        c = 200.0
        t = np.linspace(1e-9, c, 400_001)
        got = np.trapezoid((np.sin(x * t) / t) ** 2, t)
        assert abs(got - math.pi * abs(x) / 2) <= 1 / c + 1e-5


def test_task_circle_division():
    f = np.array([-0.9, -0.3, 0.4, 2.0])
    r = np.sqrt(1 + f)
    assert np.allclose(P.circle_quotient(r, 0 * r), (np.cos(f) - 1) / f**2)
    assert float(P.circle_quotient(0.6, 0.8)) == pytest.approx(-0.5)


def test_task_heat():
    """u = Σ b_n e^{−n²t} sin nx: u_t = u_xx, похідна за скінченною різницею збігається з почленною."""
    b = 1 / np.arange(1, 60)
    x = np.array([0.4, 1.0, 2.5])
    ut = (S.heat_series(0.2 + 1e-5, x, b) - S.heat_series(0.2 - 1e-5, x, b)) / 2e-5
    assert np.allclose(ut, S.heat_series(0.2, x, b, dt=1), atol=1e-6)
    assert np.allclose(S.heat_series(0.2, x, b, dt=1), S.heat_series(0.2, x, b, dx=2))


# ── Вправи й контрприклади нотатки ─────────────────────────────────────────────────────────


def test_ex_pointwise_derivatives():
    """f_n = x/(1 + n²x²) → 0 рівномірно (≤ 1/2n), f_n'(0) = 1, f_n'(x) → 0 при x ≠ 0."""
    x = np.linspace(-2, 2, 4001)
    for n in (10, 100, 1000):
        assert np.max(abs(x / (1 + (n * x) ** 2))) <= 1 / (2 * n) + 1e-15
        assert diff(lambda s, n=n: s / (1 + (n * s) ** 2), 0.0, 1e-8) == pytest.approx(1)
    assert abs((1 - 1e6 * 0.25) / (1 + 1e6 * 0.25) ** 2) < 1e-5


def test_gap_quantifiers():
    """h = 1_{t<x}: похідна за x дорівнює 0 для м. в. t, а f(x) = x має похідну 1."""
    t = (np.arange(10**5) + 0.5) / 10**5

    def f(x):
        return np.mean(t < x)

    assert diff(f, 0.5, 0.01) == pytest.approx(1)
    h = 1e-3
    assert np.mean((t < 0.5 + h) != (t < 0.5)) <= h + 1e-9


def test_ex_lorentz_series():
    n = np.arange(1, 20001.0)
    for x in (-3.0, 0.2, 1.0, 10.0):
        d = -2 * x / (n**2 + x**2) ** 2
        assert np.all(abs(d) <= 1 / n**3 + 1e-18)
        assert diff(lambda s: np.sum(1 / (n**2 + s**2)), x) == pytest.approx(d.sum(), abs=1e-7)


def test_ex_leibniz():
    def f(x):
        return P.integral(lambda s, t: math.exp(-s * t * t), x, x, x * x)

    for x in (0.5, 1.3):
        inner = P.integral(lambda s, t: t * t * math.exp(-s * t * t), x, x, x * x)
        want = 2 * x * math.exp(-(x**5)) - math.exp(-(x**3)) - inner
        assert diff(f, x) == pytest.approx(want, abs=1e-6)


def test_ex_zero_limit():
    """f_n(a) → 0 ⇒ f_n → 0 локально рівномірно: f_n = e^{x}/n."""
    x = np.linspace(-3, 3, 50)
    for n in (10, 1000):
        assert np.max(np.exp(x) / n) <= math.exp(3) / n
