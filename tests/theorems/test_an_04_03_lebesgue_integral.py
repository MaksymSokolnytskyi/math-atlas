"""an.04.03, частина 3 (с. 520–533): інтеграл Лебега — верхній інтеграл, теореми 24–32."""

import itertools
import math

import numpy as np
import pytest
from hypothesis import given, settings
from hypothesis import strategies as st

from mathkit.core import lebesgue_integral as I
from mathkit.core import radon as R
from mathkit.core import riemann as Rm

# ── (IV, 3; 14) і (IV, 3; 15) ─────────────────────────────────────────────────


@settings(max_examples=60, deadline=None)
@given(
    st.lists(
        st.tuples(st.floats(-5, 5), st.floats(-5, 5), st.floats(0, 3, allow_nan=False)),
        min_size=1,
        max_size=8,
    )
)
def test_vector_step_integral_estimate_iv_3_15(parts):
    vals = [np.array([u, v]) for u, v, _ in parts]
    ms = [m for *_, m in parts]
    J = I.step_integral(vals, ms)
    norm_int = sum(np.linalg.norm(v) * m for v, m in zip(vals, ms, strict=True))
    sup = max(np.linalg.norm(v) for v in vals)
    assert np.linalg.norm(J) <= norm_int + 1e-9 <= sup * sum(ms) + 2e-9


def test_step_integral_independent_of_decomposition():
    # f = 2 на [0, 1[, 5 на [1, 3[; розбиття [0,1[ ∪ [1,2[ ∪ [2,3[ — те саме число
    assert I.step_integral([2, 5], [1, 2]) == I.step_integral([2, 5, 5], [1, 1, 1]) == 12


def test_step_integral_mixed_measure_half_open():
    mu = R.lebesgue() + R.dirac(1.0, 0.5)
    # f = 3 на [0, 1[, 4 на [1, 2[: атом у 1 належить другому етажу
    m1, m2 = I.half_open_measure(mu, 0, 1, -1), I.half_open_measure(mu, 1, 2, -1)
    assert (m1, m2) == pytest.approx((1.0, 1.5))
    assert I.step_integral([3, 4], [m1, m2]) == pytest.approx(3 + 6)


# ── верхній інтеграл: зрізки f_(M,K) ──────────────────────────────────────────


def test_truncations_increase_to_upper_integral():
    f = lambda x: 1 / np.sqrt(x)  # noqa: E731
    Ms = [1, 4, 16, 64, 256]
    vals = I.truncated_integrals(f, Ms, [(0, 1)] * 5, points=[1 / M**2 for M in Ms])
    assert all(a <= b + 1e-9 for a, b in itertools.pairwise(vals))
    assert vals == pytest.approx([I.sqrt_truncated_exact(M) for M in Ms], abs=1e-6)
    assert 2 - vals[-1] < 5e-3


def test_harmonic_upper_integral_infinite_though_finite_everywhere():
    f = lambda x: 1 / x  # noqa: E731
    Ms = [10, 100, 1000]
    vals = I.truncated_integrals(f, Ms, [(0, 1)] * 3, points=[1 / M for M in Ms])
    assert vals == pytest.approx([I.harmonic_truncated_exact(M) for M in Ms], rel=1e-6)
    assert vals[-1] - vals[0] == pytest.approx(math.log(100), rel=1e-6)


def test_truncation_order_independent_of_M_K_sequence():
    """Зауваження с. 521: межа ∫ f_(Mₙ,Kₙ) не залежить від того, як Mₙ, Kₙ ростуть."""
    f = lambda x: np.exp(-np.abs(x)) / np.sqrt(np.abs(x) + 1e-300)  # noqa: E731
    exact = 2 * math.sqrt(math.pi)  # ∫ e^(−|x|) |x|^(−1/2) dx = 2Γ(1/2)
    a = I.truncated_integrals(f, [1e4], [(-40, 40)], points=[0, -1e-8, 1e-8])[0]
    b = I.truncated_integrals(f, [1e3], [(-60, 60)], points=[0, -1e-6, 1e-6])[0]
    assert a == pytest.approx(exact, rel=2e-2) and b == pytest.approx(exact, rel=4e-2)


# ── теорема 24 і наслідок; теорема 25 ─────────────────────────────────────────


def test_thm31_riemann_upper_exceeds_lebesgue_dirichlet():
    # 1_ℚ = 0 м. в.: верхній інтеграл Лебега 0, верхня сума Дарбу (Ріман) = 1 — теорема 31 1°
    cuts = Rm.uniform_cuts(0, 1, 64)
    upper, lower = Rm.darboux(lambda x: 0.0, cuts, sup_inf=Rm.dirichlet_sup_inf)
    assert (upper, lower) == (1, 0)


@settings(max_examples=60, deadline=None)
@given(
    st.lists(st.floats(0, 10), min_size=4, max_size=4),
    st.lists(st.floats(0, 10), min_size=4, max_size=4),
    st.floats(0, 5),
)
def test_thm25_monotone_additive_homogeneous_on_steps(f, g, k):
    w = [0.5, 1.0, 0.25, 2.0]
    J = lambda v: I.step_integral(v, w)  # noqa: E731
    assert J([a + b for a, b in zip(f, g, strict=True)]) == pytest.approx(J(f) + J(g))
    assert J([k * a for a in f]) == pytest.approx(k * J(f))
    big = [max(a, b) for a, b in zip(f, g, strict=True)]
    assert J(f) <= J(big) + 1e-9


# ── теорема 26: Маркова ───────────────────────────────────────────────────────


@settings(max_examples=80, deadline=None)
@given(
    st.lists(st.floats(0, 100), min_size=1, max_size=12),
    st.floats(0.01, 120),
)
def test_thm26_markov_iv_3_19(vals, t):
    w = np.linspace(0.1, 1.0, len(vals))
    lhs, rhs = I.markov_check(np.array(vals), w, t)
    assert lhs <= rhs + 1e-9


def test_thm26_markov_extremal_attains():
    t, m = I.markov_extremal(10.0)
    lhs, rhs = I.markov_check(np.array([t, 0.0]), np.array([m, 5.0]), t)
    assert lhs == pytest.approx(rhs) == pytest.approx(1.0)


def test_thm26_zero_integral_forces_zero_ae():
    # μ{f ≥ 1/k} ≤ k ∫ f — якщо ∫ f = 0, то всі шари порожні за мірою
    vals, w = np.array([0.0, 3.0, 0.0]), np.array([1.0, 0.0, 2.0])
    for k in (1, 10, 1000):
        lhs, rhs = I.markov_check(vals, w, 1 / k)
        assert rhs == 0 and lhs == 0


# ── суми Лебега і «пиріг шарів» ───────────────────────────────────────────────


def test_lebesgue_sums_squeeze_integral():
    xs = np.linspace(0, 1, 200_001)
    w = np.full_like(xs, 1 / len(xs))
    f = xs**2
    for m in (4, 16, 64):
        lo, hi = I.lebesgue_sums(f, w, np.linspace(0, 1 + 1e-12, m + 1))
        assert lo <= 1 / 3 + 1e-4 and hi >= 1 / 3 - 1e-4
        assert hi - lo <= 1 / m + 1e-9


def test_lebesgue_sums_work_for_everywhere_discontinuous():
    """Значення 0/1 перемішані «всюди»: будь-яка верхня сума Дарбу = 1, нижня = 0, а суми
    Лебега з рівнями 0 < 1 < 2 уже точні: нижня = 1 · μ{f = 1} = ∫ f."""
    rng = np.random.default_rng(3)
    f = (rng.random(100_000) < 0.3).astype(float)
    w = np.full(100_000, 1e-5)
    lo, hi = I.lebesgue_sums(f, w, [0, 1, 2])
    assert lo == pytest.approx(float((f * w).sum()))
    assert hi - lo == pytest.approx(float(w.sum()))  # Δt · μ(носія)


def test_layer_cake_relu_gaussian():
    # E ReLU(Z) = ∫₀^∞ P(Z > t) dt = 1/√(2π)
    surv = lambda t: 0.5 * math.erfc(t / math.sqrt(2))  # noqa: E731
    assert I.layer_cake(surv, 12.0) == pytest.approx(1 / math.sqrt(2 * math.pi), rel=1e-5)


# ── лема 2 ────────────────────────────────────────────────────────────────────


@settings(max_examples=40, deadline=None)
@given(
    st.lists(st.floats(0, 4), min_size=2, max_size=6, unique=True),
    st.floats(1e-3, 0.3),
)
def test_lemma2_ramps(vals, delta):
    cuts = list(range(len(vals) + 1))
    gamma = I.ramp_continuous(cuts, vals, delta)
    xs = np.linspace(-1, len(vals) + 1, 200_001)
    g, y = I.step_eval(cuts, vals, xs), gamma(xs)
    bad = np.abs(g - y) > 1e-12
    h = xs[1] - xs[0]
    assert bad.sum() * h <= delta + (len(cuts) + 1) * h  # 2°: γ = g поза множиною міри ≤ δ
    assert np.max(np.abs(g - y)) <= max(vals) + 1e-12  # 1°: ‖g − γ‖ ≤ M (≤ NM)
    assert y.min() >= -1e-12  # 4°: g ≥ 0 ⇒ γ ≥ 0
    # 3° для dx: ∫ γ = μ(γ) точно, а |∫g − ∫γ| ≤ δ M
    assert abs(Rm.integral(Rm.step(cuts, vals)) - np.sum(y) * h) <= delta * max(vals) + 1e-3


# ── теорема 30: побудова з покриттям ──────────────────────────────────────────


def test_thm30_cover_step_converges_to_mu_phi_mixed_measure():
    mu = R.lebesgue(lambda x: 1 + x * x) + R.dirac(0.3, 0.7) + R.dirac(-0.5, 0.2)
    phi = R.TestFn((-1.0, -0.2, 0.4, 1.0), (0.0, 1.0, -0.5, 0.0))
    exact = mu(phi)
    mass = I.half_open_measure(mu, -1.5, 1.5, -2)  # μ(V) для V ⊃ носія
    for eps in (0.2, 0.05, 0.01):
        approx = I.cover_step_integral(mu, phi, -1, 1, eps)
        assert abs(approx - exact) <= eps * mass + 1e-6


def test_thm30_cover_cells_disjoint_and_cover():
    cells, vals = I.cover_step(lambda x: np.sin(3 * np.asarray(x)), -1, 1, 0.1)
    assert all(a[1] <= b[0] + 1e-12 for a, b in itertools.pairwise(cells))
    assert cells[0][0] < -1 and cells[-1][1] > 1
    assert len(vals) == len(cells)


# ── теорема 32: L¹-наближення неперервними ────────────────────────────────────


def test_thm32_l1_not_uniform():
    f = I.indicator(0, 1)
    for d in (0.1, 0.01, 0.001):
        g = R.plateau(0, 1, d)
        assert I.l1_distance(f, g, -1, 2, points=[0, d, 1 - d, 1]) == pytest.approx(d, rel=1e-3)
        xs = np.array([0.0, 1.0])  # у кінцях |f − g| = 1 — рівномірно не наближається
        assert np.max(np.abs(f(xs) - g(xs))) == 1


# ── теорема 31: Ріман ⇒ Лебег; невласний інтеграл — ні ─────────────────────────


def test_sinc_improper_riemann_but_not_lebesgue():
    s = [I.sinc_integral(n) for n in (50, 200)]
    a = [I.sinc_abs_integral(n) for n in (50, 200)]
    assert s[-1] == pytest.approx(math.pi / 2, abs=5e-3)
    assert a[1] - a[0] == pytest.approx(2 / math.pi * math.log(4), rel=2e-2)


def test_cor2_indicator_without_compact_closure():
    # A = ∪ [k, k + 2^(−k)]: ∫ φ_A = lim μ(A ∩ Kₙ) = Σ 2^(−k) = 2
    parts = [sum(2.0**-k for k in range(n)) for n in (1, 5, 20, 50)]
    assert parts == sorted(parts) and parts[-1] == pytest.approx(2.0)


# ── задачі ────────────────────────────────────────────────────────────────────


def test_task9_clipping_optimal_level_sqrt_n():
    for n in (10**2, 10**4, 10**6):
        M = I.best_clip(n)
        assert 0.6 * math.sqrt(n) <= M <= 1.6 * math.sqrt(n)
        assert I.clipped_mse(M, n) < I.clipped_mse(10 * M, n)


def test_task9_clipped_moments_monte_carlo():
    rng = np.random.default_rng(11)
    x = rng.random(2_000_000)
    for M in (5.0, 50.0):
        v = np.minimum(x**-0.5, M)
        m1, m2 = I.clipped_moments(M)
        assert v.mean() == pytest.approx(m1, rel=5e-3)
        assert (v**2).mean() == pytest.approx(m2, rel=2e-2)


def test_task8_markov_gradient_outliers():
    rng = np.random.default_rng(5)
    for sample in (rng.exponential(1.0, 10**5), np.abs(rng.standard_cauchy(10**5)).clip(0, 50)):
        s = sample / sample.mean()  # E‖g‖ = 1
        for t in (2, 5, 10):
            assert (s >= t).mean() <= 1 / t + 1e-12
