"""an.04.04, частина 1 (с. 534–551): Єгоров, Лузін, теореми Лебега і «Фату», ряди, теорема 38."""

import math

import numpy as np
import pytest
from hypothesis import given, settings
from hypothesis import strategies as st

from mathkit.core import convergence as C
from mathkit.core import lebesgue_integral as I
from mathkit.core import measurable as F

# ── теорема 33 (Єгоров) і зауваження 1°–2° ────────────────────────────────────


@settings(max_examples=60, deadline=None)
@given(st.floats(0.01, 0.5), st.floats(1e-6, 0.5))
def test_egorov_power_uniform_off_small_set(delta, eps):
    n = C.egorov_index(delta, eps)
    assert C.egorov_power(delta, n) <= eps + 1e-15
    assert C.egorov_power(delta, n - 1) > eps or n == 1


def test_egorov_cannot_remove_null_set_only():
    """Зауваження 1°: fₙ = 1_(0,1/n) → 0, але {|fₙ| > ε} має міру 1/n > 0 для кожного n —
    рівномірної збіжності на множині повної міри немає."""
    xs = (np.arange(100_000) + 0.5) / 100_000
    for n in (10, 100, 1000):
        fn = np.where(xs < 1 / n, 1.0, 0.0)
        assert fn.mean() == pytest.approx(1 / n, rel=1e-9)
        assert fn.max() == 1.0


def test_egorov_bad_sets_decrease():
    xs = np.linspace(0, 1, 2001)
    fs = [xs**n for n in range(60)]
    f = np.where(xs < 1, 0.0, 1.0)
    sizes = [C.egorov_bad_set(fs, f, 0.1, m).mean() for m in (1, 5, 20, 50)]
    assert sizes == sorted(sizes, reverse=True) and sizes[-1] < 0.05


def test_egorov_fails_on_noncompact_moving_step():
    """Зауваження 2°: 1_[n,∞[ → 0 поточково, але {fₙ > ε} — нескінченної міри."""
    for n in (1, 10, 100):
        f = C.moving_step(n)
        assert f(n + 0.5) == 1.0 and f(n - 0.5) == 0.0
        assert I.truncated_integrals(f, [1.0], [(0, n + 1000)])[0] == pytest.approx(1000, rel=2e-3)


# ── наслідок: властивість Лузіна ──────────────────────────────────────────────


def test_lusin_for_dirichlet_via_dense_null_cover():
    """1_ℚ вимірна: прибравши відкриту множину міри ≤ δ навколо раціональних, отримаємо
    компакт K_δ, на якому 1_ℚ ≡ 0 — неперервна."""
    from mathkit.core import measure_sets as M

    qs = [float(q) for q in M.rationals(30)]
    cover = F.dense_null_cover(qs, [2.0 ** -(k + 2) for k in range(len(qs))], 0.01)
    assert M.union_length(cover) <= 0.01 + 1e-12
    assert all(any(a < q < b for a, b in cover) for q in qs)


# ── теореми 34–35: мажорована збіжність ───────────────────────────────────────


def test_example1_powers_integrals_to_zero():
    for n in (1, 10, 100, 1000):
        val = I.truncated_integrals(lambda x, n=n: x**n, [2.0], [(0, 1)])[0]
        assert val == pytest.approx(1 / (n + 1), rel=1e-6)


@pytest.mark.parametrize("alpha", [0.3, 0.9, 1.0, 1.5])
def test_example2_spike_integrals(alpha):
    vals = [C.spike_integral(alpha, n) for n in (10, 100, 1000)]
    if alpha < 1:
        assert vals[-1] < vals[0] and vals[-1] < 0.6
    elif alpha == 1:
        assert vals == [1.0, 1.0, 1.0]
    else:
        assert vals[-1] > vals[0]
    for n in (10, 100):  # поточково → 0
        assert C.spike(alpha, n)(0.5) == 0.0


def test_example2_envelope_integrable_iff_alpha_lt_1():
    a = [C.spike_envelope_integral(0.5, t) for t in (10**3, 10**5)]
    b = [C.spike_envelope_integral(1.0, t) for t in (10**3, 10**5)]
    assert a[1] - a[0] < 0.07  # збігається
    assert b[1] - b[0] == pytest.approx(math.log(100), rel=0.02)  # гармонічний ряд


# ── теорема 36 («Фату» = монотонна збіжність) і наслідки ──────────────────────


def test_monotone_convergence_sqrt():
    Ms = [1, 2, 4, 8, 16, 32]
    vals = [I.sqrt_truncated_exact(M) for M in Ms]
    assert vals == sorted(vals) and 2 - vals[-1] == pytest.approx(1 / 32)


def test_cor4_positive_series_swap_dilog():
    assert C.dilog_series(200_000) == pytest.approx(math.pi**2 / 6, abs=1e-5)
    assert C.dilog_quad() == pytest.approx(math.pi**2 / 6, rel=1e-8)


# ── теорема 37 ────────────────────────────────────────────────────────────────


def test_thm37_rational_spikes_finite_ae():
    from mathkit.core import measure_sets as M

    rs = [float(q) for q in M.rationals(40)]
    bound = sum(2.0**-n * C.spike_term_integral(r) for n, r in enumerate(rs))
    assert bound <= 2 * 2 * math.sqrt(2) + 1e-9  # Σ 2^(−n) · 2√2
    rng = np.random.default_rng(1)
    x = rng.random(20_000)
    s = C.rational_spikes(rs, x)
    assert np.isfinite(s).all() and s.mean() <= bound * 1.1
    # необмежена поблизу кожного rₙ
    for r in rs[:5]:
        assert C.rational_spikes(rs, np.array([r + 1e-8]))[0] > 1e3 * 2.0 ** -rs.index(r)


# ── теорема 38 і «друкарська машинка» ─────────────────────────────────────────


def test_typewriter_l1_to_zero_but_nowhere_convergent():
    arcs = C.harmonic_arcs(3000)
    assert [b - a for a, b in arcs[:3]] == pytest.approx([1 / 2, 1 / 3, 1 / 4])
    for x in (0.1, 0.37, 0.9):
        hits = C.typewriter_hits(x, 3000)
        assert len(hits) >= 5  # f_n(x) = 1 нескінченно часто (H_n ≈ ln n ≈ 8 обертів)


def test_typewriter_subsequence_converges_off_c():
    c = 0.5
    sub = C.typewriter_subsequence(c, 5000)
    arcs = C.harmonic_arcs(5000)
    for x in (0.1, 0.49, 0.8):
        tail = [C.on_arc(x, arcs[p - 1]) for p in sub[3:]]
        assert not any(tail)


# ── задачі ────────────────────────────────────────────────────────────────────


@pytest.mark.parametrize("t", [0.0, 0.7, 1.5, 3.0])
def test_task_gaussian_fourier_by_differentiation(t):
    assert C.gauss_fourier(t) == pytest.approx(C.gauss_fourier_exact(t), rel=1e-7)
    assert C.gauss_fourier_derivative(t) == pytest.approx(
        -t / 2 * C.gauss_fourier_exact(t), abs=1e-8
    )


def test_task_threshold_loss_grad_exchange_fails():
    rng = np.random.default_rng(0)
    xs = rng.random(1_000_000)
    for h in (0.1, 0.01):
        fd, pointwise, sup = C.threshold_loss_grads(0.4, h, xs)
        assert fd == pytest.approx(1.0, rel=0.05)  # ∇E ℓ = 1
        assert pointwise == 0.0  # E ∇ℓ = 0
        assert sup == pytest.approx(1 / h)  # мажоранти немає


def test_task5_typewriter_subsequence_terms():
    p = C.typewriter_subsequence(0.5, 20_000)
    assert p[:6] == [1, 2, 6, 18, 50, 136]
    gamma = 0.5772156649015329
    for k, pk in enumerate(p[:9]):  # p_k ≈ e^(k+1/2−γ)
        assert abs(pk - math.exp(k + 0.5 - gamma)) <= 1 + 0.02 * math.exp(k)


@pytest.mark.parametrize("n", [1, 3, 10, 100])
def test_exercise5_monotone_exp(n):
    from scipy import integrate

    val = integrate.quad(lambda x: (1 - x / n) ** n, 0, n)[0]
    assert val == pytest.approx(n / (n + 1), rel=1e-9)
    xs = np.linspace(0, n, 50)
    assert np.all((1 - xs / n) ** n <= (1 - xs / (n + 1)) ** (n + 1) + 1e-15)
