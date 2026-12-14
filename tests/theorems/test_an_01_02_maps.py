"""Шварц, т. 1, гл. I §2 — відображення, функції (с. 11–17).

Тотожності для образу й прообразу, композиції та обернених — на випадкових скінченних відображеннях;
де Шварц дає лише включення, перевіряємо й точну умову рівності.
"""

import numpy as np
import pytest
from hypothesis import assume, given
from hypothesis import strategies as st

from mathkit.core import flows
from mathkit.core.finite_maps import (
    Map,
    all_maps,
    complement,
    compose,
    identity,
    left_inverse,
    pullback,
    right_inverse,
)
from tests.theorems.strategies import bijections, composable, maps, subsets_of


def with_two_subsets_of_domain():
    return maps().flatmap(
        lambda f: st.tuples(st.just(f), subsets_of(f.domain), subsets_of(f.domain))
    )


def with_two_subsets_of_codomain():
    return maps().flatmap(
        lambda f: st.tuples(st.just(f), subsets_of(f.codomain), subsets_of(f.codomain))
    )


# ── Образ: (I, 2; 1), (I, 2; 2) ───────────────────────────────────────────────


@given(with_two_subsets_of_domain())
def test_image_preserves_inclusion_and_union(case):
    f, a, b = case
    assert f.image(frozenset()) == frozenset()
    if a <= b:
        assert f.image(a) <= f.image(b)
    assert f.image(a | b) == f.image(a) | f.image(b)


@given(with_two_subsets_of_domain())
def test_image_of_intersection_is_only_included(case):
    """(I, 2; 2): f(A ∩ B) ⊂ f(A) ∩ f(B)."""
    f, a, b = case
    assert f.image(a & b) <= f.image(a) & f.image(b)


@given(maps())
def test_image_commutes_with_intersection_iff_injective(f):
    """Точніше за Шварца: f(A∩B) = f(A)∩f(B) для ВСІХ A, B ⇔ f ін'єктивне.
    (⇐: y ∈ f(A)∩f(B) має єдиний прообраз, і він у A та в B. ⇒: беремо A={x}, B={x'}.)"""
    pts = sorted(f.domain)
    always = all(f.image({x} & {x2}) == f.image({x}) & f.image({x2}) for x in pts for x2 in pts)
    assert always == f.injective


def test_constant_map_counterexample():
    """Виноска 1 на с. 14: стала f, A ∩ B = ∅, а f(A) ∩ f(B) = {b}."""
    f = Map.of(lambda x: "b", {1, 2}, {"b"})
    a, b = {1}, {2}
    assert f.image(a & b) == frozenset() and f.image(a) & f.image(b) == {"b"}


# ── Прообраз: (I, 2; 3) ───────────────────────────────────────────────────────


@given(with_two_subsets_of_codomain())
def test_preimage_preserves_all_five_symbols(case):
    """⊂, ⊃, ∪, ∩, ∁ — для будь-якого f, без жодної ін'єктивності."""
    f, a, b = case
    assert f.preimage(frozenset()) == frozenset()
    if a <= b:
        assert f.preimage(a) <= f.preimage(b)
    assert f.preimage(a | b) == f.preimage(a) | f.preimage(b)
    assert f.preimage(a & b) == f.preimage(a) & f.preimage(b)
    assert f.preimage(complement(a, f.codomain)) == complement(f.preimage(a), f.domain)


def test_preimage_of_nonempty_can_be_empty():
    """Виноска 3 на с. 14: x ↦ x², B = {−1} ≠ ∅, але f⁻¹(B) = ∅."""
    f = Map.of(lambda x: x * x, range(-2, 3), range(-1, 5))
    assert f.preimage({-1}) == frozenset()
    assert f.preimage({4}) == {-2, 2}  # не ін'єктивне — прообраз точки має два елементи


# ── (I, 2; 3₂) і точні умови рівності ─────────────────────────────────────────


@given(with_two_subsets_of_domain(), with_two_subsets_of_codomain())
def test_round_trips(case_e, case_f):
    f, a, _ = case_e
    g, b, _ = case_f
    assert f.preimage(f.image(a)) >= a
    assert g.image(g.preimage(b)) <= b
    assert g.image(g.preimage(b)) == b & g.range  # точна формула: B ∩ f(E)


@given(maps())
def test_round_trip_equalities_characterise_injective_and_surjective(f):
    from mathkit.core.finite_maps import powerset

    assert all(f.preimage(f.image(a)) == a for a in powerset(f.domain)) == f.injective
    assert all(f.image(f.preimage(b)) == b for b in powerset(f.codomain)) == f.surjective


# ── Композиція: (I, 2; 4) і с. 16 ─────────────────────────────────────────────


@given(composable().flatmap(lambda fg: st.tuples(st.just(fg), subsets_of(fg[0].domain),
                                                  subsets_of(fg[1].codomain))))  # fmt: skip
def test_image_and_preimage_of_composition(case):
    (f, g), a, b = case
    gf = compose(g, f)
    assert gf.image(a) == g.image(f.image(a))
    assert gf.preimage(b) == f.preimage(g.preimage(b))  # порядок обертається!


@given(composable(), st.data())
def test_composition_is_associative(fg, data):
    f, g = fg
    h = data.draw(maps(domain=g.codomain))
    assert compose(compose(h, g), f) == compose(h, compose(g, f))


@given(bijections())
def test_inverse_of_bijection(f):
    inv = f.inverse()
    assert compose(inv, f) == identity(f.domain)
    assert compose(f, inv) == identity(f.codomain)


@given(bijections().flatmap(lambda f: st.tuples(st.just(f), bijections(domain=f.codomain))))
def test_inverse_of_composition_reverses_order(fg):
    """(g ∘ f)⁻¹ = f⁻¹ ∘ g⁻¹ — як знімати шкарпетки після черевиків."""
    f, g = fg
    assert compose(g, f).inverse() == compose(f.inverse(), g.inverse())


# ── Односторонні обернені (Шварц доводить лише двосторонній випадок) ──────────


@given(maps(max_size=4))
def test_left_inverse_iff_injective(f):
    """∃ g: g ∘ f = I_E ⇔ f ін'єктивне (за умови E ≠ ∅ або F = ∅)."""
    assume(f.domain or not f.codomain)
    if f.injective:
        assert compose(left_inverse(f), f) == identity(f.domain)
    else:
        with pytest.raises(ValueError):
            left_inverse(f)
    exists = any(compose(g, f) == identity(f.domain) for g in all_maps(f.codomain, f.domain))
    assert exists == f.injective


@given(maps(max_size=4))
def test_right_inverse_iff_surjective(f):
    """∃ s: f ∘ s = I_F ⇔ f сюр'єктивне. Побудова s — вибір по одному x з кожного f⁻¹({y})."""
    exists = any(compose(f, s) == identity(f.codomain) for s in all_maps(f.codomain, f.domain))
    assert exists == f.surjective
    if f.surjective:
        assert compose(f, right_inverse(f)) == identity(f.codomain)


def test_empty_domain_edge_case():
    """f: ∅ → {1} ін'єктивне, але лівого оберненого {1} → ∅ не існує: відображень у ∅ немає."""
    f = Map.of({}, set(), {1})
    assert f.injective
    assert list(all_maps({1}, set())) == []


def test_two_sided_inverse_forces_bijection():
    """С. 16: якщо g ∘ f = I_E і f ∘ g = I_F, то f — бієкція, а g = f⁻¹."""
    for f in all_maps({0, 1, 2}, {"a", "b", "c"}):
        for g in all_maps({"a", "b", "c"}, {0, 1, 2}):
            if compose(g, f) == identity(f.domain) and compose(f, g) == identity(f.codomain):
                assert f.bijective and g == f.inverse()


# ── Множина відображень F^E і заміна змінних (I, 2; 5) ───────────────────────


@given(st.integers(0, 4), st.integers(0, 4))
def test_number_of_maps(n, m):
    """|F^E| = |F|^|E| (с. 15) — звідси позначення. 0⁰ = 1: єдине відображення ∅ → ∅."""
    assert len(list(all_maps(range(n), range(m)))) == m**n


@given(composable(), st.data())
def test_pullback_is_contravariant(uf, data):
    """(u ∘ w)* f = w* (u* f): заміни змінних застосовуються у зворотному порядку.
    Не в Шварца, але знадобиться для форм (т. 2, гл. VI) і заміни змінних в інтегралах."""
    w, u = uf  # w: E₂ → E₁, u: E₁ → E
    f = data.draw(maps(domain=u.codomain))
    assert pullback(compose(u, w), f) == pullback(w, pullback(u, f))


# ── Застосування: нормалізаційний потік — композиція бієкцій ℝ² → ℝ² ─────────


@given(st.lists(st.tuples(st.floats(-4, 4), st.floats(-4, 4)), min_size=1, max_size=20))
def test_flow_inverse_reverses_order(points):
    """f = f₂ ∘ f₁ з коупінг-шарів — бієкція, і f⁻¹ = f₁⁻¹ ∘ f₂⁻¹ повертає кожну точку."""
    layers = flows.banana()
    p = np.array(points)
    x = flows.forward(layers, p)
    assert np.allclose(flows.inverse(layers, x), p, atol=1e-9)


def test_flow_wrong_order_fails():
    """Обертати в тому самому порядку (f₂⁻¹ ∘ f₁⁻¹) — помилка: точку не повертає."""
    f1, f2 = flows.banana()
    p = np.array([[1.0, 0.5]])
    x = f2.forward(f1.forward(p))
    assert np.allclose(f1.inverse(f2.inverse(x)), p)
    assert not np.allclose(f2.inverse(f1.inverse(x)), p)
