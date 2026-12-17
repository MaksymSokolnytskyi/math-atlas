"""Шварц, гл. IV §2 (частина 4) — комплексні й дійсні міри (34)–(40), додатні міри (39₂),
(39₇), решітки, теорема 18 (μ⁺, μ⁻, |μ|, повна решітка), абсолютна мажоранта (42)."""

from __future__ import annotations

import itertools

import numpy as np
from hypothesis import given, settings
from hypothesis import strategies as st

from mathkit.core import radon as R

FAST = settings(max_examples=25, deadline=None)


def _mu_complex():
    return R.atomic([0.2, 0.7], [1 + 2j, -0.5j]) + R.lebesgue(
        lambda x: np.exp(1j * 3 * np.asarray(x))
    )


def _phi_complex():
    return R.TestFn((0.0, 0.3, 0.6, 1.0), (0.0, 1 - 1j, 0.5 + 2j, 0.0))


# ── (34)–(39): спряжена міра, дійсна й уявна частини ─────────────────────


def test_conjugate_measure_formula35():
    mu, phi = _mu_complex(), _phi_complex()
    mb = R.conj_measure(mu)
    phib = R.TestFn(phi.xs, tuple(np.conj(phi.vals)))
    assert np.isclose(mb(phi), np.conj(mu(phib)))  # μ̄(φ) = conj μ(φ̄)
    assert np.isclose(R.conj_measure(mb)(phi), mu(phi))  # інволюція


def test_conjugation_semilinear_formula37():
    mu, phi = _mu_complex(), _phi_complex()
    k = 2 - 3j
    assert np.isclose(R.conj_measure(k * mu)(phi), np.conj(k) * R.conj_measure(mu)(phi))


def test_real_imag_parts_formula38():
    mu, phi = _mu_complex(), _phi_complex()
    m1, m2 = R.re_im_parts(mu)
    assert np.isclose(m1(phi) + 1j * m2(phi), mu(phi))
    real_phi = R.TestFn((0.0, 0.4, 1.0), (0.0, 1.0, 0.0))
    assert abs(np.imag(m1(real_phi))) < 1e-12 and abs(np.imag(m2(real_phi))) < 1e-12


def test_real_measure_criterion34():
    # μ дійсна ⇔ μ(φ̄) = conj μ(φ) для комплексних φ
    mu_real = R.atomic([0.1], [2.0]) + R.lebesgue(np.cos)
    phi = _phi_complex()
    phib = R.TestFn(phi.xs, tuple(np.conj(phi.vals)))
    assert np.isclose(mu_real(phib), np.conj(mu_real(phi)))
    mu = _mu_complex()
    assert not np.isclose(mu(phib), np.conj(mu(phi)))


def test_example_p480_discontinuous_imaginary_part():
    # p = 1 + i·χ_{0,5}: p не дійсна, але міра p dx дійсна (= Re p dx)
    mu = R.lebesgue(lambda x: 1 + 1j * (np.asarray(x) == 0.5))
    for phi in (
        R.TestFn((0.0, 0.5, 1.0), (0.0, 1.0, 0.0)),
        R.TestFn((0.2, 0.5, 0.9), (0.0, 3.0, 0.0)),
    ):
        v = mu(phi)
        assert abs(np.imag(v)) < 1e-12


# ── додатні міри ───────────────────────────────────────────────────


@FAST
@given(st.lists(st.complex_numbers(max_magnitude=3), min_size=5, max_size=5))
def test_positive_abs_inequality39_2(vals):
    # μ ≥ 0, комплексна φ: |μ(φ)| ≤ μ(|φ|)
    mu = R.atomic([0.15, 0.55], [0.7, 1.3]) + R.lebesgue(lambda x: 1 + np.asarray(x) ** 2)
    xs = (0.0, 0.25, 0.5, 0.75, 1.0)
    vals = [0j, *vals[1:4], 0j]
    phi = R.TestFn(xs, tuple(vals))
    absphi_vals = np.abs(phi(np.linspace(0, 1, 2001)))
    grid = np.linspace(0, 1, 2001)
    mu_abs = R.apply_fn(mu, lambda x: np.interp(x, grid, absphi_vals), 0.0, 1.0, xs)
    assert abs(mu(phi)) <= mu_abs + 1e-6


def test_positive_norm39_7():
    # для μ ≥ 0: ‖μ‖_K = sup_{0≤φ≤1, φ∈𝒞_K} μ(φ); на K = [0, 1] — 2 + e − 1, sup не досягається
    mu = R.atomic([0.3], [2.0]) + R.lebesgue(np.exp)
    target = 2 + np.e - 1
    vals = [mu(R.plateau(0.0, 1.0, d)) for d in (0.2, 0.05, 0.01, 0.001)]
    assert all(v < target for v in vals)
    assert all(a < b for a, b in itertools.pairwise(vals))
    assert target - vals[-1] < 0.01


def test_positivity_criterion_p481():
    # c ≥ 0, p ≥ 0 ⇒ μ ≥ 0; якщо p(a) < 0 у точці неперервності — є φ ≥ 0 з μ(φ) < 0
    mu = R.lebesgue(lambda x: np.sin(4 * np.asarray(x)))
    phi = R.TestFn((0.9, 1.1, 1.3), (0.0, 1.0, 0.0))  # біля x = 1,1: sin(4,4) < 0
    assert mu(phi) < 0
    mu2 = R.atomic([0.5], [-0.01]) + R.lebesgue(lambda x: 1.0 + 0 * np.asarray(x))
    assert mu2(R.tent(0.5, 0.001)) < 0  # від'ємний атом виявляє вузький намет


# ── теорема 18: μ⁺, μ⁻, |μ| ─────────────────────────────────────────


def _mu_real():
    return R.atomic([0.2, 0.6], [1.5, -0.8]) + R.lebesgue(
        lambda x: np.cos(2 * np.pi * np.asarray(x)), kinks=(0.25, 0.75)
    )


def test_jordan_decomposition_and_norm41_2():
    mu = _mu_real()
    mp, mm = R.jordan(mu)
    phi = R.TestFn((-0.1, 0.1, 0.5, 0.9, 1.1), (0.0, 1.0, 0.3, 0.8, 0.0))
    assert np.isclose(mp(phi) - mm(phi), mu(phi), atol=1e-9)
    # (41₂): ‖μ‖ = ‖μ⁺‖ + ‖μ⁻‖ = ‖|μ|‖
    n = R.norm_formula(mu, -1, 2)
    assert np.isclose(n, R.norm_formula(mp, -1, 2) + R.norm_formula(mm, -1, 2), atol=1e-8)
    assert np.isclose(n, R.norm_formula(R.abs_measure(mu), -1, 2), atol=1e-8)


def test_mu_plus_as_supremum41():
    # μ⁺(φ) = sup_{0≤ψ≤φ} μ(ψ): свідки ψ_n наближають знизу
    mu = _mu_real()
    phi = R.plateau(-0.2, 1.2, 0.1)
    target = R.jordan(mu)[0](phi)
    prev = -np.inf
    for n, r in ((5, 0.05), (50, 0.01), (500, 0.002)):
        psi = R.plus_witness(mu, phi, n, r)
        val = R.apply_fn(mu, psi, -0.3, 1.3, (0.2, 0.6, 0.25, 0.75))
        assert val <= target + 1e-9
        assert val >= prev - 1e-9
        prev = val
    assert target - prev < 0.01


def test_sup_is_not_pointwise_max():
    # (sup(μ, 0))(φ) ≠ sup(μ(φ), 0): μ = δ₀ − δ₁, φ ≡ 1 біля обох
    mu = R.dirac(0.0) - R.dirac(1.0)
    phi = R.plateau(-0.5, 1.5, 0.2)
    assert R.jordan(mu)[0](phi) == 1.0
    assert max(mu(phi), 0.0) == 0.0


def test_abs_measure41_3():
    # |μ|(φ) = sup_{|ψ|≤φ} μ(ψ) ≥ |μ(φ)| і |μ(φ)| ≤ |μ|(|φ|)
    mu = _mu_real()
    phi = R.TestFn((0.0, 0.5, 1.0), (0.0, 1.0, 0.0))
    assert abs(mu(phi)) <= R.abs_measure(mu)(phi) + 1e-12


# ── повна решітка ───────────────────────────────────────────────────


def test_complete_lattice_sup_of_trapezoids():
    # fₙ — трапеції ↑ χ_[−1,1]: у 𝒞(ℝ) супремуму немає (χ розривна),
    # а міри fₙ dx мають супремум χ_[−1,1] dx: μ₀(φ) = sup μ_J(φ) = ∫_{−1}^{1} φ
    def f(n):
        return lambda x: np.clip(n * (1 - np.abs(np.asarray(x))), 0.0, 1.0)

    phi = R.TestFn((-2.0, 0.0, 2.0), (0.0, 1.0, 0.0))
    vals = [
        R.lebesgue(f(n), kinks=(-1.0, -1 + 1 / n, 1 - 1 / n, 1.0))(phi) for n in (1, 4, 16, 64, 256)
    ]
    assert all(a <= b + 1e-12 for a, b in itertools.pairwise(vals))
    exact = R.lebesgue(lambda x: (np.abs(np.asarray(x)) <= 1) * 1.0, kinks=(-1.0, 1.0))(phi)
    assert np.isclose(exact, 1.5) and exact - vals[-1] < 0.01


def test_family_not_majorized():
    # δ_{1/n} на ℝ: мажоранта мала б ν(φ) ≥ Σφ(1/n) = ∞ для φ ≥ 0 з φ(0) > 0
    phi = R.tent(0.0, 0.5)
    partial = [sum(phi(1 / k) for k in range(1, n)) for n in (10, 100, 1000)]
    assert partial[-1] > 400


def test_sup_two_measures_density():
    p1 = lambda x: np.sin(np.asarray(x))  # noqa: E731
    p2 = lambda x: np.cos(np.asarray(x))  # noqa: E731
    sup = R.sup_family_density([p1, p2])
    phi = R.plateau(0.0, 3.0, 0.2)
    v = R.lebesgue(sup, kinks=(np.pi / 4,))(phi)
    assert v >= R.lebesgue(p1)(phi) - 1e-12 and v >= R.lebesgue(p2)(phi) - 1e-12


# ── абсолютна мажоранта (42) ────────────────────────────────────────


def test_absolute_majorant_vector_density():
    # p⃗ = (cos x, sin x): ‖μ⃗(φ)‖ ≤ ∫‖p⃗‖φ = ∫φ для φ ≥ 0 (найменша мажоранта ‖p⃗‖dx)
    def p(x):
        x = np.asarray(x, dtype=float)
        return np.stack([np.cos(x), np.sin(x)], -1)

    rng = np.random.default_rng(1)
    for _ in range(10):
        vals = np.r_[0, rng.uniform(0, 1, 5), 0]
        phi = R.TestFn(tuple(np.linspace(0, 2 * np.pi, 7)), tuple(vals))
        v = R.vector_density_apply(p, phi)
        lam = R.lebesgue(lambda x: 1.0 + 0 * np.asarray(x))(phi)
        assert np.linalg.norm(v) <= lam + 1e-9


@given(st.floats(1.0, 1e4))
def test_identity_measure_no_majorant(m):
    # μ⃗(φ) = φ ∈ 𝒞([0, 1]): кандидат λ = M·dx не мажорує — n неперетинних наметів висоти 1
    n = int(m) + 1
    r = 1 / (2 * n)
    lam_alpha = m * r  # λ(αᵢ) = M·∫намет = M·r
    assert lam_alpha < 1  # а ‖μ⃗(αᵢ)‖ = |||αᵢ||| = 1


# ── задачі ───────────────────────────────────────────────────────


def test_task8_charges_jordan():
    # μ = 3δ_{0,2} − 2δ_{0,7} + sin(2πx)·1_[0,1] dx: Q⁺ = 3 + 1/π, Q⁻ = 2 + 1/π, ‖μ‖ = 5 + 2/π, Q = 1
    mu = R.atomic([0.2, 0.7], [3.0, -2.0]) + R.lebesgue(
        lambda x: np.sin(2 * np.pi * np.asarray(x)) * ((np.asarray(x) >= 0) & (np.asarray(x) <= 1)),
        kinks=(0.0, 0.5, 1.0),
    )
    mp, mm = R.jordan(mu)
    one = lambda x: np.ones_like(np.asarray(x, dtype=float))  # noqa: E731
    qp = R.extend_apply(mp, one, (0.0, 1.0), 0.1, (0.0, 0.5, 1.0))
    qm = R.extend_apply(mm, one, (0.0, 1.0), 0.1, (0.0, 0.5, 1.0))
    q = R.extend_apply(mu, one, (0.0, 1.0), 0.1, (0.0, 0.5, 1.0))
    assert np.isclose(qp, 3 + 1 / np.pi, atol=1e-8) and np.isclose(qm, 2 + 1 / np.pi, atol=1e-8)
    assert np.isclose(q, 1.0, atol=1e-8)
    assert np.isclose(R.norm_formula(mu, -1, 2), 5 + 2 / np.pi, atol=1e-8)


def test_task9_total_variation_gaussians():
    # TV(N(0,1), N(1,1)) = (P − Q)⁺(1) = ½‖P − Q‖ = 2Φ(½) − 1
    from scipy.stats import norm

    p = lambda x: norm.pdf(np.asarray(x))  # noqa: E731
    q = lambda x: norm.pdf(np.asarray(x) - 1)  # noqa: E731
    diff = R.lebesgue(lambda x: p(x) - q(x), kinks=(0.5,))
    plus, minus = R.jordan(diff)
    one = lambda x: np.ones_like(np.asarray(x, dtype=float))  # noqa: E731
    tv_plus = R.extend_apply(plus, one, (-12.0, 13.0), 0.5, (0.5,))
    tv_minus = R.extend_apply(minus, one, (-12.0, 13.0), 0.5, (0.5,))
    exact = 2 * norm.cdf(0.5) - 1
    assert np.isclose(tv_plus, exact, atol=1e-8) and np.isclose(tv_minus, exact, atol=1e-8)
    assert np.isclose(R.norm_formula(diff, -12, 13) / 2, exact, atol=1e-8)
