import Mathlib

/-!
# Шабат, ч. 2, §14. Аналітичні множини

Контрприклад до кроку теореми 2, дискримінант прикладу (8), критична точка газу, перетин рівнів.
-/

namespace Atlas.Ca1014

/-- С. 514: спільний нуль трьох многочленів — лише початок координат. -/
theorem only_origin (x y z : ℂ) (h1 : z - y + x = 0) (h2 : z + y + x = 0)
    (h3 : z ^ 2 - y ^ 2 = 0) : x = 0 ∧ y = 0 ∧ z = 0 := by
  have hy : y = 0 := by linear_combination (h2 - h1) / 2
  subst hy
  have hz : z = 0 := by simpa using h3
  subst hz
  exact ⟨by simpa using h1, rfl, rfl⟩

/-- С. 514: але при `x = 0` кожен з перших двох має спільний корінь з третім. -/
theorem pairwise_common (y : ℂ) :
    (∃ z : ℂ, z - y + 0 = 0 ∧ z ^ 2 - y ^ 2 = 0) ∧ ∃ z : ℂ, z + y + 0 = 0 ∧ z ^ 2 - y ^ 2 = 0 :=
  ⟨⟨y, by ring, by ring⟩, ⟨-y, by ring, by ring⟩⟩

/-- С. 518: при `w₂ = 0` нуль — кратний корінь рівняння для `z₂`. -/
theorem double_root (w : ℂ) :
    (Polynomial.X ^ 2 : Polynomial ℂ) ∣
      Polynomial.X ^ 4 + Polynomial.C w * Polynomial.X ^ 2 - Polynomial.C (0 ^ 2 / 4) :=
  ⟨Polynomial.X ^ 2 + Polynomial.C w, by simp; ring⟩

/-- Задача 1: у критичній точці рівняння газу має потрійний корінь. -/
theorem triple_root (V : ℝ) : 3 * 1 * V ^ 3 - (1 + 8 * 1) * V ^ 2 + 9 * V - 3 = 3 * (V - 1) ^ 3 := by
  ring

/-- Задача 1: температура на межі стійкості не вища за критичну. -/
theorem spinodal_le_one (V : ℝ) (hV : 1 / 3 < V) : (3 * V - 1) ^ 2 / (4 * V ^ 3) ≤ 1 := by
  have h0 : 0 < V := by linarith
  rw [div_le_one (by positivity)]
  nlinarith [mul_nonneg (sq_nonneg (V - 1)) (by linarith : (0 : ℝ) ≤ 4 * V - 1)]

/-- Задача 2: дійсні рівні збігаються лише в одній точці площини параметрів. -/
theorem levels_meet (a b : ℝ) : a ^ 2 + b ^ 2 = 0 ↔ a = 0 ∧ b = 0 := by
  constructor
  · intro h
    constructor <;> nlinarith [sq_nonneg a, sq_nonneg b]
  · rintro ⟨rfl, rfl⟩
    norm_num

end Atlas.Ca1014
