"""Шварц, гл. IV §6 — образ міри при відображенні: означення Hμ(φ) = μ(φ ∘ H), власні
відображення (теореми 55–56), властивості образу (теорема 58), наслідки 1–2 теореми 60,
транзитивність (теорема 61), перенесення мас (21), зсув (24) і гомотетія (28); контрприклади на
умови і задачі (χ²₁, обернена функція розподілу, монотонний транспорт, GROUP BY, Бокс — Мюллер)."""

from __future__ import annotations

import math

import numpy as np
import pytest
from hypothesis import given, settings
from hypothesis import strategies as st

from mathkit.core import image_measure as I

coef = st.integers(-5, 5)
points = st.integers(-6, 6)
atoms_st = st.dictionaries(points, st.integers(-4, 4).filter(bool), min_size=1, max_size=6)
pos_atoms_st = st.dictionaries(points, st.integers(1, 5), min_size=1, max_size=6)
poly_st = st.lists(coef, min_size=1, max_size=4)


def _poly(cs):
    return lambda x: sum(c * x**k for k, c in enumerate(cs))


# ── Означення і властивості (теорема 58, наслідки 1–2) ─────────────────────────


@settings(max_examples=60, deadline=None)
@given(atoms_st, poly_st, st.integers(-30, 30), st.integers(1, 20))
def test_definition_atomic(atoms, cs, c, r):
    """(IV, 6; 4) і (21): Hμ(φ) = μ(φ ∘ H), а Hμ = Σ cᵥ δ_(H(aᵥ))."""
    h = _poly(cs)
    phi = I.bump(c / 3, r / 4)
    lhs = I.apply_atomic(I.image_atomic(atoms, h), phi)
    assert lhs == pytest.approx(I.apply_atomic(atoms, I.pullback(h, phi)), abs=1e-9)


@settings(max_examples=60, deadline=None)
@given(atoms_st, poly_st, st.integers(-40, 40), st.integers(0, 30))
def test_cor1_mass_of_preimage(atoms, cs, a, w):
    """Наслідок 1, (12): Hμ(B) = μ(H⁻¹(B)) для B = [a, a + w]."""
    h = _poly(cs)
    img = I.image_atomic(atoms, h, tol=0.0)
    lhs = I.mass_function(img, a, a + w)
    rhs = sum(c for x, c in atoms.items() if a <= h(x) <= a + w)
    assert lhs == pytest.approx(rhs)


@settings(max_examples=60, deadline=None)
@given(atoms_st, pos_atoms_st, poly_st)
def test_thm58_norms(atoms, pos, cs):
    """58, 1°: ‖Hμ‖ ≤ ‖μ‖; наслідок 2, (13): рівність для μ ≥ 0."""
    h = _poly(cs)
    assert I.norm_atomic(I.image_atomic(atoms, h)) <= I.norm_atomic(atoms) + 1e-12
    assert I.norm_atomic(I.image_atomic(pos, h)) == pytest.approx(I.norm_atomic(pos))


@settings(max_examples=60, deadline=None)
@given(atoms_st, pos_atoms_st, poly_st)
def test_thm58_support(atoms, pos, cs):
    """58, 3°: supp Hμ ⊂ H(supp μ); для μ ≥ 0 — рівність (виноска с. 623)."""
    h = _poly(cs)
    assert I.support_atomic(I.image_atomic(atoms, h)) <= {h(a) for a in I.support_atomic(atoms)}
    assert I.support_atomic(I.image_atomic(pos, h)) == {h(a) for a in pos}


def test_cancellation_counterexample():
    """Строгі нерівності для знакозмінної міри: H = x², μ = δ_(−1) − δ_(1) ⇒ Hμ = 0."""
    mu = {-1: 1, 1: -1}
    img = I.image_atomic(mu, lambda x: x * x)
    assert img == {} and I.norm_atomic(mu) == 2


@settings(max_examples=40, deadline=None)
@given(atoms_st, atoms_st, st.integers(-3, 3), poly_st)
def test_thm58_linearity(m1, m2, k, cs):
    """58, 4°: H(μ₁ + kμ₂) = Hμ₁ + k·Hμ₂ — хоча саме H нелінійне."""
    h = _poly(cs)
    s = {x: m1.get(x, 0) + k * m2.get(x, 0) for x in set(m1) | set(m2)}
    lhs = I.image_atomic(s, h)
    a, b = I.image_atomic(m1, h, tol=0.0), I.image_atomic(m2, h, tol=0.0)
    rhs = {y: a.get(y, 0) + k * b.get(y, 0) for y in set(a) | set(b)}
    rhs = {y: c for y, c in rhs.items() if c}
    assert lhs == rhs


@settings(max_examples=60, deadline=None)
@given(atoms_st, poly_st, poly_st)
def test_thm61_transitivity_atomic(atoms, ch, ck):
    """Теорема 61: K(Hμ) = (K ∘ H)μ."""
    h, k = _poly(ch), _poly(ck)
    lhs = I.image_atomic(I.image_atomic(atoms, h, tol=0.0), k)
    assert lhs == I.image_atomic(atoms, I.compose(k, h))


def test_thm61_transitivity_density():
    """Теорема 61 для p dx: H = x², K = √· на [0, ∞[ — (K∘H)(x) = |x|, образ гауссіани —
    напівнормальний розподіл 2p(y), y ≥ 0."""
    p = I.gauss_pdf
    phi = I.bump(1.0, 0.8)
    direct = I.image_apply_density(p, lambda x: math.sqrt(x * x), phi, -12, 12, [0])
    q = I.image_density(p, I.square_branches())  # густина Hμ
    via = I.apply_density(q, lambda y: phi(math.sqrt(y)), 0, 150, [0])
    assert direct == pytest.approx(via, rel=1e-5)
    assert direct == pytest.approx(I.apply_density(lambda y: 2 * p(y), phi, 0, 12), rel=1e-6)


# ── Приклади 1°–4° (с. 628–630) ────────────────────────────────────────────────


@pytest.mark.parametrize("b", [-2.0, 0.0, 3.5])
def test_example1_constant_map(b):
    """1°: для μ ≥ 0 зі скінченною нормою H ≡ b дає Hμ = (∫ dμ) δ_(b), (20)."""

    def p(x):
        return 3 * I.gauss_pdf(x, 1, 2)  # ∫ dμ = 3

    phi = I.bump(b, 1.0)
    val = I.image_apply_density(p, lambda x: b, phi, -30, 30)
    assert val == pytest.approx(3 * phi(b), rel=1e-6)


def test_example1_lebesgue_constant_not_proper():
    """1°, контрприклад: H ≡ b на (ℝ, dx) не μ-власне — μ(H⁻¹({b})) = μ(ℝ) = +∞; маса образу
    на компакті {b} росте без меж разом із вікном інтегрування."""
    phi = I.bump(0.0, 1.0)
    masses = [I.image_apply_density(lambda x: 1.0, lambda x: 0.0, phi, -r, r) for r in (1, 10, 100)]
    assert masses == pytest.approx([2, 20, 200])


@settings(max_examples=40, deadline=None)
@given(points, st.integers(-5, 5).filter(bool), poly_st)
def test_example2_dirac(a, c, cs):
    """2°, (21): H(c δ_(a)) = c δ_(H(a))."""
    h = _poly(cs)
    assert I.image_atomic({a: c}, h) == {h(a): c}


@pytest.mark.parametrize("h", [-1.5, 0.7, 2.0])
def test_example3_translation(h):
    """3°, (23)–(24₄): τ_h μ(φ) = ∫ φ(x + h) dμ(x) = ∫ φ(y) p(y − h) dy."""

    def p(x):
        return I.gauss_pdf(x, 0.3, 0.8)

    phi = I.bump(0.5, 1.5)
    lhs = I.image_apply_density(p, lambda x: x + h, phi, -15, 15)
    rhs = I.apply_density(I.translate_density(p, h), phi, -20, 20)
    assert lhs == pytest.approx(rhs, rel=1e-7)


@pytest.mark.parametrize("k", [-2.0, -0.5, 0.25, 3.0])
def test_example4_dilation(k):
    """4°, (27)–(28): образ p dx при x ↦ kx має густину p(x/k)/|k|; d(x/k) = dx/|k|."""

    def p(x):
        return I.gauss_pdf(x, 1.0, 0.7)

    phi = I.bump(0.8, 2.0)
    lhs = I.image_apply_density(p, lambda x: k * x, phi, -15, 15)
    rhs = I.apply_density(I.dilate_density(p, k), phi, -40, 40)
    assert lhs == pytest.approx(rhs, rel=1e-6)
    lebesgue_image = I.image_apply_density(lambda x: 1.0, lambda x: k * x, phi, -40, 40)
    assert lebesgue_image == pytest.approx(I.apply_density(lambda x: 1.0, phi, -5, 5) / abs(k))


def test_footnote_odd_density_cancels():
    """Виноска с. 626: H = x², μ = x dx ⇒ Hμ(φ) = ∫ φ(x²) x dx = 0, тож Hμ = 0."""
    for c in (0.5, 2.0, 4.0):
        phi = I.bump(c, 1.0)
        assert I.image_apply_density(lambda x: x, lambda x: x * x, phi, -5, 5, [0]) == (
            pytest.approx(0.0, abs=1e-10)
        )


# ── Власні відображення (с. 618–621) ───────────────────────────────────────────


@pytest.mark.parametrize("n", [1, 2, 3, 5])
def test_example_powers_are_proper(n):
    """Приклад с. 620: x ↦ xⁿ власне — прообраз [−R, R] обмежений: |x| ≤ R^{1/n}."""
    for edge in (50.0, 500.0):
        grid = np.linspace(-edge, edge, 400_001)
        rad = I.preimage_radius(lambda x: x**n, 8.0, grid)
        assert rad == pytest.approx(8.0 ** (1 / n), abs=2 * edge / 400_000)


@pytest.mark.parametrize(
    "h",
    [np.sin, np.arctan, lambda x: np.exp(-(x**2)), lambda x: 0 * x],
    ids=["sin", "atan", "g", "c"],
)
def test_bounded_maps_not_proper(h):
    """Теорема 55: обмежене H на ℝ не власне — прообраз обмеженої множини (усього образу) — уся
    пряма; радіус прообразу дорівнює краю сітки, хоч яким би він був."""
    for edge in (50.0, 500.0):
        grid = np.linspace(-edge, edge, 20_001)
        assert I.preimage_radius(h, 2.0, grid) == pytest.approx(edge)


def test_cor55_sequences_to_infinity():
    """Наслідок теореми 55: власне H переводить xₙ → ∞ у H(xₙ) → ∞; x sin x — ні (xₙ = πn)."""
    xs = np.arange(1, 200) * math.pi
    assert I.escapes(lambda x: x**3 - 5 * x, xs)
    assert not I.escapes(lambda x: x * np.sin(x), xs)


def test_projection_not_proper():
    """с. 619: проєкція ℝ² → ℝ на вісь не власна — прообраз точки 0 — уся пряма {x = 0}."""
    ys = np.linspace(-1e6, 1e6, 11)
    pts = np.stack([np.zeros_like(ys), ys], axis=1)
    assert np.all(pts[:, 0] == 0) and np.ptp(pts[:, 1]) == pytest.approx(2e6)


def test_thm56_closed_image_needs_properness():
    """Теорема 56 і контрприклад: exp — неперервне, не власне (прообраз [0, 1] = ]−∞, 0]
    некомпактний), і образ замкненої ℝ — ]0, ∞[ — незамкнений: exp(−n) → 0 ∉ exp(ℝ)."""
    seq = np.exp(-np.arange(0, 700, 50.0))
    assert np.all(seq > 0) and seq[-1] < 1e-280
    grid = np.linspace(-500, 5, 10_001)
    assert I.preimage_radius(np.exp, 1.0, grid) == pytest.approx(500)


# ── Задачі ─────────────────────────────────────────────────────────────────────


def test_task_chi2():
    """Задача 1: образ N(0, 1) при x ↦ x² — χ²₁ з густиною e^{−y/2}/√(2πy) (дві гілки ±√y)."""
    q = I.image_density(I.gauss_pdf, I.square_branches())
    ys = np.array([0.01, 0.3, 1.0, 2.5, 7.0])
    assert np.allclose(q(ys), I.chi2_1_pdf(ys))
    for c in (0.5, 1.5, 4.0):
        phi = I.bump(c, 0.5)
        lhs = I.image_apply_density(I.gauss_pdf, lambda x: x * x, phi, -12, 12, [0])
        assert lhs == pytest.approx(I.apply_density(I.chi2_1_pdf, phi, 0, 12, [0]), rel=1e-6)


def test_task_inverse_transform():
    """Задача 2: F⁻¹ переносить рівномірну міру на ]0, 1[ у міру з функцією розподілу F:
    λ{u : F⁻¹(u) ≤ t} = F(t) (наслідок 1); вибірка — відстань Колмогорова мала."""
    lam = 2.0
    for t in (0.1, 0.5, 2.0):
        u_star = 1 - math.exp(-lam * t)  # {u : F⁻¹(u) ≤ t} = ]0, F(t)]
        assert I.exp_quantile(u_star, lam) == pytest.approx(t)
    rng = np.random.default_rng(1)
    x = I.exp_quantile(rng.random(40_000), lam)
    ts = np.linspace(0, 3, 61)
    assert np.max(np.abs(I.empirical_cdf(x, ts) - (1 - np.exp(-lam * ts)))) < 0.01


def test_task_monotone_transport():
    """Задача 3: T = F_ν⁻¹ ∘ F_μ, μ = N(0, 1), ν = Exp(1): Tμ = ν, T неспадне."""
    t = I.monotone_transport(I.normal_cdf, I.exp_quantile)
    xs = np.linspace(-4, 4, 200)
    assert np.all(np.diff(t(xs)) >= 0)
    rng = np.random.default_rng(2)
    y = t(rng.standard_normal(40_000))
    ts = np.linspace(0, 4, 41)
    assert np.max(np.abs(I.empirical_cdf(y, ts) - (1 - np.exp(-ts)))) < 0.01


def test_task_group_by():
    """Задача 4: GROUP BY з SUM — образ Σ wᵢ δ_(rᵢ) при rᵢ ↦ key(rᵢ); повернення (w < 0)
    дають ‖Hμ‖ < ‖μ‖."""
    rows = [(("Kyiv", 1), 120.0), (("Kyiv", 2), -20.0), (("Lviv", 3), 50.0), (("Lviv", 4), 30.0)]
    totals = I.group_by_sum(rows, key=lambda r: r[0])
    assert totals == {"Kyiv": 100.0, "Lviv": 80.0}
    mu = I._merge_rows(rows)
    assert I.norm_atomic(totals) == 180 < I.norm_atomic(mu) == 220


def test_task_box_muller():
    """Задача 5: Бокс — Мюллер переносить рівномірну міру квадрата в N(0, I₂); образ гауссіани
    при x ↦ |x| має густину Релея r e^{−r²/2}."""
    rng = np.random.default_rng(3)
    x, y = I.box_muller(rng.random(60_000), rng.random(60_000))
    z = np.stack([x, y])
    assert np.allclose(z.mean(axis=1), 0, atol=0.02)
    assert np.allclose(np.cov(z), np.eye(2), atol=0.03)
    r = np.hypot(x, y)
    ts = np.linspace(0, 4, 41)
    assert np.max(np.abs(I.empirical_cdf(r, ts) - (1 - np.exp(-(ts**2) / 2)))) < 0.01
