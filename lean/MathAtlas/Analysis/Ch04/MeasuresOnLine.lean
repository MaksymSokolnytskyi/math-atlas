import Mathlib

/-!
# an.04.09 Міри Радона на прямій (Шварц, гл. IV §9, с. 682–741)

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
  `natural_param_unit_speed`);
* теорема 89 — невизначений інтеграл неперервної функції є первісною (`thm89`), (IV, 9; 38₃) (`eq38_3`);
* наслідок 1 теореми 90, п. 1 — обмежена похідна ⇒ ліпшицевість (`cor90_1`);
* теорема 91 при `m = 2` (`thm91_two`); теорема 92, 1° — інтегрування частинами (`thm92`);
* заміна змінної в простому інтегралі (`change_of_var`, теорема 93);
* наслідки 1–2 теореми 97 — інтегровність `x^s` біля нуля й на нескінченності (`cor97_1_zero`,
  `cor97_1_infty`, `cor97_2`), (IV, 9; 76) (`eq76_infty`); (IV, 9; 95) — `∫_a^{-δ} + ∫_δ^b` від `1/x`
  не залежить від `δ` (`eq95`).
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

/-- Теорема 89 (неперервна `f`): невизначений інтеграл має похідну `f x`. -/
theorem thm89 {f : ℝ → ℝ} (hf : Continuous f) (c x : ℝ) :
    HasDerivAt (fun x => ∫ t in c..x, f t) (f x) x :=
  (hf.integral_hasStrictDerivAt c x).hasDerivAt

/-- Зауваження 1° (IV, 9; 38₃): `F(b) - F(a) = ∫ₐᵇ f` для первісної `F`. -/
theorem eq38_3 {F f : ℝ → ℝ} {a b : ℝ} (hF : ∀ x ∈ uIcc a b, HasDerivAt F (f x) x)
    (hf : IntervalIntegrable f volume a b) : ∫ x in a..b, f x = F b - F a :=
  intervalIntegral.integral_eq_sub_of_hasDerivAt hF hf

/-- Наслідок 1 теореми 90, п. 1: похідна з нормою `≤ C` скрізь ⇒ `C`-ліпшицева. -/
theorem cor90_1 {F : ℝ → ℝ} {C : NNReal} (hF : Differentiable ℝ F)
    (h : ∀ x, ‖deriv F x‖₊ ≤ C) : LipschitzWith C F :=
  lipschitzWith_of_nnNorm_deriv_le hF h

/-- Теорема 91 при `m = 2`: `F₂(x) = ∫_c^x (x - ξ) f(ξ) dξ` має похідну `F₁(x) = ∫_c^x f`. -/
theorem thm91_two {f : ℝ → ℝ} (hf : Continuous f) (c x : ℝ) :
    HasDerivAt (fun x => ∫ ξ in c..x, (x - ξ) * f ξ) (∫ ξ in c..x, f ξ) x := by
  have h1 : (fun x => ∫ ξ in c..x, (x - ξ) * f ξ) =
      fun x => x * (∫ ξ in c..x, f ξ) - ∫ ξ in c..x, ξ * f ξ := by
    funext y
    rw [← intervalIntegral.integral_const_mul, ← intervalIntegral.integral_sub]
    · congr 1
      funext ξ
      ring
    · exact (continuous_const.mul hf).intervalIntegrable _ _
    · exact (continuous_id.mul hf).intervalIntegrable _ _
  rw [h1]
  have hF := (hf.integral_hasStrictDerivAt c x).hasDerivAt
  have hG := ((continuous_id.mul hf).integral_hasStrictDerivAt c x).hasDerivAt
  have := ((hasDerivAt_id x).mul hF).sub hG
  simp only [id, Pi.mul_apply, one_mul, add_sub_cancel_right] at this
  exact this

/-- Теорема 92, 1° (IV, 9; 54) для дійсних функцій і `B(u, v) = u v`. -/
theorem thm92 {u v u' v' : ℝ → ℝ} {a b : ℝ} (hu : ∀ x ∈ uIcc a b, HasDerivAt u (u' x) x)
    (hv : ∀ x ∈ uIcc a b, HasDerivAt v (v' x) x) (hu' : IntervalIntegrable u' volume a b)
    (hv' : IntervalIntegrable v' volume a b) :
    ∫ x in a..b, u x * v' x = u b * v b - u a * v a - ∫ x in a..b, u' x * v x :=
  intervalIntegral.integral_mul_deriv_eq_deriv_mul hu hv hu' hv'

/-- Теорема 93 (заміна змінної, наступна частина) — тут лише формула для неперервних `f`, `ξ ∈ C¹`. -/
theorem change_of_var {f ξ ξ' : ℝ → ℝ} {α β : ℝ} (hf : Continuous f)
    (hξ : ∀ t ∈ uIcc α β, HasDerivAt ξ (ξ' t) t) (hξ' : ContinuousOn ξ' (uIcc α β)) :
    ∫ t in α..β, f (ξ t) * ξ' t = ∫ x in ξ α..ξ β, f x := by
  rw [← intervalIntegral.integral_comp_mul_deriv hξ hξ' hf]
  rfl

/-- Наслідок 1 теореми 97: `1/x^α` інтегровна на `]0, t[` ⇔ `α < 1` (тут `s = -α`). -/
theorem cor97_1_zero {s t : ℝ} (ht : 0 < t) :
    IntegrableOn (fun x : ℝ ↦ x ^ s) (Ioo 0 t) ↔ -1 < s :=
  intervalIntegral.integrableOn_Ioo_rpow_iff ht

/-- Наслідок 1 теореми 97: `1/x^α` інтегровна на `]t, +∞[` ⇔ `α > 1`. -/
theorem cor97_1_infty {s t : ℝ} (ht : 0 < t) :
    IntegrableOn (fun x : ℝ ↦ x ^ s) (Ioi t) ↔ s < -1 :=
  integrableOn_Ioi_rpow_iff ht

/-- (IV, 9; 76) на нескінченності: `∫_{]c,+∞[} x^s dx = -c^(s+1)/(s+1)` при `s < -1`. -/
theorem eq76_infty {s c : ℝ} (hs : s < -1) (hc : 0 < c) :
    ∫ x in Ioi c, x ^ s = -c ^ (s + 1) / (s + 1) :=
  integral_Ioi_rpow_of_lt hs hc

/-- Наслідок 2 теореми 97: для комплексного показника важить лише `Re`. -/
theorem cor97_2 {s : ℂ} {t : ℝ} (ht : 0 < t) :
    IntegrableOn (fun x : ℝ ↦ (x : ℂ) ^ s) (Ioi t) ↔ s.re < -1 :=
  integrableOn_Ioi_cpow_iff ht

/-- (IV, 9; 95): сума `∫_a^{-δ} + ∫_δ^b` від `1/x` не залежить від `δ` і дорівнює `ln (b/|a|)`. -/
theorem eq95 {a b δ : ℝ} (ha : a < -δ) (hδ : 0 < δ) (hb : δ < b) :
    (∫ x in a..(-δ), x⁻¹) + (∫ x in δ..b, x⁻¹) = Real.log (b / -a) := by
  have h1 : (0 : ℝ) ∉ uIcc a (-δ) := by
    rw [uIcc_of_le (by linarith)]; intro h; linarith [h.2]
  have h2 : (0 : ℝ) ∉ uIcc δ b := by
    rw [uIcc_of_le hb.le]; intro h; linarith [h.1]
  rw [integral_inv h1, integral_inv h2, ← Real.log_mul]
  · congr 1; field_simp
  · exact div_ne_zero (by linarith) (by linarith)
  · exact div_ne_zero (by linarith) hδ.ne'

end Atlas.An0409
