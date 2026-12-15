"""Шварц, гл. I §6 — логіка: теореми 11–12 на скінченних моделях, порядок кванторів, задачі параграфа."""

from __future__ import annotations

import itertools
import math
from fractions import Fraction

import pytest
from hypothesis import given
from hypothesis import strategies as st

from mathkit.core import logic as lg

BOOLS = (False, True)

# ── теорема 11: контрапозиція; виключене третє ───────────────────────────────


@pytest.mark.parametrize(("a", "b"), list(itertools.product(BOOLS, BOOLS)))
def test_contrapositive(a, b):
    assert lg.implies(a, b) == lg.implies(not b, not a)


def test_converse_is_not_equivalent():
    """Обернена теорема не випливає з прямої: A = хиба, B = істина."""
    assert lg.implies(False, True) and not lg.implies(True, False)


@pytest.mark.parametrize(("a", "b"), list(itertools.product(BOOLS, BOOLS)))
def test_implication_as_or(a, b):
    """A ⇒ B ≡ ¬A ∨ B; A ⇔ B ≡ (A ⇒ B) ∧ (B ⇒ A); «або» не виключне."""
    assert lg.implies(a, b) == ((not a) or b)
    assert lg.iff(a, b) == (lg.implies(a, b) and lg.implies(b, a))
    assert (True or True) is True


@pytest.mark.parametrize(("p", "q"), list(itertools.product(BOOLS, BOOLS)))
def test_explosion_steps(p, q):
    """N.B. с. 39: P ⇒ (P ∨ Q) і ((P ∨ Q) ∧ ¬P) ⇒ Q, отже, (P ∧ ¬P) ⇒ Q."""
    assert lg.implies(p, p or q)
    assert lg.implies((p or q) and not p, q)
    assert lg.implies(p and not p, q)


# ── теорема 12: заперечення формули з кванторами ─────────────────────────────

DOM = (0, 1, 2)


def _prenex(kinds, rel, restrict):
    """(Q₁x)(Q₂y, S(x,y))(Q₃z): R(x, y, z) на {0,1,2}³; S — обмеження на другий квантор."""
    names = ("x", "y", "z")
    quants = []
    for i, (k, v) in enumerate(zip(kinds, names, strict=True)):
        s = (lambda env: restrict[(env["x"], env["y"])]) if i == 1 else None
        quants.append(lg.Quant(k, v, DOM, s))
    return lg.Prenex(tuple(quants), lambda env: rel[(env["x"], env["y"], env["z"])])


relations = st.fixed_dictionaries({t: st.booleans() for t in itertools.product(DOM, repeat=3)})
restrictions = st.fixed_dictionaries({t: st.booleans() for t in itertools.product(DOM, repeat=2)})
kinds3 = st.tuples(*[st.sampled_from(("forall", "exists"))] * 3)


@given(kinds3, relations, restrictions)
def test_theorem_12_negation(kinds, rel, restrict):
    phi = _prenex(kinds, rel, restrict)
    assert lg.negate(phi).holds() == (not phi.holds())


def test_negating_the_restriction_is_wrong():
    """Контрприклад: «∀x, що задовольняє S: P» з S = «x > 0», P = «x ≥ 1» на {0,1,2} — істинне.
    Заперечення з запереченим обмеженням «∃x ≤ 0: x < 1» теж істинне, тож це не заперечення."""
    phi = lg.Prenex((lg.Quant("forall", "x", DOM, lambda e: e["x"] > 0),), lambda e: e["x"] >= 1)
    assert phi.holds()
    assert not lg.negate(phi).holds()
    assert lg.negate_wrong(phi).holds()


def test_empty_domain_vacuous():
    """∀x ∈ ∅: P — істинне; ∃x ∈ ∅: P — хибне; і заперечення узгоджені."""
    phi = lg.Prenex((lg.Quant("forall", "x", ()),), lambda e: False)
    assert phi.holds() and not lg.negate(phi).holds()


# ── порядок кванторів і сколемізація ────────────────────────────────────────


@given(st.integers(1, 4), st.integers(1, 4), st.data())
def test_exists_forall_implies_forall_exists(m, n, data):
    rel = data.draw(
        st.lists(st.lists(st.booleans(), min_size=n, max_size=n), min_size=m, max_size=m)
    )
    if lg.exists_forall(rel):
        assert lg.forall_exists(rel)


def test_forall_exists_does_not_imply_exists_forall():
    """R = «x ≠ y» на двох точках: для кожного x є y ≠ x, але немає y, відмінного від усіх x."""
    rel = [[False, True], [True, False]]
    assert lg.forall_exists(rel) and not lg.exists_forall(rel)


@given(st.integers(1, 4), st.integers(1, 4), st.data())
def test_skolem_function_exists_iff_forall_exists(m, n, data):
    rel = data.draw(
        st.lists(st.lists(st.booleans(), min_size=n, max_size=n), min_size=m, max_size=m)
    )
    phi = lg.skolem(rel)
    assert (phi is not None) == lg.forall_exists(rel)
    if phi is not None:
        assert all(rel[x][phi[x]] for x in range(m))


# ── задача 5: підрахунок відношень ─────────────────────────────────────────────


@pytest.mark.parametrize(("m", "n"), [(1, 1), (1, 3), (2, 2), (2, 3), (3, 2), (3, 3)])
def test_counts_by_brute_force(m, n):
    rels = list(lg.all_relations(m, n))
    assert sum(lg.forall_exists(r) for r in rels) == lg.count_forall_exists(m, n)
    assert sum(lg.exists_forall(r) for r in rels) == lg.count_exists_forall(m, n)


def test_gap_probability_values():
    """n = 2: (3² − 7)/16 = 2/16; n = 3: (343 − 169)/512 = 174/512. Прямує до 1."""
    assert lg.count_exists_forall(2, 2) == 7
    assert lg.count_exists_forall(3, 3) == 169
    assert lg.gap_probability(2) == Fraction(2, 16)
    assert lg.gap_probability(3) == Fraction(174, 512)
    assert lg.gap_probability(12) > Fraction(99, 100)


# ── задача 1: точне δ*(a, ε) ──────────────────────────────────────────────────


@pytest.mark.parametrize("a", [-3.0, -0.4, 0.0, 0.3, 1.0, 5.0])
@pytest.mark.parametrize("eps", [0.05, 0.5, 2.0])
def test_delta_square(a, eps):
    num = lg.best_delta_numeric(lambda x: x * x, a, eps, -1e9, 1e9)
    assert math.isclose(num, lg.delta_square(a, eps), rel_tol=1e-3)


@pytest.mark.parametrize("a", [0.05, 0.3, 1.0, 4.0])
@pytest.mark.parametrize("eps", [0.1, 1.0, 3.0])
def test_delta_reciprocal(a, eps):
    num = lg.best_delta_numeric(lambda x: 1 / x, a, eps, 1e-12, 1e9)
    assert math.isclose(num, lg.delta_reciprocal(a, eps), rel_tol=1e-3)


@pytest.mark.parametrize("a", [0.0, 0.0025, 0.01, 0.2, 1.0, 9.0])
@pytest.mark.parametrize("eps", [0.1, 0.5])
def test_delta_sqrt(a, eps):
    num = lg.best_delta_numeric(math.sqrt, a, eps, 0.0, 1e9)
    assert math.isclose(num, lg.delta_sqrt(a, eps), rel_tol=1e-3)


@given(st.floats(0, 100), st.floats(0.01, 2))
def test_sqrt_is_uniformly_continuous_with_eps_squared(a, eps):
    """inf_a δ*(a, ε) = ε² (досягається при a = 0, і на всій смузі √a ≤ ε — не менше)."""
    assert lg.delta_sqrt(a, eps) >= eps * eps * (1 - 1e-9)


def test_square_and_reciprocal_are_not_uniform():
    """δ* → 0: для x² при |a| → ∞, для 1/x при a → 0⁺."""
    assert lg.delta_square(1e6, 1.0) < 1e-6
    assert lg.delta_reciprocal(1e-4, 1.0) < 1e-7


@given(st.floats(1e-3, 1e3))
def test_square_negation_witness(eta):
    """Свідок заперечення рівномірної неперервності x²: ε = 1, a = 1/η, x = a + η: x² − a² = 2 + η² > 1."""
    a = 1 / eta
    assert (a + eta) ** 2 - a * a > 1


# ── задача 2: функція Тома ───────────────────────────────────────────────────


def test_thomae_values():
    assert lg.thomae(Fraction(3, 6)) == Fraction(1, 2)
    assert lg.thomae(Fraction(0)) == 1
    assert lg.thomae(math.sqrt(2) / 2) == 0


@pytest.mark.parametrize("eps", [0.3, 0.1, 0.04])
def test_thomae_eta_is_the_distance_to_bad_points(eps):
    a = math.sqrt(2) / 2
    bad = lg.thomae_bad_points(eps)
    assert all(lg.thomae(b) > eps for b in bad)
    assert math.isclose(lg.thomae_eta(a, eps), min(abs(a - float(b)) for b in bad))


def test_thomae_eta_example():
    """ε = 1/10 при a = √2/2: заважають q ≤ 9, найближче — 5/7 (|a − 5/7| ≈ 0.00718)."""
    a = math.sqrt(2) / 2
    assert math.isclose(lg.thomae_eta(a, 0.1), abs(a - 5 / 7))
    assert len(lg.thomae_bad_points(0.1)) == 29  # 1 + Σ_{q≤9} φ(q) = 1 + 28


# ── задача 3: xⁿ на [0, 1[ ─────────────────────────────────────────────────────


@given(st.integers(1, 10_000))
def test_power_witness(n):
    x = lg.power_witness(n)
    assert 0 <= x < 1 and math.isclose(x**n, 0.5)


@given(st.floats(0, 0.999), st.floats(0.001, 0.5))
def test_power_n_for_is_minimal(x, eps):
    n = lg.power_n_for(x, eps)
    assert x**n <= eps * (1 + 1e-12)
    if n > 1:
        assert x ** (n - 1) > eps * (1 - 1e-12)


def test_power_n_unbounded():
    """N(x, ε) → ∞ при x → 1⁻: одного N на всі x немає."""
    assert lg.power_n_for(0.999, 0.25) > 1000


# ── задача 4: ланцюги ───────────────────────────────────────────────────────


def test_chains_on_dense_and_gapped_sets():
    rationals = [Fraction(p, 40) for p in range(41)]  # «щільна» сітка [0, 1]
    assert len(lg.chain_components(rationals, 0.03)) == 1
    gapped = [x for x in rationals if not Fraction(2, 5) < x < Fraction(3, 5)]
    comps = lg.chain_components(gapped, 0.1)
    assert len(comps) == 2 and lg.max_gap(gapped) == Fraction(1, 5)
