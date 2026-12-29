import Mathlib

/-!
# Шабат, ч. 2, §13. Багатовимірні лишки

Знак індексу перетину на с. 492, знаки якобіанів, система порядку 4, сусідні сеанси.
-/

namespace Atlas.Ca1013

/-- С. 492: якобіан `(t₁, t₂, φ, ψ) ↦ (x, y, u, v)` у точці `(1, 1)` від'ємний. -/
theorem crossing_sign :
    (!![2, 1, 0, 0; 0, 0, 1, 0; 1, 2, 0, 0; 0, 0, 0, 1] : Matrix (Fin 4) (Fin 4) ℝ).det = -3 := by
  simp [Matrix.det_succ_row_zero, Fin.sum_univ_succ, Fin.succAbove]
  norm_num

/-- С. 506: заміна `u = z₁ + iz₂`, `v = z₁ - iz₂` розщеплює систему. -/
theorem splits_system (z w : ℂ) :
    (z ^ 2 - w ^ 2) + Complex.I * (2 * z * w) = (z + Complex.I * w) ^ 2 ∧
      (z ^ 2 - w ^ 2) - Complex.I * (2 * z * w) = (z - Complex.I * w) ^ 2 := by
  constructor <;> ring_nf <;> simp [Complex.I_sq] <;> ring

/-- Задача 2: дві точки по один бік прямої мають якобіани різних знаків. -/
theorem opposite_signs (g h J K : ℝ) (hJ : J ≠ 0) (hK : K ≠ 0) (side : 0 < g * h)
    (sum : g / J + h / K = 0) : J * K < 0 := by
  have hg : g ≠ 0 := fun e => by simp [e] at side
  have key : g * K = -(h * J) := by
    field_simp at sum
    linarith
  have h1 : g * h * (J * K) = -(h * J) ^ 2 := by
    calc g * h * (J * K) = h * J * (g * K) := by ring
      _ = -(h * J) ^ 2 := by rw [key]; ring
  have h2 : 0 < (h * J) ^ 2 := by
    have : h ≠ 0 := fun e => by simp [e] at side
    positivity
  by_contra hneg
  push Not at hneg
  nlinarith [mul_nonneg side.le hneg]

/-- С. 486: знак перестановки зачеплення, `(-1)^((p+1)q)`; для кривих у `ℝ³` він додатний. -/
theorem curves_sign : (-1 : ℤ) ^ ((1 + 1) * 2) = 1 := by norm_num

end Atlas.Ca1013
