import Mathlib

/-!
# al.07.06 Проективні простори (Вінберг, гл. 7 §6, с. 323–337)

* однорідні координати визначені з точністю до множника (`homogeneous_coords`);
* теорема 2 — `dim U₁ + dim U₂ ≤ dim (U₁ ∩ U₂) + dim V` (`thm2`);
* лема 1 — оператор, що зберігає кожну пряму, скалярний (`lemma1`);
* (41) — двійне відношення інваріантне відносно `GL₂` (`cross_ratio_invariant`);
* задача 4 — `j(δ) = (δ² − δ + 1)³ / (δ²(δ − 1)²)` інваріантна при `δ ↦ 1/δ`, `δ ↦ 1 − δ`
  (`j_inv`, `j_one_sub`).
-/

namespace Atlas.Al0706

open Module

/-- Однорідні координати: `⟨v⟩ = ⟨w⟩` ⇔ `v = a • w` (означення 1, с. 327). -/
theorem homogeneous_coords {K V : Type*} [Field K] [AddCommGroup V] [Module K V] (v w : V)
    (hv : v ≠ 0) (hw : w ≠ 0) :
    Projectivization.mk K v hv = Projectivization.mk K w hw ↔ ∃ a : K, a • w = v :=
  Projectivization.mk_eq_mk_iff' K v w hv hw

/-- Теорема 2 (38) у векторній формі: `dim U₁ + dim U₂ ≤ dim (U₁ ∩ U₂) + dim V`. -/
theorem thm2 {K V : Type*} [Field K] [AddCommGroup V] [Module K V] [FiniteDimensional K V]
    (U₁ U₂ : Submodule K V) :
    finrank K U₁ + finrank K U₂ ≤ finrank K ↥(U₁ ⊓ U₂) + finrank K V := by
  have h := Submodule.finrank_sup_add_finrank_inf_eq U₁ U₂
  have h' := Submodule.finrank_le (U₁ ⊔ U₂)
  omega

/-- Лема 1: якщо `𝒜v` і `v` колінеарні для всіх `v`, то `𝒜 = λℰ`. -/
theorem lemma1 {K V : Type*} [Field K] [AddCommGroup V] [Module K V] [FiniteDimensional K V]
    {f : V →ₗ[K] V} (h : ∀ v, ¬ LinearIndependent K ![v, f v]) : ∃ a : K, f = a • 1 :=
  f.exists_eq_smul_id_of_forall_notLinearIndependent h

/-- Визначник пари векторів площини. -/
def det2 (u v : Fin 2 → ℝ) : ℝ := u 0 * v 1 - u 1 * v 0

/-- (41): двійне відношення через визначники. -/
noncomputable def crossRatio (u₁ u₂ u₃ u₄ : Fin 2 → ℝ) : ℝ :=
  (det2 u₁ u₃ * det2 u₄ u₂) / (det2 u₃ u₂ * det2 u₁ u₄)

theorem det2_mulVec (M : Matrix (Fin 2) (Fin 2) ℝ) (u v : Fin 2 → ℝ) :
    det2 (M.mulVec u) (M.mulVec v) = M.det * det2 u v := by
  simp [det2, Matrix.mulVec, dotProduct, Fin.sum_univ_two, Matrix.det_fin_two]
  ring

/-- (41) не змінюється при лінійному перетворенні `M`, `det M ≠ 0` (проективна інваріантність). -/
theorem cross_ratio_invariant (M : Matrix (Fin 2) (Fin 2) ℝ) (hM : M.det ≠ 0)
    (u₁ u₂ u₃ u₄ : Fin 2 → ℝ) :
    crossRatio (M.mulVec u₁) (M.mulVec u₂) (M.mulVec u₃) (M.mulVec u₄) =
      crossRatio u₁ u₂ u₃ u₄ := by
  simp only [crossRatio, det2_mulVec]
  by_cases h : det2 u₃ u₂ * det2 u₁ u₄ = 0
  · have : M.det * det2 u₃ u₂ * (M.det * det2 u₁ u₄) = 0 := by
      rw [show M.det * det2 u₃ u₂ * (M.det * det2 u₁ u₄) = M.det ^ 2 * (det2 u₃ u₂ * det2 u₁ u₄)
        by ring, h, mul_zero]
    rw [this, h, div_zero, div_zero]
  · rw [show M.det * det2 u₁ u₃ * (M.det * det2 u₄ u₂) = M.det ^ 2 * (det2 u₁ u₃ * det2 u₄ u₂)
      by ring, show M.det * det2 u₃ u₂ * (M.det * det2 u₁ u₄) = M.det ^ 2 * (det2 u₃ u₂ * det2 u₁ u₄)
      by ring, mul_div_mul_left _ _ (pow_ne_zero 2 hM)]

/-- Задача 4: «j-інваріант» двійного відношення. -/
noncomputable def jInv (δ : ℝ) : ℝ := (δ ^ 2 - δ + 1) ^ 3 / (δ ^ 2 * (δ - 1) ^ 2)

theorem j_inv (δ : ℝ) (h0 : δ ≠ 0) : jInv δ⁻¹ = jInv δ := by
  unfold jInv
  field_simp
  ring

theorem j_one_sub (δ : ℝ) : jInv (1 - δ) = jInv δ := by
  unfold jInv
  congr 1
  · ring
  · ring

end Atlas.Al0706
