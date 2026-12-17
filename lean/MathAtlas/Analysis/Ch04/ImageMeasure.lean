/-
Шварц, гл. IV §6: образ міри при відображенні. Власні (proper) відображення — теорема 56 (власне
відображення замкнене), означення через прообрази компактів і «неперервність на нескінченності»
(наслідок теореми 55), неперервне відображення компакта власне. Образ міри — `Measure.map`:
наслідок 1 теореми 60 (міра прообразу), наслідок 2 (повна маса), теорема 60 (заміна змінної),
теорема 61 (транзитивність), (IV, 6; 21) — перенесення мас Дірака, лінійність (58, 4°),
(IV, 6; 24₄) — інваріантність dx щодо зсуву, (IV, 6; 28) — d(x/k) = dx/|k|.
-/
import Mathlib

namespace Atlas.An0406

open MeasureTheory Filter Topology

section Proper

variable {X Y : Type*} [TopologicalSpace X] [TopologicalSpace Y] {H : X → Y}

/-- Означення власного відображення (с. 618) — у Mathlib `IsProperMap`; для гаусдорфового локально
компактного `Y` це точно «неперервне, і прообраз кожного компакта — компакт». -/
theorem proper_iff [T2Space Y] [LocallyCompactSpace Y] :
    IsProperMap H ↔ Continuous H ∧ ∀ ⦃K⦄, IsCompact K → IsCompact (H ⁻¹' K) :=
  isProperMap_iff_isCompact_preimage

/-- «Неперервне на нескінченності» (наслідок теореми 55): власне ⇔ неперервне і `H(x) → ∞`, коли
`x → ∞` (фільтр `cocompact` — доповнення компактів). -/
theorem proper_iff_tendsto [T2Space Y] [LocallyCompactSpace Y] :
    IsProperMap H ↔ Continuous H ∧ Tendsto H (cocompact X) (cocompact Y) :=
  isProperMap_iff_tendsto_cocompact

/-- Неперервне відображення компактного простору у гаусдорфів — власне (с. 619). -/
theorem proper_of_compact [CompactSpace X] [T2Space Y] (hH : Continuous H) : IsProperMap H :=
  hH.isProperMap

/-- Теорема 56: образ замкненої множини при власному відображенні замкнений. -/
theorem thm56 (hH : IsProperMap H) : IsClosedMap H :=
  hH.isClosedMap

/-- Приклад с. 620: `x ↦ x³` — власне відображення прямої: `|x³| → ∞`, коли `|x| → ∞`. -/
theorem cube_proper : IsProperMap (fun x : ℝ => x ^ 3) := by
  rw [proper_iff_tendsto, cocompact_eq_atBot_atTop]
  refine ⟨continuous_pow 3, Tendsto.sup ?_ ?_⟩
  · have e : (fun x : ℝ => x ^ 3) = fun x => -((-x) ^ 3) := by ext; ring
    rw [e]
    exact (tendsto_neg_atTop_atBot.comp
      ((tendsto_pow_atTop (by norm_num)).comp tendsto_neg_atBot_atTop)).mono_right le_sup_left
  · exact (tendsto_pow_atTop (by norm_num)).mono_right le_sup_right

end Proper

section Image

variable {α β γ : Type*} [MeasurableSpace α] [MeasurableSpace β] [MeasurableSpace γ]
  {μ : Measure α} {H : α → β} {K : β → γ}

/-- Наслідок 1 теореми 60, (IV, 6; 12): `Hμ(B) = μ(H⁻¹(B))`. -/
theorem cor1 (hH : Measurable H) {B : Set β} (hB : MeasurableSet B) :
    μ.map H B = μ (H ⁻¹' B) :=
  Measure.map_apply hH hB

/-- Наслідок 2, (IV, 6; 13): повна маса зберігається, `‖Hμ‖ = ‖μ‖` для μ ≥ 0. -/
theorem cor2 (hH : Measurable H) : μ.map H Set.univ = μ Set.univ := by
  rw [Measure.map_apply hH MeasurableSet.univ, Set.preimage_univ]

/-- Теорема 60, (IV, 6; 10): `∫ f d(Hμ) = ∫ f(H(x)) dμ(x)`. -/
theorem thm60 {G : Type*} [NormedAddCommGroup G] [NormedSpace ℝ G] (hH : Measurable H) {f : β → G}
    (hf : AEStronglyMeasurable f (μ.map H)) : ∫ y, f y ∂μ.map H = ∫ x, f (H x) ∂μ :=
  integral_map hH.aemeasurable hf

/-- Теорема 61 (транзитивність): `K(Hμ) = (K ∘ H)μ`. -/
theorem thm61 (hH : Measurable H) (hK : Measurable K) : (μ.map H).map K = μ.map (K ∘ H) :=
  Measure.map_map hK hH

/-- (IV, 6; 21): `H δ_(a) = δ_(H(a))` — маса переноситься в образ точки. -/
theorem image_dirac (hH : Measurable H) (a : α) : (Measure.dirac a).map H = Measure.dirac (H a) :=
  Measure.map_dirac' hH a

/-- Теорема 58, 4°: `μ ↦ Hμ` лінійне. -/
theorem linear (hH : Measurable H) (μ₁ μ₂ : Measure α) (c : ENNReal) :
    (μ₁ + c • μ₂).map H = μ₁.map H + c • μ₂.map H := by
  rw [Measure.map_add _ _ hH, Measure.map_smul]
  exact hH.aemeasurable

/-- (IV, 6; 24₄): `d(x − h) = dx` — міра Лебега інваріантна щодо зсувів. -/
theorem translate_lebesgue (h : ℝ) : (volume : Measure ℝ).map (h + ·) = volume :=
  Measure.IsAddLeftInvariant.map_add_left_eq_self h

/-- (IV, 6; 28): `d(x/k) = dx/|k|` — образ dx при гомотетії `x ↦ kx`. -/
theorem dilate_lebesgue {k : ℝ} (hk : k ≠ 0) :
    (volume : Measure ℝ).map (k * ·) = ENNReal.ofReal |k⁻¹| • volume :=
  Real.map_volume_mul_left hk

end Image

end Atlas.An0406
