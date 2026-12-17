import Mathlib

/-!
# an.04.09 Міри Радона на прямій, частини 1–2 (Шварц, гл. IV §9, с. 682–706)

* теорема 81 (співвідношення Шаля) для мір з густиною (`chasles`);
* наслідок 1 теореми 83 — невизначений інтеграл від `p dx` неперервний (`cor1`);
* теорема 83₂ — адитивність повної варіації (`thm83_2`);
* теорема 84 — функція обмеженої варіації обмежена (`thm84`);
* ліпшицева функція має локально обмежену варіацію (`lipschitz_bv`);
* теорема 86 — розклад Жордана (`thm86`); монотонна функція має обмежену варіацію (`monotone_bv`);
* теорема 84₂ — функція варіації неперервна справа там, де `M` неперервна справа (`thm84_2_right`);
* теорема 87 / наслідок — невизначений інтеграл від `p dx` має обмежену варіацію (`thm87_bv`);
* довжина шляху не залежить від монотонної репараметризації (`length_reparam`);
* натуральна параметризація: `M = M₀ ∘ s` і `M₀` має одиничну швидкість (`natural_param`,
  `natural_param_unit_speed`).
-/

namespace Atlas.An0409

open MeasureTheory Set

/-- Теорема 81 (IV, 9; 3): `∫ₐᵇ + ∫_b^c + ∫_c^a = 0`. -/
theorem chasles {f : ℝ → ℝ} {a b c : ℝ} (hab : IntervalIntegrable f volume a b)
    (hbc : IntervalIntegrable f volume b c) :
    (∫ x in a..b, f x) + (∫ x in b..c, f x) + ∫ x in c..a, f x = 0 := by
  rw [intervalIntegral.integral_add_adjacent_intervals hab hbc, intervalIntegral.integral_symm a c]
  ring

/-- Наслідок 1 теореми 83: невизначений інтеграл від локально інтегровної функції за мірою
Лебега неперервний (точки мають міру нуль). -/
theorem cor1 {f : ℝ → ℝ} (hf : ∀ a b : ℝ, IntervalIntegrable f volume a b) (c : ℝ) :
    Continuous fun x => ∫ t in c..x, f t :=
  intervalIntegral.continuous_primitive hf c

/-- Теорема 83₂: `V([a, c]) = V([a, b]) + V([b, c])`. -/
theorem thm83_2 {E : Type*} [PseudoEMetricSpace E] (f : ℝ → E) {a b c : ℝ} (hab : a ≤ b)
    (hbc : b ≤ c) :
    eVariationOn f (Icc a b) + eVariationOn f (Icc b c) = eVariationOn f (Icc a c) := by
  have h := eVariationOn.Icc_add_Icc f (s := univ) hab hbc (mem_univ b)
  simpa using h

/-- Теорема 84: значення функції обмеженої варіації відрізняються не більше ніж на `V`. -/
theorem thm84 {E : Type*} [PseudoEMetricSpace E] (f : ℝ → E) {s : Set ℝ} {x y : ℝ}
    (hx : x ∈ s) (hy : y ∈ s) : edist (f x) (f y) ≤ eVariationOn f s :=
  eVariationOn.edist_le f hx hy

/-- Ліпшицева функція має локально обмежену варіацію (с. 687). -/
theorem lipschitz_bv {E : Type*} [PseudoMetricSpace E] {f : ℝ → E} {C : NNReal} {s : Set ℝ}
    (hf : LipschitzOnWith C f s) : LocallyBoundedVariationOn f s :=
  hf.locallyBoundedVariationOn

/-- Монотонна функція має локально обмежену варіацію (доведення теореми 86). -/
theorem monotone_bv {f : ℝ → ℝ} {s : Set ℝ} (hf : MonotoneOn f s) :
    LocallyBoundedVariationOn f s :=
  hf.locallyBoundedVariationOn

/-- Теорема 86 (Жордан): дійсна функція локально обмеженої варіації — різниця двох зростаючих. -/
theorem thm86 {f : ℝ → ℝ} {s : Set ℝ} (hf : LocallyBoundedVariationOn f s) :
    ∃ p q : ℝ → ℝ, MonotoneOn p s ∧ MonotoneOn q s ∧ f = p - q :=
  hf.exists_monotoneOn_sub_monotoneOn

/-- Теорема 84₂ (справа): якщо `M` має обмежену варіацію і неперервна справа в `x`, то функція
варіації `x ↦ V([a, x]; M)` (зі знаком, `variationOnFromTo`) теж неперервна справа в `x`; і навпаки. -/
theorem thm84_2_right {M : ℝ → ℝ} {s : Set ℝ} (hM : BoundedVariationOn M s) {a x : ℝ}
    (ha : a ∈ s) (hx : x ∈ s) :
    ContinuousWithinAt (variationOnFromTo M s a) (s ∩ Ici x) x ↔
      ContinuousWithinAt M (s ∩ Ici x) x :=
  hM.continuousWithinAt_variationOnFromTo_inter_Ici_iff ha hx

/-- Теорема 87 / наслідок (IV, 9; 35), якісна частина: невизначений інтеграл від інтегровної
`p` має обмежену варіацію на відрізку. -/
theorem thm87_bv {p : ℝ → ℝ} {a b c : ℝ} (hp : IntervalIntegrable p volume a b)
    (hc : c ∈ uIcc a b) : BoundedVariationOn (fun x => ∫ t in c..x, p t) (uIcc a b) :=
  (hp.absolutelyContinuousOnInterval_intervalIntegral hc).boundedVariationOn

/-- Еквівалентні шляхи мають однакову довжину (с. 702): `V(M ∘ ξ) = V(M)` для монотонної
заміни параметра `ξ` (довжина рахується на образі `ξ '' t`). -/
theorem length_reparam {E : Type*} [PseudoEMetricSpace E] (M : ℝ → E) {t : Set ℝ} (ξ : ℝ → ℝ)
    (hξ : MonotoneOn ξ t) : eVariationOn (M ∘ ξ) t = eVariationOn M (ξ '' t) :=
  eVariationOn.comp_eq_of_monotoneOn M ξ hξ

/-- Натуральна параметризація (с. 704): `M(t) = M₀(s(t))`, де `s(t)` — криволінійна абсциса
(`variationOnFromTo M S a t`). -/
theorem natural_param {E : Type*} [PseudoEMetricSpace E] {M : ℝ → E} {S : Set ℝ}
    (hM : LocallyBoundedVariationOn M S) {a b : ℝ} (ha : a ∈ S) (hb : b ∈ S) :
    edist (naturalParameterization M S a (variationOnFromTo M S a b)) (M b) = 0 :=
  edist_naturalParameterization_eq_zero hM ha hb

/-- (IV, 9; 37₃): `M₀` має одиничну швидкість — дуга `[s', s'']` має довжину `s'' − s'`. -/
theorem natural_param_unit_speed {E : Type*} [PseudoEMetricSpace E] {M : ℝ → E} {S : Set ℝ}
    (hM : LocallyBoundedVariationOn M S) {a : ℝ} (ha : a ∈ S) :
    HasUnitSpeedOn (naturalParameterization M S a) (variationOnFromTo M S a '' S) :=
  has_unit_speed_naturalParameterization M hM ha

end Atlas.An0409
