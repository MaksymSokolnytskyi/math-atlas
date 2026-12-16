"""Шварц, гл. IV §1: інтеграл Рімана на прямій. Теорема 1 (лінійність, оцінки ступінчастих),
теорема 2 і зауваження 2°–4° (верхній інтеграл: опуклість, але не адитивність і не зліченна
опуклість), теореми 3–7 (інтеграл, лінійність, ‖∫f‖ ≤ ∫‖f‖, L∘f, білінійні), теорема 8
(правильні = рівномірні границі ступінчастих), теорема 9 (скінченна кількість розривів),
теорема 10 (суми Коші — Рімана), середнє (IV, 1; 40), теорема про середнє і її умова g ≥ 0."""

from __future__ import annotations

import math
from fractions import Fraction

import numpy as np
import pytest
from hypothesis import given, settings
from hypothesis import strategies as st
from scipy.integrate import quad
from scipy.linalg import expm
from scipy.special import sici

from mathkit.core import riemann as R

# ── Ступінчасті функції ─────────────────────────────────────────────────────────


@st.composite
def steps(draw, dim: int = 1):
    n = draw(st.integers(1, 6))
    cuts = sorted(
        set(draw(st.lists(st.integers(-20, 20), min_size=n + 1, max_size=n + 1, unique=True)))
    )
    vals = [
        np.array(draw(st.lists(st.integers(-5, 5), min_size=dim, max_size=dim)), dtype=float)
        if dim > 1
        else Fraction(draw(st.integers(-5, 5)))
        for _ in range(len(cuts) - 1)
    ]
    return R.step([Fraction(c, 2) for c in cuts], vals)


@settings(max_examples=150, deadline=None)
@given(steps(), st.lists(st.integers(-30, 30), max_size=5))
def test_integral_independent_of_partition(f, extra):
    # (IV, 1; 5): подрібнення не змінює суму
    assert R.integral(f.refine([Fraction(e, 3) for e in extra])) == R.integral(f)


@settings(max_examples=150, deadline=None)
@given(steps(), steps(), st.integers(-4, 4))
def test_theorem1_linear(f, g, lam):
    assert R.integral(R.add(f, g)) == pytest.approx(R.integral(f) + R.integral(g))
    assert R.integral(R.scale(lam, f)) == pytest.approx(lam * R.integral(f))


@settings(max_examples=100, deadline=None)
@given(steps(dim=3))
def test_theorem1_norm_bounds(f):
    # (IV, 1; 7): ‖∫f‖ ≤ ∫‖f‖ ≤ (b − a) sup ‖f‖
    lhs = float(np.linalg.norm(R.integral(f)))
    mid = float(R.integral(R.apply(lambda v: float(np.linalg.norm(v)), f)))
    rhs = float(f.cuts[-1] - f.cuts[0]) * R.sup_norm(f)
    assert lhs <= mid + 1e-9 <= rhs + 2e-9


def test_theorem1_finite_change():
    # зміна значень у точках розбиття не впливає: (IV, 1; 4) їх не бачить
    f = R.step([0, 1, 3], [2.0, -1.0])
    assert R.integral(f) == 0.0


# ── Верхній інтеграл ────────────────────────────────────────────────────────────


@pytest.mark.parametrize("n", [1, 7, 50])
def test_remark2_upper_integral_not_additive(n):
    # f = χ_ℚ, g = χ_{ℝ∖ℚ} на [0, 1]: ∫* f = ∫* g = 1, але f + g = χ_[0,1] і ∫*(f+g) = 1 < 2
    cuts = R.uniform_cuts(0, 1, n)
    up_f, lo_f = R.darboux(None, cuts, R.dirichlet_sup_inf)
    assert (up_f, lo_f) == (1, 0)  # для будь-якого розбиття — верхній 1, нижній 0
    up_sum, _ = R.darboux(None, cuts, lambda a, b: (1, 1))
    assert up_sum == 1 < up_f + up_f


def test_remark4_countable_convexity_fails():
    # χ_ℚ на [0,1] = Σ χ_{aₙ}; кожен ∫* χ_{aₙ} = 0 (мажоранта висоти 1 на інтервалі ширини ε),
    # а ∫* χ_ℚ = 1
    for eps in (Fraction(1, 10), Fraction(1, 1000)):
        maj = R.step([Fraction(1, 3) - eps / 2, Fraction(1, 3) + eps / 2], [1])
        assert R.integral(maj) == eps
    assert R.darboux(None, R.uniform_cuts(0, 1, 100), R.dirichlet_sup_inf)[0] == 1


@settings(max_examples=60, deadline=None)
@given(st.integers(1, 40))
def test_theorem2_convexity_on_partitions(n):
    # ∫*(f+g) ≤ ∫*f + ∫*g на рівних розбиттях: sup(f+g) ≤ sup f + sup g
    f = np.sin
    g = np.cos
    cuts = R.uniform_cuts(0.0, 3.0, n)
    s_fg = R.darboux(lambda x: f(x) + g(x), cuts)[0]
    assert s_fg <= R.darboux(f, cuts)[0] + R.darboux(g, cuts)[0] + 1e-9


# ── Інтегровні функції ──────────────────────────────────────────────────────────


def test_theorem3_limit_independent_of_sequence():
    # дві різні апроксимуючі послідовності для eˣ на [0,1] дають ту саму границю e − 1
    a = [R.integral(R.step_approximation(np.exp, 0.0, 1.0, n)) for n in (10, 100, 1000)]
    b = [R.darboux(np.exp, R.uniform_cuts(0.0, 1.0, n))[1] for n in (10, 100, 1000)]
    assert abs(a[-1] - (math.e - 1)) < 1e-6 and abs(b[-1] - (math.e - 1)) < 2e-3
    assert abs(a[-1] - a[-2]) < abs(a[1] - a[0])


def test_theorem5_vector_valued():
    # f(x) = (cos x, sin x): ∫₀^π f = (0, 2), ‖∫f‖ = 2 ≤ ∫‖f‖ = π
    f = lambda x: np.array([math.cos(x), math.sin(x)])  # noqa: E731
    cuts = R.uniform_cuts(0.0, math.pi, 2000)
    v = R.riemann_sum(f, cuts, "mid")
    assert np.allclose(v, [0, 2], atol=1e-6)
    assert np.linalg.norm(v) <= math.pi


def test_theorem6_linear_map_commutes():
    # матричнозначна f(t) = e^{tA}: ∫₀¹ e^{tA} dt = A⁻¹(e^A − I); L = слід і L = множення на B
    A = np.array([[0.0, 1.0], [-2.0, -0.3]])
    f = lambda t: expm(t * A)  # noqa: E731
    cuts = R.uniform_cuts(0.0, 1.0, 400)
    integral = R.riemann_sum(f, cuts, "mid")
    exact = np.linalg.solve(A, expm(A) - np.eye(2))
    assert np.allclose(integral, exact, atol=1e-5)
    B = np.array([[1.0, 2.0], [0.0, -1.0]])
    assert np.isclose(R.riemann_sum(lambda t: np.trace(f(t)), cuts, "mid"), np.trace(integral))
    assert np.allclose(R.riemann_sum(lambda t: B @ f(t), cuts, "mid"), B @ integral)


def test_theorem7_bilinear_cauchy_schwarz():
    # B = скалярний добуток: |∫⟨f, g⟩| ≤ ‖B‖ sup‖f‖ ∫‖g‖ (IV, 1; 24₂)
    f = lambda x: np.array([math.cos(3 * x), 1.0, x])  # noqa: E731
    g = lambda x: np.array([math.sin(x), x * x, -1.0])  # noqa: E731
    cuts = R.uniform_cuts(0.0, 1.0, 500)
    lhs = abs(R.riemann_sum(lambda x: float(f(x) @ g(x)), cuts, "mid"))
    sup_f = max(np.linalg.norm(f(x)) for x in np.linspace(0, 1, 501))
    rhs = sup_f * R.riemann_sum(lambda x: float(np.linalg.norm(g(x))), cuts, "mid")
    assert lhs <= rhs


def test_mean_value_theorem_and_its_condition():
    # (IV, 1; 29): m∫g ≤ ∫fg ≤ M∫g при g ≥ 0
    cuts = R.uniform_cuts(0.0, 1.0, 1000)
    fg = R.riemann_sum(lambda x: math.exp(x) * x * x, cuts, "mid")
    g = R.riemann_sum(lambda x: x * x, cuts, "mid")
    assert 1 * g <= fg <= math.e * g
    # без g ≥ 0 (виноска Шварца): f = g = x на [−1, 1]: ∫x² = 2/3 > M∫x = 0
    cuts = R.uniform_cuts(-1.0, 1.0, 1000)
    assert R.riemann_sum(lambda x: x * x, cuts, "mid") == pytest.approx(2 / 3, abs=1e-6)
    assert R.riemann_sum(lambda x: x, cuts, "mid") == pytest.approx(0, abs=1e-12)


# ── Приклади інтегровних функцій ────────────────────────────────────────────────


@pytest.mark.parametrize("n", [10, 100, 1000])
def test_theorem8_continuous_uniform_step_limit(n):
    # наслідок 1: ‖f − gₙ‖_∞ ≤ ω_f(h/2); для sin це ≤ h/2
    g = R.step_approximation(np.sin, 0.0, 3.0, n)
    assert R.sup_distance(np.sin, g, 0.0, 3.0) <= 3.0 / (2 * n) + 1e-9


def test_theorem8_regulated_staircase():
    # ⌊x⌋ + x/3 на [0, 4] — правильна (розриви 1-го роду): рівномірно наближається ступінчастими
    f = lambda x: math.floor(x) + x / 3  # noqa: E731
    g = R.step(
        R.uniform_cuts(0.0, 4.0, 400), [math.floor(c) + c / 3 for c in np.linspace(0, 4, 401)[:-1]]
    )
    assert R.sup_distance(f, g, 0.0, 4.0) <= 0.01 / 3 + 1e-9


def test_theorem8_sin_inv_not_regulated_but_integrable():
    # sin(1/x) на ]0, 1]: розрив у 0 не першого роду, проте інтегровна (теорема 9 / зауваження 1°)
    exact = math.sin(1) - sici(1)[1]  # = ∫₀¹ sin(1/x) dx
    val, _ = quad(lambda x: math.sin(1 / x) if x > 0 else 0.0, 0, 1, limit=500)
    assert val == pytest.approx(exact, abs=1e-3)
    # оцінка з доведення теореми 9: обнулити на [0, η], похибка ≤ M·η
    for eta in (0.1, 0.01):
        rest, _ = quad(lambda x: math.sin(1 / x), eta, 1, limit=500)
        assert abs(rest - exact) <= eta + 1e-3


@pytest.mark.parametrize("n", [10, 100, 400])
def test_thomae_integrable_dirichlet_not(n):
    cuts = R.uniform_cuts(0, 1, n)
    up_t, lo_t = R.darboux(None, cuts, R.thomae_sup_inf)
    assert lo_t == 0 and up_t > 0
    up_d, lo_d = R.darboux(None, cuts, R.dirichlet_sup_inf)
    assert up_d - lo_d == 1
    if n == 400:
        assert up_t < Fraction(1, 10)  # верхні суми Тома → 0


def test_thomae_upper_sums_decrease():
    sums = [R.darboux(None, R.uniform_cuts(0, 1, n), R.thomae_sup_inf)[0] for n in (10, 100, 1000)]
    assert sums[0] > sums[1] > sums[2]


def test_corollary3_monotone():
    # монотонна f: верхня − нижня сума = (b − a)(f(b) − f(a))/n точно
    for n in (5, 50, 500):
        cuts = R.uniform_cuts(0.0, 2.0, n)
        up, lo = R.darboux(np.exp, cuts, lambda a, b: (math.exp(b), math.exp(a)))
        assert up - lo == pytest.approx(2.0 * (math.exp(2) - 1) / n)


# ── Суми Коші — Рімана і середнє ────────────────────────────────────────────────


@settings(max_examples=40, deadline=None)
@given(st.integers(0, 10**6))
def test_theorem10_any_partition_any_tags(seed):
    rng = np.random.default_rng(seed)
    exact = 1 - math.cos(2.0)
    for h in (0.1, 0.01):
        cuts = R.random_partition(0.0, 2.0, h, rng)
        assert R.mesh(cuts) <= h + 1e-12
        s = R.riemann_sum(math.sin, cuts, "random", rng)
        assert abs(s - exact) <= 2.0 * h  # ≤ (b − a)·ω(h), ω_sin(h) ≤ h


def test_theorem10_step_function_with_jumps():
    # для правильної (кусково-сталої) f похибка ~ (кількість стрибків)·(висота)·h
    f = lambda x: 1.0 if x < 0.5 else 3.0  # noqa: E731
    for n in (10, 101, 1001):
        s = R.riemann_sum(f, R.uniform_cuts(0.0, 1.0, n), "left")
        assert abs(s - 2.0) <= 2.0 / n + 1e-12


def test_rates_left_vs_mid():
    errs_l = [
        abs(R.riemann_sum(math.exp, R.uniform_cuts(0.0, 1.0, n), "left") - (math.e - 1))
        for n in (10, 100)
    ]
    errs_m = [
        abs(R.riemann_sum(math.exp, R.uniform_cuts(0.0, 1.0, n), "mid") - (math.e - 1))
        for n in (10, 100)
    ]
    assert errs_l[0] / errs_l[1] == pytest.approx(10, rel=0.1)  # O(1/n)
    assert errs_m[0] / errs_m[1] == pytest.approx(100, rel=0.1)  # O(1/n²)


def test_mean_value_eq40():
    # 𝔐(sin; [0, π]) = 2/π; дискретне середнє з (IV, 1; 40) прямує до нього
    for n in (10, 100, 10000):
        m = R.mean_value(math.sin, 0.0, math.pi, n)
        assert abs(m - 2 / math.pi) <= 2.0 / n


# ── Задачі й контрприклади нотатки ──────────────────────────────────────────────


def test_problem1_limits_via_riemann_sums():
    for n, tol in ((100, 3e-3), (10000, 3e-5)):
        s1 = sum(n / (n * n + k * k) for k in range(1, n + 1))
        s2 = sum(math.sin(k * math.pi / n) for k in range(1, n + 1)) / n
        assert abs(s1 - math.pi / 4) <= tol and abs(s2 - 2 / math.pi) <= tol
        assert s1 < math.pi / 4  # права сума спадної функції — міноранта


def test_exercise5_nth_root_factorial():
    n = 20000
    val = math.exp(math.lgamma(n + 1) / n) / n
    assert val == pytest.approx(1 / math.e, rel=1e-3)


def test_completeness_counterexample_c00():
    # f = e_n на ]1/(n+1), 1/n]: ∫ f_N = (1/(n(n+1)))_{n ≤ N} — послідовність Коші в sup-нормі,
    # границя (1/(n(n+1)))_n має нескінченно багато ненульових координат, тож не в c₀₀
    def integral_N(N):
        return [Fraction(1, n * (n + 1)) for n in range(1, N + 1)]

    a, b = integral_N(50), integral_N(100)
    assert max(b[50:]) == Fraction(1, 51 * 52)  # ‖∫f_100 − ∫f_50‖_∞ → 0
    assert all(x > 0 for x in b)  # жодна координата не зануляється
    assert sum(a) == 1 - Fraction(1, 51)  # ∫‖f_N‖ = 1 − 1/(N+1)
