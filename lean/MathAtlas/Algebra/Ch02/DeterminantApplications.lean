import Mathlib

/-!
Вінберг, «Курс алгебры», гл. 2 §5 — застосування визначників: формули Крамера, обернена матриця
через алгебраїчні доповнення, цілі матриці з цілою оберненою.
Нотатка: vault/algebra/02-linear-algebra/02.05-determinant-applications/
-/

set_option linter.unusedSectionVars false

namespace Atlas.Al0205

open Matrix

variable {K : Type*} [Field K] {n : Type*} [Fintype n] [DecidableEq n]

/-- Теорема 1 (Крамер): `xᵢ = det Aᵢ / det A` розв'язує `A x = b`, коли `det A ≠ 0`. -/
theorem cramer (A : Matrix n n K) (b : n → K) (h : A.det ≠ 0) :
    A *ᵥ (fun i => (A.updateCol i b).det / A.det) = b := by
  have hx : (fun i => (A.updateCol i b).det / A.det) = (A.det)⁻¹ • A.cramer b := by
    funext i
    simp [cramer_apply, div_eq_inv_mul]
  rw [hx, mulVec_smul, mulVec_cramer, smul_smul, inv_mul_cancel₀ h, one_smul]

/-- Єдиність розв'язку при `det A ≠ 0`. -/
theorem cramer_unique (A : Matrix n n K) (b x : n → K) (h : A.det ≠ 0) (hx : A *ᵥ x = b) :
    x = fun i => (A.updateCol i b).det / A.det := by
  have hu : IsUnit A := (isUnit_iff_isUnit_det A).2 (isUnit_iff_ne_zero.2 h)
  have key : ∀ y, A *ᵥ y = b → y = A⁻¹ *ᵥ b := by
    intro y hy
    rw [← hy, mulVec_mulVec, nonsing_inv_mul A ((isUnit_iff_isUnit_det A).1 hu), one_mulVec]
  rw [key x hx, key _ (cramer A b h)]

/-- Теорема 2: `A · adj A = det A · E`; звідси `A⁻¹ = adj A / det A`. -/
theorem mul_adj (A : Matrix n n K) : A * A.adjugate = A.det • (1 : Matrix n n K) :=
  mul_adjugate A

theorem inv_eq_adj (A : Matrix n n K) : A⁻¹ = (A.det)⁻¹ • A.adjugate := by
  rw [inv_def, Ring.inverse_eq_inv']

/-- Приклад 1: обернена 2×2. -/
theorem adj_two (a b c d : K) : (!![a, b; c, d]).adjugate = !![d, -b; -c, a] := by
  rw [adjugate_fin_two]
  simp

/-- Задача 3: ціла матриця має цілу обернену ⇔ `det = ±1`. -/
theorem int_invertible_iff (A : Matrix n n ℤ) : IsUnit A ↔ A.det = 1 ∨ A.det = -1 := by
  rw [isUnit_iff_isUnit_det, Int.isUnit_iff]

end Atlas.Al0205
