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

end Atlas.An0403
