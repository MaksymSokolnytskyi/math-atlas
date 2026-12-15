import Mathlib

/-!
Шварц, т. 1, гл. II §11 — повні метричні простори: послідовності Коші, повнота, замкненість,
добуток, продовження рівномірно неперервних відображень, теорема Ф. Рісса.
Нотатка: vault/analysis/02-topology/02.11-completeness/an.02.11 Complete metric spaces.md
-/

namespace Atlas.An0211

open Filter Topology Set

variable {E : Type*} [MetricSpace E]

/-- Теорема 39 (а): підпослідовність послідовності Коші — послідовність Коші. -/
theorem cauchy_subseq {u : ℕ → E} (hu : CauchySeq u) {φ : ℕ → ℕ} (hφ : StrictMono φ) :
    CauchySeq (u ∘ φ) :=
  hu.comp_tendsto hφ.tendsto_atTop

/-- Теорема 39 (б): послідовність Коші обмежена. -/
theorem cauchy_bounded {u : ℕ → E} (hu : CauchySeq u) : ∃ R > 0, ∀ m n, dist (u m) (u n) < R :=
  cauchySeq_bdd hu

/-- Теорема 40 / наслідок 2: якщо підпослідовність послідовності Коші збігається, збігається вся. -/
theorem cauchy_of_subseq {u : ℕ → E} (hu : CauchySeq u) {φ : ℕ → ℕ} (hφ : StrictMono φ) {a : E}
    (ha : Tendsto (u ∘ φ) atTop (𝓝 a)) : Tendsto u atTop (𝓝 a) :=
  tendsto_nhds_of_cauchySeq_of_subseq hu hφ.tendsto_atTop ha

/-- Теорема 41: простір, у якому замкнені кулі компактні (proper), повний. -/
theorem proper_complete [ProperSpace E] : CompleteSpace E :=
  inferInstance

/-- Теорема 41: компакт повний. -/
theorem compact_complete {K : Set E} (hK : IsCompact K) : IsComplete K :=
  hK.isComplete

/-- Теорема 41: скінченновимірний нормований простір повний. -/
theorem findim_complete (V : Type*) [NormedAddCommGroup V] [NormedSpace ℝ V]
    [FiniteDimensional ℝ V] : CompleteSpace V :=
  FiniteDimensional.completeSpace ℝ V

/-- Теорема 42: повна підмножина замкнена. -/
theorem complete_closed {F : Set E} (hF : IsComplete F) : IsClosed F :=
  hF.isClosed

/-- Теорема 42, наслідок 1: `ℚ` не повний. -/
theorem rat_not_complete : ¬CompleteSpace ℚ := by
  intro h
  have hc : IsComplete (range ((↑) : ℚ → ℝ)) :=
    (completeSpace_iff_isComplete_range Rat.isUniformEmbedding_coe_real.isUniformInducing).mp h
  have hall : range ((↑) : ℚ → ℝ) = univ := by
    rw [← hc.isClosed.closure_eq]
    exact Rat.denseRange_cast.closure_range
  obtain ⟨q, hq⟩ : Real.sqrt 2 ∈ range ((↑) : ℚ → ℝ) := hall ▸ mem_univ _
  exact irrational_sqrt_two ⟨q, hq⟩

/-- Теорема 42, наслідок 2: скінченновимірний підпростір нормованого простору замкнений. -/
theorem findim_subspace_closed {V : Type*} [NormedAddCommGroup V] [NormedSpace ℝ V]
    (M : Submodule ℝ V) [FiniteDimensional ℝ M] : IsClosed (M : Set V) :=
  M.isClosed_of_finiteDimensional

/-- Теорема 43: замкнена частина повного простору повна. -/
theorem closed_complete [CompleteSpace E] {F : Set E} (hF : IsClosed F) : IsComplete F :=
  hF.isComplete

/-- Теорема 44: добуток повних просторів повний. -/
theorem prod_complete {E₁ E₂ : Type*} [MetricSpace E₁] [MetricSpace E₂] [CompleteSpace E₁]
    [CompleteSpace E₂] : CompleteSpace (E₁ × E₂) :=
  inferInstance

/-- Теорема 45: рівномірно неперервне відображення щільної частини в повний простір
продовжується до рівномірно неперервного на всьому просторі. -/
theorem uc_extension {F : Type*} [MetricSpace F] [CompleteSpace F] {s : Set E} (hs : Dense s)
    {f : s → F} (hf : UniformContinuous f) :
    ∃ g : E → F, UniformContinuous g ∧ ∀ x : s, g x = f x :=
  ⟨((isUniformInducing_val s).isDenseInducing hs.denseRange_subtypeVal).extend f,
    uniformContinuous_uniformly_extend (isUniformInducing_val s) hs.denseRange_subtypeVal hf,
    fun x => uniformly_extend_of_ind (isUniformInducing_val s) hs.denseRange_subtypeVal hf x⟩

/-- Теорема 45₂ (Ф. Рісс): локально компактний нормований простір скінченновимірний. -/
theorem riesz {V : Type*} [NormedAddCommGroup V] [NormedSpace ℝ V] [LocallyCompactSpace V] :
    FiniteDimensional ℝ V :=
  FiniteDimensional.of_locallyCompactSpace ℝ

end Atlas.An0211
