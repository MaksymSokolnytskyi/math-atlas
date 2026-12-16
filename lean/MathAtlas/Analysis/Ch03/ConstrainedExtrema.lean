import Mathlib

/-!
# Шварц, гл. III §10: умовні екстремуми

Теорема 34 (множники Лагранжа) у формі mathlib (з множником Λ₀ при f — «правило Фрітца
Джона»), нерівності Гельдера (теорема 36) і Мінковського (теорема 35), середнє геометричне
≤ середнього арифметичного (наслідок 2₂), приклад до зауваження с. 356–357.
-/

namespace Atlas.An0310

/-- Теорема 34 (форма mathlib): у точці умовного екстремуму φ на {fᵢ = fᵢ(x₀)} існують
множники (Λ, Λ₀) ≠ 0 з Σ Λᵢ fᵢ' + Λ₀ φ' = 0. При незалежних fᵢ' маємо Λ₀ ≠ 0, і ділення
на Λ₀ дає (III, 10; 2). -/
theorem lagrange {E : Type*} [NormedAddCommGroup E] [NormedSpace ℝ E] [CompleteSpace E]
    {ι : Type*} [Fintype ι] {f : ι → E → ℝ} {f' : ι → StrongDual ℝ E} {φ : E → ℝ}
    {φ' : StrongDual ℝ E} {x₀ : E}
    (hextr : IsLocalExtrOn φ {x | ∀ i, f i x = f i x₀} x₀)
    (hf : ∀ i, HasStrictFDerivAt (f i) (f' i) x₀) (hφ : HasStrictFDerivAt φ φ' x₀) :
    ∃ (Λ : ι → ℝ) (Λ₀ : ℝ), (Λ, Λ₀) ≠ 0 ∧ ∑ i, Λ i • f' i + Λ₀ • φ' = 0 :=
  hextr.exists_multipliers_of_hasStrictFDerivAt hf hφ

/-- Теорема 36 (Гельдер, c_i = 1, r = 1): Σ fᵢgᵢ ≤ ‖f‖_p ‖g‖_q для спряжених p, q. -/
theorem holder {ι : Type*} (s : Finset ι) (f g : ι → ℝ) {p q : ℝ} (hpq : p.HolderConjugate q) :
    ∑ i ∈ s, f i * g i ≤ (∑ i ∈ s, |f i| ^ p) ^ (1 / p) * (∑ i ∈ s, |g i| ^ q) ^ (1 / q) :=
  Real.inner_le_Lp_mul_Lq s f g hpq

/-- Теорема 35 (Мінковський, c_i = 1): ‖f + g‖_p ≤ ‖f‖_p + ‖g‖_p для p ≥ 1. -/
theorem minkowski {ι : Type*} (s : Finset ι) (f g : ι → ℝ) {p : ℝ} (hp : 1 ≤ p) :
    (∑ i ∈ s, |f i + g i| ^ p) ^ (1 / p) ≤
      (∑ i ∈ s, |f i| ^ p) ^ (1 / p) + (∑ i ∈ s, |g i| ^ p) ^ (1 / p) :=
  Real.Lp_add_le s f g hp

/-- Наслідок 2₂: зважене середнє геометричне ≤ зваженого середнього арифметичного. -/
theorem am_gm {ι : Type*} (s : Finset ι) (w z : ι → ℝ) (hw : ∀ i ∈ s, 0 ≤ w i)
    (hsum : ∑ i ∈ s, w i = 1) (hz : ∀ i ∈ s, 0 ≤ z i) :
    ∏ i ∈ s, z i ^ w i ≤ ∑ i ∈ s, w i * z i :=
  Real.geom_mean_le_arith_mean_weighted s w z hw hsum hz

/-- Виноска с. 361: при p = 1/2 нерівність Мінковського хибна. Для X = (1, 0), Y = (0, 1):
‖X + Y‖_{1/2} = (√1 + √1)² = 4 > 2 = ‖X‖_{1/2} + ‖Y‖_{1/2}. -/
theorem minkowski_fails_half :
    (Real.sqrt (1 + 0) + Real.sqrt (0 + 1)) ^ 2 >
      (Real.sqrt 1 + Real.sqrt 0) ^ 2 + (Real.sqrt 0 + Real.sqrt 1) ^ 2 := by
  simp
  norm_num

end Atlas.An0310
