"""Шварц, гл. IV §7 (с. 630–657) — збіжність за нормою і локальна збіжність за нормою, широка
збіжність мір Радона; приклади 1°–4° (Дірак, зсув, образ, суми Рімана); інтеграл Рімана відносно
міри (теореми 62–63, наслідки 1–2); теорема Банаха — Штейнгауза і наслідки 1–2; частина 2:
теорема 66 (частинні відображення), збіжність до δ (теореми 67–68, приклади 1₂, 2), вузька
збіжність мір скінченної норми (теореми 69–72); контрприклади на умови і задачі (емпірична міра і
W₁, теорема Пойа, Муавр — Лаплас, згладжувальні ядра, ядро Пуассона, многочлени Ландау,
характеристичні функції)."""

from __future__ import annotations

import itertools
import math

import numpy as np
import pytest
from hypothesis import given, settings
from hypothesis import strategies as st

from mathkit.core import narrow_convergence as N

centers = st.floats(-2.0, 2.0)
radii = st.floats(0.2, 2.0)

# ── Збіжність за нормою: надто жорстка (с. 630–632) ──────────────────────────────


@settings(max_examples=40, deadline=None)
@given(st.floats(-3, 3), st.integers(1, 10**6))
def test_dirac_norm_does_not_converge(a, n):
    """‖δ_(aₙ) − δ_(a)‖ = 2 при aₙ ≠ a (IV, 2; 7) — за нормою δ_(a+1/n) не збігається до δ_(a)."""
    diff = N.sub_atomic(N.dirac(a + 1.0 / n), N.dirac(a))
    assert N.norm_atomic(diff) == pytest.approx(2.0)


def test_local_norm_convergence_densities():
    """(IV, 7; 1): ‖pₙμ − pμ‖_K ≤ ∫_K |pₙ − p| dμ → 0 для pₙ → p з мажорантою (теорема Лебега).
    pₙ(x) = (1 + x/n)ⁿ·e^{−x}… на K = [0, 1]: pₙ → 1 і |pₙ| ≤ 1."""
    errs = []
    for n in (1, 4, 16, 64, 256):

        def gap(x, n=n):
            return abs((1 + x / n) ** n * math.exp(-x) - 1.0)

        errs.append(N.integrate.quad(gap, 0, 1)[0])
    assert all(b < a for a, b in itertools.pairwise(errs))
    assert errs[-1] < 2e-3


# ── Широка збіжність: приклади 1°–4° (с. 632–634) ──────────────────────────────────


@settings(max_examples=50, deadline=None)
@given(centers, radii, st.floats(-2, 2))
def test_example1_dirac(c, r, a):
    """1°: aₙ → a ⇒ δ_(aₙ) → δ_(a) широко: φ(aₙ) → φ(a) для неперервної φ."""
    phi = N.bump(c, r)
    ns = (10, 100, 10**4)
    gaps = [abs(N.apply_atomic(N.dirac(a + 1.0 / n), phi) - phi(a)) for n in ns]
    # φ ліпшицева зі сталою 1/r: |φ(aₙ) − φ(a)| ≤ 1/(n r). Монотонності за n немає — пік
    # шапочки може лежати між a і aₙ.
    for g, n in zip(gaps, ns, strict=True):
        assert g <= 1.0 / (n * r) + 1e-12


@settings(max_examples=40, deadline=None)
@given(centers, radii, st.floats(-1, 1))
def test_example2_translation(c, r, h):
    """2°: hₙ → h ⇒ τ_(hₙ)μ → τ_h μ широко; (IV, 7; 2) — через рівномірну неперервність φ:
    |τ_(hₙ)μ(φ) − τ_h μ(φ)| ≤ ‖μ‖·sup|φ(x + hₙ) − φ(x + h)| ≤ ‖μ‖·|hₙ − h|/r."""
    mu = {-1.0: 0.5, 0.3: -1.2, 1.7: 2.0}
    phi = N.bump(c, r)
    target = N.apply_atomic(N.translate_atomic(mu, h), phi)
    for n in (10, 100, 1000):
        val = N.apply_atomic(N.translate_atomic(mu, h + 1.0 / n), phi)
        assert abs(val - target) <= N.norm_atomic(mu) / (n * r) + 1e-12


@settings(max_examples=40, deadline=None)
@given(centers, radii)
def test_example3_images(c, r):
    """3°: Hₙ → H поточково ⇒ Hₙμ → Hμ широко (μ ≥ 0, скінченна норма). Hₙ(x) = x² + sin(nx)/n."""
    mu = {-1.5: 1.0, -0.2: 0.7, 0.9: 2.0, 2.0: 0.3}
    phi = N.bump(c, r)

    def target_h(x):
        return x * x

    target = N.apply_atomic(N.image_atomic(mu, target_h), phi)
    gaps = []
    for n in (10, 100, 10**4):

        def hn(x, n=n):
            return x * x + math.sin(n * x) / n

        gaps.append(abs(N.apply_atomic(N.image_atomic(mu, hn), phi) - target))
    assert gaps[-1] <= N.norm_atomic(mu) / (10**4 * r) + 1e-12


@settings(max_examples=30, deadline=None)
@given(st.floats(-1, 1), st.floats(0.1, 1.5))
def test_example4_riemann_sums(c, r):
    """4° (IV, 7; 3): (1/(n+1))Σδ_(a+k(b−a)/n) → dx/(b − a) широко; для ліпшицевої φ похибка
    O(1/n)."""
    phi = N.bump(c, r)
    a, b = -1.5, 2.0
    exact = N.mean_value(phi, a, b, (c - r, c, c + r))
    for n in (50, 400, 3200):
        err = abs(N.apply_atomic(N.riemann_atoms(a, b, n), phi) - exact)
        assert err <= 2.0 * (b - a) / (n * r) + 2.0 / (n + 1)


# ── Інтеграл Рімана відносно міри (с. 634–640) ─────────────────────────────────────


def test_upper_riemann_depends_on_definition():
    """Приклад с. 636: μ = dx + δ₀, f = χ_(]0,1]): через ступінчасті функції верхній інтеграл 1,
    через неперервні — 2; інтеграл Лебега 1. Тож f не інтегровна за Ріманом відносно μ."""
    step, cont = N.step_upper_dx_plus_delta()
    assert step == pytest.approx(1.0)
    assert cont == pytest.approx(2.0)

    def f(x):
        return 1.0 if 0 < x <= 1 else 0.0

    low = N.riemann_lower(f, lambda x: 1.0, {0.0: 1.0}, -1, 2, (0, 1))
    assert low == pytest.approx(1.0)


@pytest.mark.parametrize("eps", [0.5, 0.1, 0.01])
def test_continuous_majorants_approach_upper(eps):
    """Неперервні мажоранти φ_ε ≥ χ_(]0,1]) мають μ(φ_ε) = 2 + ε → 2 (inf = 2, не 1)."""
    phi = N.majorant_family(eps)
    val = N.integrate.quad(phi, -1, 3, points=[-eps, 0, 1, 1 + eps])[0] + float(phi(0.0))
    assert val == pytest.approx(2.0 + eps, abs=1e-8)
    xs = np.linspace(-1, 3, 4001)
    assert np.all(phi(xs) >= ((xs > 0) & (xs <= 1)).astype(float) - 1e-12)


def test_dx_riemann_definitions_agree():
    """Для μ = dx обидва верхні інтеграли збігаються (с. 635): ∫* f = ∫ f* dx = ∫ f dx для
    кусково-неперервної f (розриви мають dx-міру 0)."""

    def f(x):
        return x * x if x < 0.3 else 1.0 - x

    up = N.riemann_upper(f, lambda x: 1.0, {}, -1, 1, (0.3,))
    lo = N.riemann_lower(f, lambda x: 1.0, {}, -1, 1, (0.3,))
    assert up == pytest.approx(lo)


@settings(max_examples=40, deadline=None)
@given(st.floats(-0.9, 0.4), st.floats(0.05, 0.5))
def test_thm62_convergence(t, w):
    """Теорема 62: μₙ = суми Рімана → μ = dx/(b − a) широко, f = χ_[t, t+w] інтегровна за
    Ріманом відносно μ (межі мають міру 0) ⇒ μₙ(f) → μ(f) = w/(b − a)."""
    a, b = -1.0, 1.0

    def f(x):
        return 1.0 if t <= x <= t + w else 0.0

    for n in (200, 2000, 20000):
        err = abs(N.apply_atomic(N.riemann_atoms(a, b, n), f) - w / (b - a))
        assert err <= 2.0 / (n + 1) + 1e-12


def test_thm62_needs_riemann_integrability():
    """Без інтегровності за Ріманом відносно граничної міри: δ_(1/n) → δ₀ широко, але
    f = χ_(]0,1]) дає 1 ↛ 0 = δ₀(f); розрив у 0 має δ₀-міру 1."""

    def f(x):
        return 1.0 if 0 < x <= 1 else 0.0

    vals = [N.apply_atomic(N.dirac(1.0 / n), f) for n in (10, 100, 1000)]
    assert vals == [1.0, 1.0, 1.0]
    assert N.apply_atomic(N.dirac(0.0), f) == 0.0
    assert N.discontinuity_mass(f, N.dirac(0.0)) == pytest.approx(1.0)


@settings(max_examples=40, deadline=None)
@given(st.floats(-1.0, 1.0), st.floats(0.1, 2.0))
def test_thm63_lebesgue_criterion(jump_at, c):
    """Теорема 63: f інтегровна за Ріманом відносно μ = dx + c·δ₀ ⇔ множина розривів має μ-міру 0.
    f = χ_[jump_at, ∞[ обрізана на [−2, 2]: верхній = нижній ⇔ jump_at ≠ 0 (атом не на розриві)."""

    def f(x):
        return 1.0 if jump_at <= x <= 1.5 else 0.0

    up = N.riemann_upper(f, lambda x: 1.0, {0.0: c}, -2, 2, (jump_at, 1.5))
    lo = N.riemann_lower(f, lambda x: 1.0, {0.0: c}, -2, 2, (jump_at, 1.5))
    disc = N.discontinuity_mass(f, {0.0: c})
    assert (abs(up - lo) < 1e-9) == (disc == 0)
    if abs(jump_at) > 1e-6:
        assert disc == 0
    assert up - lo == pytest.approx(disc, abs=1e-9)


def test_oscillation():
    """ω(f; a) = 0 ⇔ f неперервна в a; для стрибка висоти 3 коливання 3, на околі — теж ≥ 3."""

    def f(x):
        return 3.0 if x >= 0 else math.sin(x)

    assert N.oscillation_at(f, 0.0) == pytest.approx(3.0)
    assert N.oscillation_at(f, 0.5) == pytest.approx(0.0, abs=1e-8)
    assert N.oscillation(f, 0.0, 0.1) >= 3.0


@settings(max_examples=40, deadline=None)
@given(st.floats(-0.8, 0.0), st.floats(0.1, 0.8))
def test_cor2_sets(a, w):
    """Наслідок 2: μ(∂A) = 0 ⇒ μₙ(A) → μ(A). Муавр — Лаплас: образ Bin(n, p) при стандартизації
    → N(0, 1), межі інтервалу мають гауссову міру 0."""
    b = a + w
    target = N.normal_interval(a, b)
    errs = [abs(N.binomial_interval(n, 0.3, a, b) - target) for n in (10**3, 10**5, 10**6)]
    assert errs[-1] < 2e-3
    assert errs[-1] <= errs[0] + 1e-3


def test_cor2_needs_null_boundary():
    """Без μ(∂A) = 0: δ_(1/n) → δ₀, A = ]0, 1]: μₙ(A) = 1, μ(A) = 0 (0 ∈ ∂A має δ₀-міру 1)."""

    def inside(x):
        return 0 < x <= 1

    assert [N.mass_on(N.dirac(1.0 / n), inside) for n in (2, 20, 2000)] == [1.0, 1.0, 1.0]
    assert N.mass_on(N.dirac(0.0), inside) == 0.0


# ── Банах — Штейнгауз (теорема 65) і наслідки ───────────────────────────────────────


def test_thm65_needs_completeness():
    """У неповному c₀₀: uₙ(x) = n·xₙ → 0 для кожного фінітного x, але ‖uₙ‖ = n (на eₙ)."""
    x = [1.0, -2.0, 0.5, 3.0]
    assert [N.c00_functional(n, x) for n in range(4, 50)] == [0.0] * 46
    for n in (5, 50, 500):
        e = [0.0] * n + [1.0]
        assert N.c00_functional(n, e) == n


def test_cor1_bounded_norms():
    """Наслідок 1 у контрапозиції: μₙ = n(δ_(1/n) − δ₀) має ‖μₙ‖ = 2n → ∞, тож широко не збігається:
    на √|x| значення √n → ∞, хоч на гладких φ μₙ(φ) → φ′(0)."""
    vals = [N.apply_atomic(N.difference_quotient(n), N.sqrt_bump) for n in (4, 100, 10**4)]
    assert vals == pytest.approx([2.0, 10.0, 100.0])
    assert N.norm_atomic(N.difference_quotient(100)) == 200
    smooth = [N.apply_atomic(N.difference_quotient(n), math.sin) for n in (10, 1000)]
    assert abs(smooth[-1] - 1.0) < 1e-6 < abs(smooth[0] - 1.0)


@pytest.mark.parametrize("n", [3, 30, 300])
def test_cor1_uniform_only_on_compacts(n):
    """Наслідок 1: δ_(1/n) → δ₀ рівномірно на компакті 1-ліпшицевих φ (похибка 1/n), але не на
    одиничній кулі 𝒞_K — там sup = 2 при кожному n."""
    assert N.unit_ball_gap(n) == pytest.approx(2.0)
    assert N.lipschitz_gap(n) == pytest.approx(1.0 / n)


@settings(max_examples=30, deadline=None)
@given(st.floats(-1, 1), st.floats(0.3, 1.5))
def test_cor2_moving_test_functions(c, r):
    """Наслідок 2: φₙ → φ рівномірно з носіями в одному компакті ⇒ μₙ(φₙ) → μ(φ)
    (IV, 7; 17₂). μₙ = суми Рімана на [−2, 2], φₙ = φ + шапочка/n."""
    a, b = -2.0, 2.0
    phi = N.bump(c, r)
    extra = N.bump(0.0, 0.5)
    exact = N.mean_value(phi, a, b, (c - r, c, c + r))
    mus = [N.riemann_atoms(a, b, n) for n in (100, 1000, 10000)]
    phis = [lambda x, n=n: phi(x) + extra(x) / n for n in (100, 1000, 10000)]
    vals = N.sequence_apply(mus, phis)
    assert abs(vals[-1] - exact) < abs(vals[0] - exact) + 1e-12
    assert abs(vals[-1] - exact) < 2e-3 / r


def test_cor2_needs_common_compact():
    """Без спільного компакта: φₙ = шапочка радіуса n²/n → 0 рівномірно, а ∫φₙ dx = n → ∞
    (μₙ = μ = dx)."""
    sups = [float(N.spreading_bumps(n)(0.0)) for n in (1, 10, 100)]
    ints = [
        N.integrate.quad(N.spreading_bumps(n), -(n**2), n**2, points=[0])[0] for n in (1, 10, 100)
    ]
    assert sups == pytest.approx([1.0, 0.1, 0.01])
    assert ints == pytest.approx([1.0, 10.0, 100.0], rel=1e-6)


# ── Задачі ─────────────────────────────────────────────────────────────────────


def test_task_empirical_w1():
    """Задача 1: емпірична міра рівномірної вибірки → dx на [0, 1] широко; W₁ ~ c/√n з
    E W₁·√n → √(π/32)·… ≈ 0.31–0.36 (середнє за 60 вибірками)."""
    rng = np.random.default_rng(1)
    scaled = [
        np.mean([N.w1_to_uniform(rng.random(n)) for _ in range(60)]) * math.sqrt(n)
        for n in (100, 10000)
    ]
    assert all(0.25 < s < 0.42 for s in scaled)
    assert N.w1_to_uniform(np.array([0.5])) == pytest.approx(0.25)
    assert N.w1_to_uniform(np.linspace(0.5 / 1000, 1 - 0.5 / 1000, 1000)) == pytest.approx(1 / 4000)


def test_task_polya_quadrature():
    """Задача 2 (теорема Пойа як Банах — Штейнгауз): Ньютон — Котес точний на сталих (Σw = 2), але
    Σ|w| → ∞, і на функції Рунге похибка росте; у Гаусса Σ|w| = 2 і похибка → 0."""
    nc = {n: N.newton_cotes_atoms(n) for n in (4, 12, 20, 24)}
    assert all(sum(a.values()) == pytest.approx(2.0, abs=1e-9) for a in nc.values())
    norms = [N.norm_atomic(a) for a in nc.values()]
    assert norms[0] == pytest.approx(2.0) and norms[-1] > 1e4
    assert all(b > a for a, b in itertools.pairwise(norms[1:]))
    err_nc = abs(N.apply_atomic(nc[24], N.runge) - N.RUNGE_INTEGRAL)
    err_g = abs(N.apply_atomic(N.gauss_atoms(32), N.runge) - N.RUNGE_INTEGRAL)
    assert err_nc > 10 and err_g < 1e-5
    assert N.norm_atomic(N.gauss_atoms(32)) == pytest.approx(2.0)


def test_task_newton_cotes_exact_weights():
    """Сімпсон (n = 2): ваги 1/3, 4/3, 1/3 на [−1, 1]; n = 8 — перший від'ємний коефіцієнт."""
    from fractions import Fraction

    assert N.newton_cotes_weights(2) == [Fraction(1, 3), Fraction(4, 3), Fraction(1, 3)]
    assert min(N.newton_cotes_weights(8)) < 0 <= min(N.newton_cotes_weights(6))


@pytest.mark.parametrize("eps", [0.5, 0.05, 0.005])
def test_task_mollifier(eps):
    """Задача 4: ρ_ε dx → δ₀ широко; для L-ліпшицевої φ |∫φρ_ε − φ(0)| ≤ Lε∫|x|ρ/ε… = Lε/3 (рівність на |x|), а для
    φ = √|x| похибка ~ √ε (не ліпшицева — повільніше)."""

    def lip(x):
        return abs(x - 0.3 * eps) + 0.5 * math.sin(x)

    assert abs(N.mollifier_apply(lip, eps) - lip(0.0)) <= 1.5 * eps / 3 + 1e-12
    assert N.mollifier_apply(abs, eps) == pytest.approx(eps / 3)
    err = N.mollifier_apply(N.sqrt_bump, eps)
    assert err == pytest.approx((8 / 15) * math.sqrt(eps), rel=1e-6)


# ── Частина 2. Теорема 66: частинні відображення (с. 645–646) ────────────────────────────────


def _sin_xy(x, y):
    return np.sin(x * y)


@settings(max_examples=30, deadline=None)
@given(st.floats(-3.0, 3.0))
def test_thm66_uniform_on_compact(b):
    xs = np.linspace(0.0, 1.0, 401)
    gaps = [N.partial_sup_distance(_sin_xy, b + h, b, xs) for h in (0.1, 0.01, 0.001)]
    assert gaps[0] >= gaps[1] >= gaps[2]
    assert gaps[2] <= 0.001 + 1e-12  # |sin(xy) − sin(xb)| ≤ |x||y − b| ≤ |y − b|


def test_thm66_needs_compact_a():
    # A = [0, ∞) не компактна: sup |sin(xy) − sin(xb)| не прямує до 0 при y → b.
    for h in (0.1, 0.01, 0.001):
        xs = np.linspace(0.0, 4.0 / h, 40001)
        assert N.partial_sup_distance(_sin_xy, 1.0 + h, 1.0, xs) > 1.9


# ── Теорема 67 і приклади 1₂, 2: збіжність до δ (с. 646–651) ─────────────────────────────────


def _test_phi(x):
    return math.cos(x) * math.exp(-x * x)


@pytest.mark.parametrize(
    ("f", "support"),
    [(N.gauss_density, None), (N.cauchy_density, None), (N.box_density, (0.0, 1.0))],
)
def test_example2_dilations_to_dirac(f, support):
    errs = [abs(N.dilation_apply(f, k, _test_phi, support) - 1.0) for k in (1, 10, 100)]
    assert errs[0] > errs[1] > errs[2]
    assert errs[2] < 0.02


def test_example1_2_lebesgue_fails():
    # pₙ → 0 у кожній точці, але ∫pₙ dx = 1: маса не зникає, а збирається в δ.
    for n in (1, 10, 1000):
        assert n * N.box_density(n / (2 * n)) == n  # pₙ(1/(2n)) = n·χ(1/2) = n
        assert N.box_power_mass(1.0, n) == 1.0
    assert all(N.box_density(np.array([x * k for k in (1000, 10**6)])).sum() == 0 for x in (0.5, 2))
    # виноска: n^α при α > 1 — маси n^{α−1} → ∞, широкої збіжності немає.
    assert N.box_power_mass(2.0, 10**6) == 10**6


def test_remark_local_norm_tends_to_2():
    norms = [N.local_norm_dilation(N.gauss_density, k, 1.0) for k in (1, 10, 100)]
    assert norms[0] < norms[1] < 2.0 + 1e-12
    assert norms[2] == pytest.approx(2.0, abs=1e-9)


def test_thm67_needs_positivity():
    # ∫_V dμₙ = 1 для μₙ = n(δ_{1/n} − δ₀) + δ₀, але μₙ(φ) → φ′(0) + φ(0).
    def phi(x):
        return math.sin(x) + 1.0

    assert N.signed_dipole_apply(phi, 10**5) == pytest.approx(2.0, abs=1e-4)
    for n in (10, 100):
        atoms = {1.0 / n: float(n), 0.0: 1.0 - n}
        assert sum(atoms.values()) == pytest.approx(1.0)


# ── Теорема 68: многочлени Ландау (с. 651–652) ───────────────────────────────────────────────


def _tent(x):
    return max(0.0, 1.0 - abs(x))


@pytest.mark.parametrize("n", [10, 100, 1000])
def test_thm68_landau_to_dirac(n):
    e = n**0.25
    assert np.all(N.landau_poly(np.linspace(-3, 3, 61), 2 * (n // 2), e) >= 0)  # парне n
    assert abs(N.landau_apply(_tent, n, e, 1.0) - 1.0) <= 1.0 / e


def test_thm68_needs_e_over_sqrt_n_to_0():
    # eₙ = 2√n: на носії [−2, 2] множник (1 − 2x²)ⁿ вибухає, інтеграли → ∞.
    def phi(x):
        return max(0.0, 1.0 - abs(x - 1.8) / 0.2)

    vals = [N.landau_apply(phi, n, 2 * math.sqrt(n), 2.0) for n in (10, 20, 40)]
    assert vals[0] < vals[1] < vals[2]
    assert vals[2] > 1e20


@settings(max_examples=60, deadline=None)
@given(st.floats(0.0, 0.999), st.integers(1, 200))
def test_thm68_log_bound(u, n):
    lhs, rhs = N.one_minus_pow_bound(u, n)
    assert lhs <= rhs * (1 + 1e-12)


# ── Вузька збіжність: теореми 69–71 (с. 652–656) ─────────────────────────────────────────────


def test_narrow_implies_wide_not_conversely():
    # δ_{aₙ}, aₙ → ∞: широко → 0, але φ ≡ 1 дає 1, тож вузько не → 0.
    for n in (10, 100):
        mu = N.dirac(float(n))
        assert N.apply_atomic(mu, N.bump(0.0, 3.0)) == 0.0
        assert N.apply_bounded_atomic(mu, lambda x: 1.0) == 1.0


def test_thm69_unbounded_norms_not_narrow():
    # n·δₙ широко → 0, але ‖μₙ‖ = n необмежені — отже вузько не збігається (теорема 69).
    for n in (10, 100, 1000):
        mu = {float(n): float(n)}
        assert N.apply_atomic(mu, N.bump(0.0, 3.0)) == 0.0
        assert N.norm_atomic(mu) == n


@pytest.mark.parametrize("frac", [0.25, 0.5, 0.9])
def test_thm71_mass_escapes(frac):
    for n in (10, 100):
        mu = N.escaping_mass(n, frac)
        assert N.apply_atomic(mu, N.bump(0.0, 3.0)) == pytest.approx(
            (1 - frac) * N.bump(0.0, 3.0)(0)
        )
        assert N.norm_atomic(mu) == pytest.approx(1.0)
    # ‖μₙ‖ = 1 ≠ 1 − frac = ‖μ‖: умова теореми 71 порушена, і справді φ ≡ 1 розрізняє.
    assert N.apply_bounded_atomic(N.escaping_mass(10**6, frac), lambda x: 1.0) != 1 - frac


@settings(max_examples=40, deadline=None)
@given(st.integers(5, 400))
def test_thm71_binomial_narrow(n):
    # Стандартизований біноміальний розподіл: ≥ 0, повна маса 1 = ‖N(0,1)‖, широка збіжність
    # (Муавр — Лаплас) ⇒ вузька: перевіряємо на обмеженій неперервній φ = arctg без компактного носія.
    p = 0.5
    s = math.sqrt(n * p * (1 - p))
    from scipy.stats import binom

    k = np.arange(n + 1)
    lhs = float(np.sum(binom.pmf(k, n, p) * np.arctan((k - n * p) / s + 0.5)))
    xs = np.linspace(-10, 10, 20001)
    rhs = float(
        np.trapezoid(np.arctan(xs + 0.5) * np.exp(-xs * xs / 2), xs) / math.sqrt(2 * math.pi)
    )
    assert abs(lhs - rhs) <= 1.5 / math.sqrt(n)


def test_thm71_needs_positivity():
    # Знакозмінні μₙ = δₙ − δ_{n+1}: широко → 0, ∫dμₙ = 0 = ∫d0, але φ(x) = cos πx дає 2(−1)ⁿ.
    vals = [
        N.apply_bounded_atomic({float(n): 1.0, float(n + 1): -1.0}, lambda x: math.cos(math.pi * x))
        for n in (10, 11, 12)
    ]
    assert vals == pytest.approx([2.0, -2.0, 2.0])


def test_thm71_cutoff_properties():
    alpha = N.thm71_cutoff(1.0, 2.0)
    xs = np.linspace(-3, 3, 601)
    a = alpha(xs)
    assert np.all((a >= 0) & (a <= 1))
    assert np.all(a[np.abs(xs) <= 1] == 1) and np.all(a[np.abs(xs) >= 2] == 0)


def test_thm70_cor2_needs_null_boundary():
    # δ_{1/n} → δ₀ вузько; A = (0, 1], μ(∂A) = δ₀({0}) = 1 ≠ 0: μₙ(A) = 1, μ(A) = 0.
    for n in (10, 100):
        assert N.mass_on(N.dirac(1.0 / n), lambda x: 0 < x <= 1) == 1.0
    assert N.mass_on(N.dirac(0.0), lambda x: 0 < x <= 1) == 0.0


# ── Теорема 72: рівномірність по компакту T; характеристичні функції (с. 656–657) ──────────


def test_thm72_char_functions_uniform_on_compact():
    errs = [N.char_sup_error(n, 3.0) for n in (10, 100, 1000)]
    assert errs[0] > errs[1] > errs[2]
    assert errs[2] < 1e-3


def test_thm72_needs_compact_t():
    # Для гратчастого біноміального φₙ періодична з періодом 2πσ: на всій прямій sup не → 0.
    for n in (10, 100, 1000):
        s = math.sqrt(n * 0.25)
        assert abs(N.binomial_char(2 * math.pi * s, n)) == pytest.approx(1.0)


# ── Задачі (частина 2) ───────────────────────────────────────────────────────────────────────


def _step(t):
    return 1.0 if t > 0 else 0.0


def test_task_poisson_kernel():
    # Ядро Коші = ядро Пуассона: u(x, y) гармонічне, u → φ при y → 0 (у точках неперервності).
    assert N.poisson_extension(_step, 1.0, 1.0) == pytest.approx(0.5 + math.atan(1.0) / math.pi)
    errs = [abs(N.poisson_extension(_step, 0.5, y) - 1.0) for y in (0.5, 0.05, 0.005)]
    assert errs[0] > errs[1] > errs[2]
    assert errs[2] < 0.01
    assert N.poisson_extension(_step, 0.0, 0.001) == pytest.approx(0.5)  # точка розриву: середнє


def test_task_landau_weierstrass():
    # Pₙ ∗ φ — многочлен степеня 2n, і він рівномірно наближає неперервну φ на [−1/2, 1/2].
    def phi(y):
        return abs(y) if abs(y) <= 0.5 else max(0.0, 1.0 - abs(y))

    xs = np.linspace(-0.5, 0.5, 21)
    errs = []
    for n in (20, 200):
        e = n**0.4
        approx = N.landau_convolve(phi, n, e, xs, 1.0)
        errs.append(float(np.max(np.abs(approx - np.array([phi(x) for x in xs])))))
    assert errs[1] < errs[0] < 0.3
