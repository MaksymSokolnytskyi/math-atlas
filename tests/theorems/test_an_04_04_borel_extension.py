"""an.04.04 (частина 5): продовження мір без додатності — L-неперервність, лема 1 (монотонний
клас), теорема 50₂ (єдиність), 50₃ (продовжувані міри), 50₄ (μ⁺(A) = sup μ(B)),
50₅ (розклад Гана), диз'юнктні міри."""

import itertools

import numpy as np
import pytest
import scipy.linalg
from hypothesis import given, settings
from hypothesis import strategies as st

from mathkit.core import measure_sets as ms
from mathkit.core import radon

POINTS = range(5)
subsets = st.lists(st.frozensets(st.sampled_from(list(POINTS))), min_size=1, max_size=5)
weights_st = st.dictionaries(
    st.integers(0, 7), st.integers(-5, 5).map(lambda k: k / 4), min_size=1, max_size=8
)


# ── лема 1: монотонний клас, породжений відкритими, — борелівська σ-алгебра ──


@settings(max_examples=60, deadline=None)
@given(subsets)
def test_lemma1_monotone_class_of_opens_is_borel(base):
    """Лема 1: найменша сім'я, що містить відкриті множини і стійка відносно різниці вкладених і
    монотонних границь, — це борелівська σ-алгебра."""
    opens = ms.finite_topology(POINTS, base)
    assert ms.is_pi_system(opens)
    assert ms.monotone_closure(POINTS, opens) == ms.borel_finite(POINTS, opens)


def test_lemma1_needs_intersections():
    """Контрприклад на умову «містить усі відкриті» (а з ними — перетини): сім'я {X, {1,2}, {2,3}}
    не стійка відносно ∩, і її монотонне замикання — 6 множин, а не σ-алгебра (немає {2})."""
    x = {1, 2, 3, 4}
    fam = [x, {1, 2}, {2, 3}]
    closure = ms.monotone_closure(x, fam)
    assert not ms.is_pi_system(fam)
    assert len(closure) == 6
    assert frozenset({2}) not in closure
    assert not ms.is_sigma_algebra(x, closure)
    assert len(ms.sigma_algebra(x, fam)) == 16


def test_lemma1_count_for_chain_topology():
    """Топологія-ланцюг ∅ ⊂ {0} ⊂ {0,1} ⊂ … ⊂ X: борелівська σ-алгебра — всі 2ⁿ частин."""
    chain = [set(range(k)) for k in range(1, 6)]
    opens = ms.finite_topology(POINTS, chain)
    assert len(ms.monotone_closure(POINTS, opens)) == 2**5


# ── теорема 50₂ і лема 3: значення на 𝒞(X) визначають продовження ─────────────


@settings(max_examples=40, deadline=None)
@given(subsets, st.integers(0, 2**31 - 1))
def test_thm50_2_zero_on_opens_is_zero_on_borel(base, seed):
    """Теорема 50₂ на скінченному топологічному просторі: знакозмінна міра ν, що дорівнює нулю на
    всіх відкритих множинах, дорівнює нулю на всіх борелівських (лема 1: сім'я {A: ν(A) = 0}
    стійка відносно різниці вкладених і містить відкриті)."""
    opens = ms.finite_topology(POINTS, base)
    pts = list(POINTS)
    m = np.array([[1.0 if a in o else 0.0 for a in pts] for o in opens])
    null = scipy.linalg.null_space(m)
    rng = np.random.default_rng(seed)
    nu = null @ rng.normal(size=null.shape[1]) if null.shape[1] else np.zeros(len(pts))
    w = dict(zip(pts, nu, strict=True))
    for b in ms.borel_finite(POINTS, opens):
        assert abs(ms.finite_measure_of(w, b)) < 1e-9


def test_identity_measure_has_no_borel_extension():
    """Необхідна умова продовження: φₙ ⟶_L 0 ⇒ μ(φₙ) → 0. Для «тотожної міри» μ(φ) = φ ∈ 𝒞([0, 1])
    шапочки φₙ (висота 1 в 1/(2n), носій [0, 1/n]) L-збігаються до 0, а ‖μ(φₙ)‖ = 1."""
    xs = np.linspace(0, 1, 20001)
    for n in (1, 5, 50, 500):
        phi = radon.tent(1 / (2 * n), 1 / (2 * n))
        assert phi.sup_norm() == 1.0
        assert phi.support[1] <= 1 / n + 1e-15
        assert float(phi(0.3)) == 0.0 or n < 4
    # поточкова границя — нуль: у кожній точці x > 0 φₙ(x) = 0 при n > 1/x
    for x in xs[1::997]:
        n = int(np.ceil(1 / x)) + 1
        assert float(radon.tent(1 / (2 * n), 1 / (2 * n))(x)) == 0.0


# ── теорема 50₄: μ⁺(A) = sup_{B ⊂ A} μ(B) ────────────────────────────────────


@settings(max_examples=60, deadline=None)
@given(weights_st)
def test_thm50_4_plus_is_sup_over_subsets(w):
    a = list(w)
    assert ms.sup_over_subsets(w, a) == pytest.approx(ms.positive_part(w, a))
    neg = {k: -v for k, v in w.items()}
    assert ms.sup_over_subsets(neg, a) == pytest.approx(ms.negative_part(w, a))


@pytest.mark.parametrize("eps,mp", [(0.1, 1.0), (1e-3, 50.0), (2.0, 0.3)])
def test_thm50_4_choice_of_eta_delta(eps, mp):
    """Вибір η, δ на с. 586: δ + ημ⁺(A) + δ/η = ε."""
    eta, delta = ms.hahn_eps_choice(eps, mp)
    assert eta > 0 and delta > 0
    assert delta + eta * mp + delta / eta == pytest.approx(eps)


def test_thm50_4_density_measure():
    """μ = sin x dx на [0, 2π]: μ⁺ = μ⁻ = 2, і sup μ(B) по об'єднаннях клітинок → 2."""
    mp, mm = ms.density_parts(np.sin, 0, 2 * np.pi)
    assert mp == pytest.approx(2.0, abs=1e-8) and mm == pytest.approx(2.0, abs=1e-8)
    assert ms.best_interval_union(np.sin, 0, 2 * np.pi, n=400) == pytest.approx(2.0, abs=1e-6)


# ── теорема 50₅: розклад Гана ───────────────────────────────────────────────


@settings(max_examples=60, deadline=None)
@given(weights_st)
def test_thm50_5_hahn_decomposition(w):
    plus, minus = ms.hahn_decomposition(w)
    assert plus | minus == frozenset(w) and not plus & minus
    assert ms.is_completely(w, plus, 1) and ms.is_completely(w, minus, -1)
    # (IV, 4; 66): μ⁺ зосереджена на X⁺, μ⁻ — на X⁻
    assert ms.negative_part(w, plus) == 0 and ms.positive_part(w, minus) == 0
    assert ms.positive_part(w, plus) == pytest.approx(ms.positive_part(w, w))


@pytest.mark.parametrize("seed", range(5))
def test_thm50_5_construction_bounds(seed):
    """(IV, 4; 65)–(66): Aₙ з μ(Aₙ) ≥ μ⁺(K) − 2⁻ⁿ, Bₙ = ∪_{p≥n} A_p: μ⁻(Bₙ) ≤ 2^(1−n),
    μ⁺(Bₙ) = μ⁺(K); K⁺ = ∩Bₙ — частина X⁺ з точністю до вполне нульових атомів."""
    rng = np.random.default_rng(seed)
    w = {
        k: float(c) for k, c in enumerate(rng.choice([-1, 1], 12) * 2.0 ** -rng.integers(0, 9, 12))
    }
    w[12] = 0.0
    sets, tails, k_plus = ms.hahn_construction(w, 16, rng)
    mp = ms.positive_part(w, w)
    for n, (a, b) in enumerate(zip(sets, tails, strict=True)):
        assert ms.finite_measure_of(w, a) >= mp - 2.0**-n - 1e-12
        assert ms.negative_part(w, b) <= 2.0 ** (1 - n) + 1e-12
        assert ms.positive_part(w, b) == pytest.approx(mp)
    plus, _ = ms.hahn_decomposition(w)
    assert k_plus - {12} == plus - {12}
    assert ms.negative_part(w, k_plus) == 0 and ms.positive_part(w, k_plus) == pytest.approx(mp)


def test_thm50_5_uniqueness_up_to_null():
    """Зауваження с. 588: розклад визначений з точністю до вполне нульових множин."""
    w = {0: 1.0, 1: -2.0, 2: 0.0, 3: 0.5}
    plus, minus = ms.hahn_decomposition(w)
    plus2, minus2 = plus - {2}, minus | {2}
    assert ms.is_completely(w, plus2, 1) and ms.is_completely(w, minus2, -1)
    assert ms.is_completely(w, plus ^ plus2, 0)


def test_exercise15_hahn_not_unique():
    """Вправа 15: μ = δ₀ − δ₁ на скінченній моделі {0, 1, 2, 3}: X⁺ — будь-яка множина з 0 і без 1,
    усі такі розклади відрізняються на вполне нульові множини; для sin x dx X⁺ = {sin > 0} з
    точністю до нулів синуса."""
    w = {0: 1.0, 1: -1.0, 2: 0.0, 3: 0.0}
    sols = []
    for r in range(5):
        for plus in itertools.combinations(w, r):
            p = frozenset(plus)
            if ms.is_completely(w, p, 1) and ms.is_completely(w, frozenset(w) - p, -1):
                sols.append(p)
    assert len(sols) == 4
    assert all(0 in p and 1 not in p for p in sols)
    assert all(ms.is_completely(w, a ^ b, 0) for a in sols for b in sols)
    x, mask = ms.density_hahn_set(np.sin, -4 * np.pi, 4 * np.pi, 8001)
    off_zeros = np.abs(np.sin(x)) > 1e-9
    assert np.array_equal(mask[off_zeros], (np.sin(x) > 0)[off_zeros])


# ── наслідок: диз'юнктні міри ──────────────────────────────────────────────


@settings(max_examples=60, deadline=None)
@given(weights_st, weights_st)
def test_cor_disjoint_iff_separated(w1, w2):
    """μ, ν ≥ 0 диз'юнктні ⇔ X = X_μ ⊔ X_ν з ν(X_μ) = 0, μ(X_ν) = 0; λ = μ − ν: λ⁺ = μ, λ⁻ = ν."""
    mu = {k: abs(v) for k, v in w1.items()}
    nu = {k: abs(v) for k, v in w2.items()}
    disjoint = ms.are_disjoint_atomic(mu, nu)
    pts = set(mu) | set(nu)
    lam = {a: mu.get(a, 0.0) - nu.get(a, 0.0) for a in pts}
    x_mu, x_nu = ms.hahn_decomposition(lam)
    separated = ms.finite_measure_of(nu, x_mu) == 0 and ms.finite_measure_of(mu, x_nu) == 0
    assert disjoint == separated
    if disjoint:
        for a in pts:
            assert max(lam[a], 0.0) == pytest.approx(mu.get(a, 0.0))
            assert max(-lam[a], 0.0) == pytest.approx(nu.get(a, 0.0))


def test_cor_disjoint_counterexample():
    """Спільний атом з додатними вагами — inf(μ, ν) ≠ 0, і розділити X не вдається."""
    mu, nu = {0: 1.0, 1: 1.0}, {1: 0.5, 2: 1.0}
    assert not ms.are_disjoint_atomic(mu, nu)
    assert ms.inf_atomic(mu, nu)[1] == 0.5
    for r in range(4):
        for xm in itertools.combinations([0, 1, 2], r):
            xn = {0, 1, 2} - set(xm)
            assert ms.finite_measure_of(nu, xm) > 0 or ms.finite_measure_of(mu, xn) > 0


# ── задачі ─────────────────────────────────────────────────────────────────


def test_task12_hahn_for_density_with_atoms():
    """Задача 12: μ = cos x dx − δ_0 + 2δ_π на [−π, π]. X⁺ = [−π/2, π/2]∖{0} ∪ {π} ∪ {−π}…;
    μ⁺([−π, π]) = 2 + 2 = 4, μ⁻ = 2 + 1 = 3, μ([−π, π]) = 0 − 1 + 2 = 1."""
    dp, dm = ms.density_parts(np.cos, -np.pi, np.pi)
    atoms = {0.0: -1.0, np.pi: 2.0}
    mp = dp + ms.positive_part(atoms, atoms)
    mm = dm + ms.negative_part(atoms, atoms)
    assert mp == pytest.approx(4.0, abs=1e-8) and mm == pytest.approx(3.0, abs=1e-8)
    assert mp - mm == pytest.approx(1.0, abs=1e-8)
    x, mask = ms.density_hahn_set(np.cos, -np.pi, np.pi, n=4001)
    assert np.all(mask[np.abs(x) < np.pi / 2 - 1e-9]) and not np.any(
        mask[np.abs(x) > np.pi / 2 + 1e-9]
    )


def test_task13_monotone_class_sizes():
    """Задача 13: сім'я 𝒢 = {X, {1, 2}, {2, 3}} не стійка відносно ∩. На X = {1, 2, 3, 4} її
    монотонне замикання — 6 множин (σ-алгебра — 16), а на X = {1, 2, 3} — уже вся σ-алгебра (8):
    стійкість відносно ∩ достатня, але не необхідна."""
    x4, x3 = {1, 2, 3, 4}, {1, 2, 3}
    closure4 = ms.monotone_closure(x4, [x4, {1, 2}, {2, 3}])
    assert closure4 == {frozenset(s) for s in [x4, {1, 2}, {2, 3}, {3, 4}, {1, 4}, set()]}
    assert len(ms.sigma_algebra(x4, [{1, 2}, {2, 3}])) == 16
    closure3 = ms.monotone_closure(x3, [x3, {1, 2}, {2, 3}])
    assert closure3 == ms.sigma_algebra(x3, [{1, 2}, {2, 3}])
    assert len(closure3) == 8
    # додавши перетин {2}, на X₄ отримуємо π-систему, і замикання стає σ-алгеброю
    fam = [x4, {1, 2}, {2, 3}, {2}]
    assert ms.is_pi_system([*fam, set()])
    assert ms.monotone_closure(x4, fam) == ms.sigma_algebra(x4, fam)
