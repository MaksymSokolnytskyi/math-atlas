import Mathlib

/-!
Шварц, т. 1, гл. II §8 — властивості неперервних функцій на компактних просторах.
Нотатка: vault/analysis/02-topology/02.08-continuity-on-compacts/an.02.08 Continuous functions on compact spaces.md
-/

namespace Atlas.An0208

open Set Metric Topology Filter Polynomial

/-- Теорема 28: неперервний образ компакта компактний. -/
theorem image_compact {X Y : Type*} [TopologicalSpace X] [TopologicalSpace Y] {K : Set X}
    (hK : IsCompact K) {f : X → Y} (hf : Continuous f) : IsCompact (f '' K) :=
  hK.image hf

/-- Наслідок: неперервна бієкція компакта на гаусдорфів простір — гомеоморфізм. -/
noncomputable def homeoOfBij {X Y : Type*} [TopologicalSpace X] [TopologicalSpace Y]
    [CompactSpace X] [T2Space Y] (f : X ≃ Y) (hf : Continuous f) : X ≃ₜ Y :=
  hf.homeoOfEquivCompactToT2

/-- Зауваження: прообраз компакта не мусить бути компактним (стале відображення `ℝ → ℝ`). -/
theorem preimage_not_compact : ¬IsCompact ((fun _ : ℝ => (0 : ℝ)) ⁻¹' {0}) := by
  simpa using noncompact_univ ℝ

/-- Теорема 29: неперервна функція на непорожньому компакті досягає максимуму… -/
theorem attains_max {X : Type*} [TopologicalSpace X] {K : Set X} (hK : IsCompact K)
    (hne : K.Nonempty) {f : X → ℝ} (hf : ContinuousOn f K) : ∃ c ∈ K, ∀ x ∈ K, f x ≤ f c :=
  hK.exists_isMaxOn hne hf

/-- …і мінімуму. -/
theorem attains_min {X : Type*} [TopologicalSpace X] {K : Set X} (hK : IsCompact K)
    (hne : K.Nonempty) {f : X → ℝ} (hf : ContinuousOn f K) : ∃ c ∈ K, ∀ x ∈ K, f c ≤ f x :=
  hK.exists_isMinOn hne hf

/-- Наслідок 1: додатна неперервна функція на компакті відокремлена від нуля. -/
theorem pos_bound {X : Type*} [TopologicalSpace X] {K : Set X} (hK : IsCompact K)
    (hne : K.Nonempty) {f : X → ℝ} (hf : ContinuousOn f K) (hpos : ∀ x ∈ K, 0 < f x) :
    ∃ δ > 0, ∀ x ∈ K, δ ≤ f x := by
  obtain ⟨c, hc, hmin⟩ := attains_min hK hne hf
  exact ⟨f c, hpos c hc, hmin⟩

/-- Зауваження: без компактності максимум може не досягатися — `arctan` на `ℝ`. -/
theorem arctan_no_max : ¬∃ c : ℝ, ∀ x, Real.arctan x ≤ Real.arctan c := by
  rintro ⟨c, hc⟩
  have := hc (c + 1)
  have := Real.arctan_strictMono (lt_add_one c)
  linarith

/-- (II, 8; 1): `|d(a', F) − d(a, F)| ≤ d(a, a')`, тобто відстань до множини 1-ліпшицева. -/
theorem infDist_lipschitz {E : Type*} [MetricSpace E] (F : Set E) :
    LipschitzWith 1 (fun a => infDist a F) :=
  lipschitz_infDist_pt F

/-- `d(a, F) = 0 ⇔ a ∈ F` для замкненої непорожньої `F`. -/
theorem infDist_zero_iff {E : Type*} [MetricSpace E] {F : Set E} (hF : IsClosed F)
    (hne : F.Nonempty) (a : E) : infDist a F = 0 ↔ a ∈ F := by
  rw [← mem_closure_iff_infDist_zero hne, hF.closure_eq]

/-- Найближча точка існує, якщо замкнені кулі компактні (`ProperSpace`), напр. у `ℝⁿ`. -/
theorem nearest_point {E : Type*} [MetricSpace E] [ProperSpace E] {F : Set E} (hF : IsClosed F)
    (hne : F.Nonempty) (a : E) : ∃ c ∈ F, infDist a F = dist a c :=
  hF.exists_infDist_eq_dist hne a

/-- Теорема 30 (Д'Аламбер): многочлен додатного степеня над `ℂ` має корінь. -/
theorem dalembert (P : ℂ[X]) (hP : 0 < P.degree) : ∃ z, P.IsRoot z :=
  Complex.exists_root hP

/-- Теорема 30₂: напівнеперервна зверху функція на компакті досягає максимуму. -/
theorem usc_attains_max {X : Type*} [TopologicalSpace X] {K : Set X} (hK : IsCompact K)
    (hne : K.Nonempty) {f : X → ℝ} (hf : UpperSemicontinuousOn f K) :
    ∃ c ∈ K, ∀ x ∈ K, f x ≤ f c :=
  hf.exists_isMaxOn hne hK

/-- Ліпшицева функція рівномірно неперервна. -/
theorem lipschitz_uc {E F : Type*} [MetricSpace E] [MetricSpace F] {k : NNReal} {f : E → F}
    (hf : LipschitzWith k f) : UniformContinuous f :=
  hf.uniformContinuous

/-- `x²` не рівномірно неперервна на `ℝ` (с. 87). -/
theorem sq_not_uc : ¬UniformContinuous (fun x : ℝ => x ^ 2) := by
  rw [Metric.uniformContinuous_iff]
  push Not
  refine ⟨1, one_pos, fun η hη => ⟨1 / η, 1 / η + η / 2, ?_, ?_⟩⟩
  · rw [Real.dist_eq]
    rw [show 1 / η - (1 / η + η / 2) = -(η / 2) by ring, abs_neg, abs_of_pos (by positivity)]
    linarith
  · rw [Real.dist_eq, abs_sub_comm]
    have h : (1 / η + η / 2) ^ 2 - (1 / η) ^ 2 = 1 + η ^ 2 / 4 := by field_simp; ring
    rw [h, abs_of_pos (by positivity)]
    nlinarith [sq_nonneg η]

/-- Теорема 31 (Гейне–Кантор): неперервне відображення компактного метричного простору
рівномірно неперервне. -/
theorem heine_cantor {E F : Type*} [MetricSpace E] [CompactSpace E] [MetricSpace F] {f : E → F}
    (hf : Continuous f) : UniformContinuous f :=
  CompactSpace.uniformContinuous_of_continuous hf

/-- Те саме на компактній частині: `x²` рівномірно неперервна на `[0, R]`. -/
theorem sq_uc_on (R : ℝ) : UniformContinuousOn (fun x : ℝ => x ^ 2) (Icc 0 R) :=
  isCompact_Icc.uniformContinuousOn_of_continuous (continuous_pow 2).continuousOn

end Atlas.An0208
