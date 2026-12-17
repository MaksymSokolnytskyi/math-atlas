"""an.04.05 (частина 1): множення міри на функцію — pμ, теорема 51, теореми Лебега — Нікодима
(52–54), розклад Лебега (наслідки 1–2), абсолютна неперервність ε–δ (наслідки 3–4)."""

import math

import numpy as np
import pytest
from hypothesis import given, settings
from hypothesis import strategies as st

from mathkit.core import densities as D
from mathkit.core import radon

pos_weights = st.dictionaries(
    st.integers(0, 7), st.integers(0, 8).map(lambda k: k / 4), min_size=1, max_size=8
)


# ── pμ для неперервної p (с. 590–591) ─────────────────────────────────────────


def test_example1_atoms_times_function():
    """(IV, 5; 4): p(Σ cᵥδ_(aᵥ)) = Σ cᵥ p(aᵥ) δ_(aᵥ) — перевіряємо на пробній функції."""
    mu = radon.atomic([-1.0, 0.5, 2.0], [2.0, -1.0, 3.0])
    p = lambda x: x * x + 1  # noqa: E731
    phi = radon.plateau(-2, 3, 0.5)
    expected = sum(c * p(a) * phi(a) for a, c in mu.atoms)
    assert D.multiply(p, mu)(phi) == pytest.approx(expected)
    assert D.multiply(p, radon.dirac(0.5))(phi) == pytest.approx(p(0.5) * phi(0.5))  # pδ_a


def test_example2_density_times_function():
    """Приклад 2: q(p dx) = (qp) dx; і (pμ)(φ) = μ(pφ) (IV, 5; 1)."""
    mu = radon.lebesgue(lambda x: np.exp(-x * x))
    q = lambda x: np.cos(x)  # noqa: E731
    phi = radon.bump(-1.0, 2.0)
    lhs = D.multiply(q, mu)(phi)
    rhs = radon.lebesgue(lambda x: np.cos(x) * np.exp(-x * x))(phi)
    assert lhs == pytest.approx(rhs, rel=1e-9)


def test_support_can_shrink_x_delta_is_zero():
    """Контрприклад: supp(pμ) ⊂ supp p ∩ supp μ може бути строгим — xδ = 0 при supp x = ℝ,
    supp δ = {0}, хоча перетин {0} непорожній."""
    prod = D.multiply(lambda x: x, radon.dirac(0.0))
    assert D.atom_support(prod) == set()
    assert prod(radon.bump(-1, 1)) == 0


@settings(max_examples=40, deadline=None)
@given(st.floats(-2, 2), st.floats(-2, 2))
def test_associativity_and_bilinearity(s, t):
    """(IV, 5; 5): p(qμ) = (pq)μ; (p, μ) ↦ pμ білінійне."""
    mu = radon.atomic([0.0, 1.0], [1.0, -2.0]) + radon.lebesgue(lambda x: 1 + x * x)
    p = lambda x: np.sin(x) + s  # noqa: E731
    q = lambda x: x + t  # noqa: E731
    phi = radon.plateau(-1, 2, 0.3)
    lhs = D.multiply(p, D.multiply(q, mu))(phi)
    rhs = D.multiply(lambda x: p(x) * q(x), mu)(phi)
    assert lhs == pytest.approx(rhs, rel=1e-8, abs=1e-10)
    two = D.multiply(lambda x: 2 * p(x), mu)(phi)
    assert two == pytest.approx(2 * D.multiply(p, mu)(phi), rel=1e-9, abs=1e-12)


def test_norm_of_p_dx_equals_integral_of_abs_p():
    """(IV, 5; 7) з рівністю для скалярної p: ‖p dx‖_[a,b] = ∫|p| (свідок Шварца з an.04.02)."""
    p = lambda x: math.sin(3 * x)  # noqa: E731
    mu = radon.lebesgue(p)
    assert radon.norm_formula(mu, 0, 2) == pytest.approx(
        D.integral(lambda x: abs(p(x)), 0, 2), rel=1e-6
    )


# ── теорема 51: ∫ f d(pμ) = ∫ fp dμ ──────────────────────────────────────────


def test_thm51_change_of_density():
    """(IV, 5; 8): для ν = N(0, 1) = p dx: ∫ x² dν = ∫ x² p dx = 1, ∫ |x| dν = √(2/π)."""
    p = D.gauss_pdf
    assert D.integral(lambda x: x * x * p(x), -40, 40, [0]) == pytest.approx(1.0, rel=1e-9)
    assert D.integral(lambda x: abs(x) * p(x), -40, 40, [0]) == pytest.approx(
        math.sqrt(2 / math.pi), rel=1e-9
    )


@settings(max_examples=60, deadline=None)
@given(pos_weights, st.dictionaries(st.integers(0, 7), st.floats(-3, 3), max_size=8))
def test_thm51_atomic(mu, f):
    """∫ f d(pμ) = ∫ (pf) dμ і наслідок p(qμ) = (pq)μ на атомарних мірах."""
    p = {x: (x % 3) + 0.5 for x in mu}
    nu = D.product_atomic(p, mu)
    lhs = sum(f.get(x, 0.0) * c for x, c in nu.items())
    rhs = sum(p[x] * f.get(x, 0.0) * m for x, m in mu.items())
    assert lhs == pytest.approx(rhs, abs=1e-9)
    q = {x: 1 + x for x in mu}
    pq = {x: p[x] * q[x] for x in mu}
    assert D.product_atomic(p, D.product_atomic(q, mu)) == pytest.approx(D.product_atomic(pq, mu))


# ── 1°: теорема Лебега — Нікодима (атомарно і побудовою Шварца) ───────────────


@settings(max_examples=80, deadline=None)
@given(pos_weights, pos_weights)
def test_lebesgue_nikodym_atomic(nu, mu):
    """ν має базу μ ⇔ μ-нульові атоми ν-нульові; тоді ν = pμ з p = ν/μ."""
    _, nu1, nu2 = D.lebesgue_decomposition(nu, mu)
    if D.has_base(nu, mu):
        assert nu2 == {}
        assert all(abs(nu1.get(x, 0) - c) < 1e-12 for x, c in nu.items())
    else:
        assert nu2  # є атом ν поза носієм μ
    total = {x: nu1.get(x, 0.0) + nu2.get(x, 0.0) for x in set(nu1) | set(nu2)}
    assert all(abs(total.get(x, 0) - c) < 1e-12 for x, c in nu.items())


@settings(max_examples=60, deadline=None)
@given(pos_weights, pos_weights, st.integers(1, 6))
def test_schwartz_construction_brackets_density(nu, mu, n):
    """Побудова с. 596–598: на носії μ pₙ ≤ p ≤ pₙ + 2⁻ⁿ, а Nₙ, Mₙ — μ-нульові множини."""
    p, _, _ = D.lebesgue_decomposition(nu, mu)
    pn = D.schwartz_density(nu, mu, n)
    for x, px in p.items():
        assert pn[x] <= px + 1e-12
        assert px < pn[x] + 2.0**-n + 1e-12
    big_n, big_m = D.schwartz_null_sets(nu, mu, n)
    assert all(mu.get(x, 0.0) == 0 for x in big_n | big_m)


@settings(max_examples=40, deadline=None)
@given(pos_weights, pos_weights, st.integers(1, 5))
def test_schwartz_construction_monotone_in_n(nu, mu, n):
    """X^±_{2k,n+1} = X^±_{k,n} ⇒ pₙ ≤ pₙ₊₁ ≤ pₙ + 2⁻ⁿ⁻¹ на носії μ."""
    a, b = D.schwartz_density(nu, mu, n), D.schwartz_density(nu, mu, n + 1)
    for x in mu:
        if mu[x] > 0:
            assert a[x] <= b[x] + 1e-12
            assert b[x] <= a[x] + 2.0 ** -(n + 1) + 1e-12


def test_majorized_iff_density_le_one():
    """1°: ν ≤ μ ⇔ ν = pμ з p ≤ 1 м. с.; контрприклад — атом, де ν > μ."""
    mu = {0: 1.0, 1: 2.0, 2: 0.5}
    nu = {0: 0.5, 1: 2.0, 2: 0.0}
    p, _, _ = D.lebesgue_decomposition(nu, mu)
    assert all(v <= 1 for v in p.values()) and all(nu[x] <= mu[x] for x in mu)
    nu[2] = 0.75
    p, _, _ = D.lebesgue_decomposition(nu, mu)
    assert p[2] == 1.5 and nu[2] > mu[2]


def test_density_unique_up_to_null_sets():
    """p₁μ = p₂μ ⇒ p₁ = p₂ μ-м. с.: значення p на μ-нульових атомах довільні."""
    mu = {0: 1.0, 1: 0.0, 2: 3.0}
    p1 = {0: 2.0, 1: 5.0, 2: 1.0}
    p2 = {0: 2.0, 1: -7.0, 2: 1.0}
    assert D.product_atomic(p1, mu) == D.product_atomic(p2, mu)


def test_remark2_dirac_has_no_density():
    """Зауваження 2: δ ≠ g dx — для кожної інтегровної g ∫_{−h}^{h} g → 0, а δ([−h, h]) = 1."""
    for g in (D.gauss_pdf, lambda x: 1 / (2 * math.sqrt(abs(x)) + 1e-300)):
        masses = [D.integral(g, -h, h, [0]) for h in (1e-2, 1e-4, 1e-6)]
        assert masses[-1] < 3e-3 and masses == sorted(masses, reverse=True)
    assert not D.has_base({0: 1.0}, {0: 0.0, 1: 1.0})


# ── 4° і розклад Лебега (наслідки 1–2) ───────────────────────────────────────


@settings(max_examples=60, deadline=None)
@given(pos_weights, pos_weights)
def test_cor1_nu1_is_sup_inf_n(nu, mu):
    """(IV, 5; 9₄): ν₁ = sup_n inf(ν, nμ); inf(ν, nμ) зростає з n, ν₂ = ν − ν₁ ⟂ μ."""
    _, nu1, nu2 = D.lebesgue_decomposition(nu, mu)
    prev = -1.0
    for n in (1, 2, 4, 8, 16, 64):
        tot = sum(D.inf_n(nu, mu, n).values())
        assert tot >= prev - 1e-12
        prev = tot
    big = D.nu1_formula(nu, mu, 10_000)
    assert {x: c for x, c in nu1.items() if c} == pytest.approx(big)
    assert all(mu.get(x, 0.0) == 0 for x in nu2)


def test_cor1_continuous_truncations():
    """inf(ν, n dx) для ν = g dx + δ_{1/2}: густина min(g, n), атом не потрапляє в ν₁ ніколи."""
    g = lambda x: 1 / (2 * math.sqrt(x)) if x > 0 else 0.0  # noqa: E731
    ns = (1, 2, 4, 8, 32, 256)
    masses = [D.integral(D.truncation(g, n), 0, 1, [1 / (4 * n * n)]) for n in ns]
    assert masses == sorted(masses)
    exact = [1 - 1 / (4 * n) for n in ns]
    assert masses == pytest.approx(exact, rel=1e-6)  # ∫ min(g, n) = 1 − 1/(4n) → 1 = ν₁([0, 1])


@settings(max_examples=40, deadline=None)
@given(st.floats(-2, 2), st.floats(-2, 2))
def test_4_lattice_of_densities(s, t):
    """4°: sup(pμ, qμ) = sup(p, q)μ, (pμ)⁺ = p⁺μ, |pμ| = |p|μ — атомарно, μ ≥ 0."""
    mu = {0: 1.0, 1: 0.5, 2: 2.0, 3: 0.25}
    p = {x: math.sin(x + s) for x in mu}
    q = {x: math.cos(x * t) for x in mu}
    pmu, qmu = D.product_atomic(p, mu), D.product_atomic(q, mu)
    sup_meas = {x: max(pmu[x], qmu[x]) for x in mu}
    assert sup_meas == pytest.approx(D.product_atomic({x: max(p[x], q[x]) for x in mu}, mu))
    plus = {x: max(c, 0.0) for x, c in pmu.items()}
    assert plus == pytest.approx(D.product_atomic({x: max(v, 0.0) for x, v in p.items()}, mu))


# ── векторні щільності: ‖p⃗μ‖ і найменша абсолютна мажоранта ‖p⃗‖μ ────────────


def test_72_strict_in_dimension_two():
    """(IV, 5; 7₂) строга при dim E ≥ 2: для p⃗ = (cos 2πx, sin 2πx) ‖p⃗ dx‖ = 2/π < ∫‖p⃗‖ = 1."""
    p = lambda x: np.array([math.cos(2 * math.pi * x), math.sin(2 * math.pi * x)])  # noqa: E731
    assert D.measure_norm_2d(p, 0, 1, n_dirs=90) == pytest.approx(2 / math.pi, rel=1e-3)
    assert radon.vector_total_variation(p, 0, 1) == pytest.approx(1.0, rel=1e-9)


@pytest.mark.parametrize("k", [1, 2, 3])
def test_task4_partition_variation(k):
    """Задача 4: Σ‖∫_{Iᵢ}p⃗‖ = n|sin(πk/n)|/(πk) ↑ 1 = |ν|([0, 1]) (пункт E: |p⃗μ| = ‖p⃗‖μ)."""
    p = lambda x: np.array([math.cos(2 * math.pi * k * x), math.sin(2 * math.pi * k * x)])  # noqa: E731
    vals = []
    for n in (k + 1, 2 * k + 1, 8 * k, 64 * k):
        v = D.partition_variation(p, 0, 1, n)
        assert v == pytest.approx(D.rotating_partition_exact(k, n), rel=1e-6, abs=1e-9)
        vals.append(v)
    assert vals == sorted(vals) and vals[-1] > 0.999
    assert D.partition_variation(p, 0, 1, k) == pytest.approx(0, abs=1e-9)  # ν(Iᵢ) = 0


@settings(max_examples=60, deadline=None)
@given(
    st.floats(0.05, 0.45),
    st.lists(st.tuples(st.floats(0, 1), st.floats(1, 3)), min_size=2, max_size=6),
    st.floats(0, 2 * math.pi),
)
def test_cone_convex_and_far_from_zero(eps, pts, theta):
    """K(a, ε) = ⋃_{k≥1} kB(a, ε) опукла (с. 600), ‖y‖ ≥ 1 − ε; середнє точок з (1 + 2ε)K має
    норму ≥ (1 + 2ε)(1 − ε) > 1 — серце пункту C."""
    a = np.array([math.cos(theta), math.sin(theta)])
    perp = np.array([-a[1], a[0]])
    ys = [k * (a + eps * s * perp) for s, k in pts]
    for y in ys:
        assert D.in_cone(y, a, eps) and np.linalg.norm(y) >= 1 - eps - 1e-12
    w = np.full(len(ys), 1 / len(ys))
    mean = sum(wi * y for wi, y in zip(w, ys, strict=True))
    assert D.in_cone(mean, a, eps)
    big = (1 + 2 * eps) * mean
    assert np.linalg.norm(big) >= (1 + 2 * eps) * (1 - eps) - 1e-9 > 1


def test_cone_not_containing_origin_side():
    """Контрприклад до опуклості без k ≥ 1: ⋃_{k>0} kB(a, ε) містить точки біля 0, і норма
    середнього вже не обмежена знизу."""
    a = np.array([1.0, 0.0])
    assert not D.in_cone(0.1 * a, a, 0.2)
    assert D.in_cone(3 * a, a, 0.2)


# ── наслідки 3–4: ε–δ ─────────────────────────────────────────────────────────


@pytest.mark.parametrize("eps", [0.5, 0.2, 0.05])
def test_cor3_eps_delta_sqrt_density(eps):
    """Задача 1: для g = 1/(2√x) на [0, 1] ∫(g − M)⁺ = 1/(4M) ⇒ M = 1/(2ε), δ = ε², і оцінка
    точна: sup_{|A|≤δ} ν(A) = ν([0, δ]) = √δ = ε."""
    g = lambda x: 1 / (2 * math.sqrt(x)) if x > 0 else 0.0  # noqa: E731
    m, delta = D.eps_delta(g, eps, 0, 1, [0])
    assert m == pytest.approx(1 / (2 * eps), rel=1e-5)
    assert delta == pytest.approx(eps * eps, rel=1e-5)
    gv = lambda x: 1 / (2 * np.sqrt(x))  # noqa: E731
    assert D.worst_mass(gv, delta, 0, 1) <= eps * 1.01
    assert math.sqrt(delta) == pytest.approx(eps, rel=1e-5)


def test_cor4_footnote_needs_phi_le_one():
    """Виноска до наслідку 4: без 0 ≤ φ ≤ 1 умова хибна — φ = H·χ_[0, η/H] дає μ(φ) = η, а
    ν(φ) = H·√(η/H) = √(Hη) → ∞ для ν = dx/(2√x)."""
    eta = 1e-4
    vals = [D.tall_test_function(math.sqrt, eta, h)[1] for h in (1, 1e4, 1e8)]
    assert vals == pytest.approx([math.sqrt(h * eta) for h in (1, 1e4, 1e8)])
    assert vals[-1] == pytest.approx(100.0)


def test_cor3_fails_for_singular_part():
    """Контрприклад: δ₀ не має бази dx — при |A| → 0 маса ν(A) не прямує до 0 (A = [−h, h])."""
    assert all(radon.dirac(0.0)(radon.bump(-h, h)) == 1.0 for h in (1, 1e-3, 1e-9))


# ── задачі 2–3 ────────────────────────────────────────────────────────────────


@pytest.mark.parametrize("c", [0.25, 0.5, 0.8])
def test_task2_max_law_two_bases(c):
    """Задача 2: X = max(U, c). Відносно dx: ν₁ = χ_]c,1] dx, ν₂ = c·δ_c. Відносно
    μ = dx + δ_c: ν має базу μ, щільність 1 на ]c, 1], c у точці c, 0 на [0, c[."""
    atom, ac = D.max_law_parts(c)
    assert atom + ac == pytest.approx(1)
    nu = {"c": atom}
    mu = {"c": 1.0}
    p, _, nu2 = D.lebesgue_decomposition(nu, mu)
    assert p["c"] == c and nu2 == {}
    _, _, nu2_dx = D.lebesgue_decomposition(nu, {"c": 0.0})
    assert nu2_dx == {"c": c}


@pytest.mark.parametrize("m", [0.5, 1.0, 2.0])
def test_task3_gaussian_likelihood_ratio(m):
    """Задача 3: dN(m,1)/dN(0,1) = exp(mx − m²/2); ∫f dν = ∫ f·p dμ (вибірка за значущістю),
    KL = ∫ p log p dμ = m²/2."""
    p = D.likelihood_ratio(m)
    mu = D.gauss_pdf
    for f in (lambda x: x, lambda x: x * x):
        lhs = D.integral(lambda x, f=f: f(x) * D.gauss_pdf(x, m), -40, 40)
        rhs = D.integral(lambda x, f=f: f(x) * p(x) * mu(x), -40, 40)
        assert lhs == pytest.approx(rhs, rel=1e-8)
    kl = D.integral(lambda x: float(p(x) * np.log(p(x)) * mu(x)), -40, 40)
    assert kl == pytest.approx(D.kl_gauss(m), rel=1e-8)
    rng = np.random.default_rng(0)
    xs = rng.standard_normal(400_000)
    assert float(np.mean(xs * p(xs))) == pytest.approx(m, abs=0.03)


# ── частина 2: ∫ B(dμ⃗, f⃗), теореми 54₂–54₄ ─────────────────────────────────


@settings(max_examples=60, deadline=None)
@given(pos_weights, pos_weights)
def test_thm54_2_independent_of_representation(m1, m2):
    """Теорема 54₂: μ⃗ = p⃗₁μ₁ = p⃗₂μ₂ ⇒ ∫ B(dμ⃗, f⃗) за (13) однаковий; через θ = μ₁ + μ₂
    обидві щільності p⃗ᵢgᵢ збігаються θ-м. с."""
    pts = sorted(set(m1) & set(m2))
    mu1 = {x: m1[x] for x in pts if m1[x] > 0 and m2[x] > 0}
    mu2 = {x: m2[x] for x in mu1}
    if not mu1:
        return
    nu = {x: np.array([x + 1.0, (-1.0) ** x]) for x in mu1}  # μ⃗({x})
    p1 = {x: nu[x] / mu1[x] for x in mu1}
    p2 = {x: nu[x] / mu2[x] for x in mu2}
    f = {x: np.array([1.0, x, 2.0]) for x in mu1}
    b = np.outer  # білінійне ℝ² × ℝ³ → ℝ^{2×3}
    i1 = D.bilinear_integral_atomic(p1, mu1, f, b)
    i2 = D.bilinear_integral_atomic(p2, mu2, f, b)
    assert np.allclose(i1, i2)
    theta = {x: mu1[x] + mu2[x] for x in mu1}
    r1, r2 = D.rebase(p1, mu1, theta), D.rebase(p2, mu2, theta)
    assert all(np.allclose(r1[x], r2[x]) for x in theta)


@settings(max_examples=60, deadline=None)
@given(pos_weights, pos_weights, st.dictionaries(st.integers(0, 7), st.floats(-3, 3)))
def test_thm54_3_sum_of_measures(mu, nu, f):
    """Теорема 54₃: μ = p(μ + ν), ν = q(μ + ν), p + q = 1; ∫ f d(μ + ν) = ∫ f dμ + ∫ f dν."""
    p, q = D.split_densities(mu, nu)
    assert all(abs(p[x] + q[x] - 1) < 1e-12 and 0 <= p[x] <= 1 for x in p)
    s = {x: mu.get(x, 0.0) + nu.get(x, 0.0) for x in set(mu) | set(nu)}
    lhs = sum(f.get(x, 0.0) * v for x, v in s.items())
    rhs = sum(f.get(x, 0.0) * v for x, v in mu.items()) + sum(
        f.get(x, 0.0) * v for x, v in nu.items()
    )
    assert lhs == pytest.approx(rhs, abs=1e-9)
    via_p = sum(f.get(x, 0.0) * p[x] * s[x] for x in p)  # (IV, 5; 17)
    assert via_p == pytest.approx(sum(f.get(x, 0.0) * v for x, v in mu.items()), abs=1e-9)


@pytest.mark.parametrize("r", [0.5, 1.0, 2.0])
def test_example_wedge_integral(r):
    """Приклад с. 613–614: ∫ x⃗ ∧ dℓ⃗ по колу = (0, 0, 2πr²) = 2·площа·e_z; заміна порядку в
    B(X, Y) = X ∧ Y дає протилежний вектор."""
    v = D.curve_wedge_integral(r)
    assert v == pytest.approx([0, 0, 2 * math.pi * r * r], abs=1e-9)


@settings(max_examples=80, deadline=None)
@given(
    st.lists(
        st.complex_numbers(max_magnitude=5, allow_nan=False, allow_infinity=False),
        min_size=2,
        max_size=8,
    ),
    st.sampled_from([1.0, 1.5, 2.0, 3.0, math.inf]),
    st.integers(0, 10_000),
)
def test_thm54_4_isometry_and_norming_function(h, p, seed):
    """Теорема 54₄: ‖u_h‖ = N_{p′}(h). Екстремальна f = |h|^{p′−2}h̄ (p = ∞: h̄/|h|) дає рівність у
    Гельдері, а будь-яка інша f — не більше (IV, 5; 20)."""
    h = np.array(h)
    if np.max(np.abs(h)) < 1e-3:
        return
    rng = np.random.default_rng(seed)
    w = rng.uniform(0.1, 2.0, size=len(h))
    pp = D.conjugate_exponent(p)
    target = D.lp_norm_discrete(h, w, pp)
    f = D.norming_function(h, p)
    assert D.dual_norm_ratio(h, f, w, p) == pytest.approx(target, rel=1e-9)
    for _ in range(20):
        g = rng.normal(size=len(h)) + 1j * rng.normal(size=len(h))
        assert D.dual_norm_ratio(h, g, w, p) <= target * (1 + 1e-9)


def test_conjugate_exponents():
    """1/p + 1/p′ = 1; 1′ = ∞, ∞′ = 1, 2′ = 2."""
    assert D.conjugate_exponent(1) == math.inf and D.conjugate_exponent(math.inf) == 1
    for p in (1.5, 2, 3, 7):
        assert 1 / p + 1 / D.conjugate_exponent(p) == pytest.approx(1)


def test_truncations_increase_to_dual_norm():
    """(IV, 5; 23)–(24): N_{p′}(h_M) ↑ N_{p′}(h) — тут h = x^{−1/4} на ]0, 1], p = 2: N₂(h) = √2."""
    h = lambda x: x**-0.25 if x > 0 else 0.0  # noqa: E731
    vals = D.truncated_dual_norms(h, 2.0, [1, 2, 4, 16, 256], 0, 1, cut=lambda m: [m**-4])
    assert vals == sorted(vals)
    exact = [math.sqrt(2 - 2 * m**-2) for m in (1, 2, 4, 16, 256)]  # ∫_{M⁻⁴}^1 x^{-1/2}
    assert vals == pytest.approx(exact, rel=1e-5, abs=1e-9)


def test_l1_not_dual_of_linf():
    """Негативна частина 54₄: «значення в нулі» на неперервних функціях не задається h ∈ L¹ —
    для кожної інтегровної h ∫_0^ε h → 0, а u(χ_[0,ε]) = 1 мало б бути при всіх ε."""
    for h in (
        lambda x: 1.0,
        lambda x: 1 / (2 * math.sqrt(x)) if x > 0 else 0.0,
        lambda x: 50 * math.exp(-50 * x),
    ):
        masses = [D.integral(h, 0, eps, [0]) for eps in (1e-2, 1e-4, 1e-8)]
        assert masses[-1] < 1e-3


@pytest.mark.parametrize(
    ("alpha", "p", "expected"),
    [
        (1 / 3, 2.0, math.sqrt(3)),  # p′ = 2: (1 − 2/3)^{−1/2}
        (1 / 3, 1.5, math.inf),  # p′ = 3: αp′ = 1 — межа
        (1 / 3, 4.0, (1 - 4 / 9) ** -0.75),  # p′ = 4/3
        (0.0, 1.0, 1.0),
        (0.2, 1.0, math.inf),  # p = 1: потрібна обмежена x^{−α}
    ],
)
def test_task_power_functional(alpha, p, expected):
    """Задача 4: u(f) = ∫ x^{−α} f неперервна на Lᵖ ⇔ x^{−α} ∈ L^{p′} ⇔ αp′ < 1; ‖u‖ = N_{p′}."""
    got = D.power_functional_norm(alpha, p)
    if math.isinf(expected):
        assert math.isinf(got)
    else:
        assert got == pytest.approx(expected)
        pp = D.conjugate_exponent(p)
        num = D.integral(lambda x: x ** (-alpha * pp), 0, 1, [0]) ** (1 / pp)
        assert num == pytest.approx(expected, rel=1e-6)


@settings(max_examples=50, deadline=None)
@given(st.floats(0.2, 4), st.floats(-5, 5))
def test_task_posterior_is_sigmoid(m, x):
    """Задача 5: dμ/d(μ + ν) для N(0, 1), N(m, 1) — сигмоїда; p + q = 1 (теорема 54₃)."""
    p = D.posterior_split(x, m)
    direct = D.gauss_pdf(x) / (D.gauss_pdf(x) + D.gauss_pdf(x, m))
    assert p == pytest.approx(direct, rel=1e-9, abs=1e-12)
    assert D.posterior_split(m / 2, m) == pytest.approx(0.5)


@pytest.mark.parametrize("r", [0.5, 1.0, 3.0])
def test_task_circulation(r):
    """Задача 6: робота поля (−y, x) по колу = ∫ (dℓ⃗|F⃗) = 2πr² = 2·площа."""
    assert D.circulation_circle(r) == pytest.approx(2 * math.pi * r * r)
