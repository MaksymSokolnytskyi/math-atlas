import Mathlib

/-!
# Шварц, гл. IV §3 — продовження додатної міри (частина 1: міра множин)

У mathlib міра — функція множин, а не функціонал на `𝒞_K`; зв'язок (теорема Ріса) — у
`MeasureTheory.Measure` ↔ `RieszMarkovKakutani`. Тут — властивості з теореми 19 і довкола неї.

* монотонність і зліченна підадитивність (IV, 3; 6): `outer_mono`, `outer_iUnion_le`;
* σ-адитивність для неперетинних вимірних (IV, 3; 7₃), (IV, 3; 8): `additive_disjoint`;
* неперервність знизу (IV, 3; 9) і зверху для скінченної міри: `from_below`, `from_above`;
* контрприклад до 5° без скінченності: `tails_infinite`, `tails_empty`;
* відкриті й замкнені множини — борелівські, отже вимірні (теорема 19, 1°): `open_meas`, `closed_meas`;
* інтервали: `volume_open_interval`; зліченні множини мають міру 0: `rationals_null`.

Частина 2: `null_iUnion` (теорема 20), `ae_countable_and` (21), `comp_continuous` (22),
`limit_measurable`, `limit_ae_measurable` (23), `step_approx_tendsto` (23₂).
-/

namespace Atlas.An0403

open MeasureTheory Set Filter Topology ENNReal Function

variable {α : Type*} [MeasurableSpace α] (μ : Measure α)

/-- `A ⊂ B ⇒ μ*(A) ≤ μ*(B)` (с. 494). -/
theorem outer_mono {A B : Set α} (h : A ⊆ B) : μ A ≤ μ B := measure_mono h

/-- (IV, 3; 6): `μ*(⋃ Aₙ) ≤ Σ μ*(Aₙ)` для довільних множин. -/
theorem outer_iUnion_le (A : ℕ → Set α) : μ (⋃ n, A n) ≤ ∑' n, μ (A n) := measure_iUnion_le A

/-- (IV, 3; 8) з рівністю: неперетинні вимірні множини. -/
theorem additive_disjoint {A : ℕ → Set α} (hd : Pairwise (Disjoint on A))
    (hm : ∀ n, MeasurableSet (A n)) : μ (⋃ n, A n) = ∑' n, μ (A n) := measure_iUnion hd hm

/-- Теорема 19, 4°: зростаючі множини — `μ(⋃ Aₙ) = lim μ(Aₙ)`. -/
theorem from_below {A : ℕ → Set α} (hm : Monotone A) :
    Tendsto (fun n => μ (A n)) atTop (𝓝 (μ (⋃ n, A n))) := tendsto_measure_iUnion_atTop hm

/-- Теорема 19, 5°: спадні вимірні множини, одна зі скінченною мірою. -/
theorem from_above {A : ℕ → Set α} (hs : ∀ n, MeasurableSet (A n)) (hm : Antitone A)
    (hf : ∃ n, μ (A n) ≠ ∞) : Tendsto (fun n => μ (A n)) atTop (𝓝 (μ (⋂ n, A n))) :=
  tendsto_measure_iInter_atTop (fun n => (hs n).nullMeasurableSet) hm hf

/-- Контрприклад до 5° без умови скінченності: `[n, +∞[` має нескінченну міру… -/
theorem tails_infinite (n : ℕ) : volume (Ici (n : ℝ)) = ∞ := Real.volume_Ici

/-- …а перетин порожній. -/
theorem tails_empty : (⋂ n : ℕ, Ici (n : ℝ)) = ∅ := by
  ext x
  simp only [mem_iInter, mem_Ici, mem_empty_iff_false, iff_false, not_forall, not_le]
  obtain ⟨n, hn⟩ := exists_nat_gt x
  exact ⟨n, hn⟩

/-- Теорема 19, 1°: відкриті множини вимірні. -/
theorem open_meas {X : Type*} [TopologicalSpace X] [MeasurableSpace X] [OpensMeasurableSpace X]
    {U : Set X} (h : IsOpen U) : MeasurableSet U := h.measurableSet

/-- Теорема 19, 1°: замкнені множини вимірні. -/
theorem closed_meas {X : Type*} [TopologicalSpace X] [MeasurableSpace X] [OpensMeasurableSpace X]
    {F : Set X} (h : IsClosed F) : MeasurableSet F := h.measurableSet

/-- (IV, 3; 5): `μ*(]a, b[) = b − a` для `dx`. -/
theorem volume_open_interval (a b : ℝ) : volume (Ioo a b) = ENNReal.ofReal (b - a) :=
  Real.volume_Ioo

/-- Зліченна множина має міру нуль; зокрема `ℚ ⊂ ℝ`. -/
theorem rationals_null : volume (range ((↑) : ℚ → ℝ)) = 0 :=
  (countable_range _).measure_zero _

/-! ## Частина 2: нуль-множини, «майже всюди», вимірні функції (с. 506–519) -/

/-- Теорема 20: зліченне об'єднання нуль-множин — нуль-множина. -/
theorem null_iUnion {s : ℕ → Set α} (h : ∀ n, μ (s n) = 0) : μ (⋃ n, s n) = 0 :=
  measure_iUnion_null h

/-- Теорема 21: зліченна кон'юнкція властивостей, що виконуються м. в., виконується м. в. -/
theorem ae_countable_and {p : α → ℕ → Prop} (h : ∀ n, ∀ᵐ a ∂μ, p a n) :
    ∀ᵐ a ∂μ, ∀ n, p a n :=
  ae_all_iff.mpr h

/-- Теорема 22: неперервна ∘ вимірна — вимірна. -/
theorem comp_continuous {β γ : Type*} [TopologicalSpace β] [MeasurableSpace β] [BorelSpace β]
    [TopologicalSpace γ] [MeasurableSpace γ] [BorelSpace γ] {f : α → β} {g : β → γ}
    (hf : Measurable f) (hg : Continuous g) : Measurable (g ∘ f) :=
  hg.measurable.comp hf

/-- Теорема 23: поточкова границя вимірних функцій у метризовний простір вимірна. -/
theorem limit_measurable {β : Type*} [TopologicalSpace β]
    [TopologicalSpace.PseudoMetrizableSpace β] [MeasurableSpace β] [BorelSpace β]
    {f : ℕ → α → β} {g : α → β} (hf : ∀ n, Measurable (f n)) (lim : Tendsto f atTop (𝓝 g)) :
    Measurable g :=
  measurable_of_tendsto_metrizable hf lim

/-- Теорема 23 у формі «м. в.»: м. в. границя (м. в.) вимірних функцій м. в. вимірна. -/
theorem limit_ae_measurable {β : Type*} [TopologicalSpace β]
    [TopologicalSpace.PseudoMetrizableSpace β] [MeasurableSpace β] [BorelSpace β]
    {f : ℕ → α → β} {g : α → β} (hf : ∀ n, AEMeasurable (f n) μ)
    (h : ∀ᵐ x ∂μ, Tendsto (fun n => f n x) atTop (𝓝 (g x))) : AEMeasurable g μ :=
  aemeasurable_of_tendsto_metrizable_ae atTop hf h

/-- Теорема 23₂ (⇒): етажні наближення за щільною послідовністю (`approxOn` — та сама побудова,
що в Шварца: найближча точка з перших n членів щільної послідовності) збігаються до f. -/
theorem step_approx_tendsto {β : Type*} [MeasurableSpace β] [PseudoEMetricSpace β]
    [OpensMeasurableSpace β] {f : α → β} (hf : Measurable f) {s : Set β} {y₀ : β} (h₀ : y₀ ∈ s)
    [TopologicalSpace.SeparableSpace s] {x : α} (hx : f x ∈ closure s) :
    Tendsto (fun n => SimpleFunc.approxOn f hf s y₀ h₀ n x) atTop (𝓝 (f x)) :=
  SimpleFunc.tendsto_approxOn hf h₀ hx

end Atlas.An0403
