import Mathlib

/-!
# al.12.02 Експоненційне відображення (Вінберг, гл. 12 §2)

* експонента кососиметричної матриці ортогональна (приклад 2);
* числовий випадок речення 1; слід експоненти не менший за −2 (зауваження 3);
* задачі: зростання наївного кроку, визначник середнього.
-/

namespace Atlas.Al1202

open Matrix Filter Topology

/-- Приклад 2: експонента кососиметричної матриці ортогональна. -/
theorem exp_skew {n : ℕ} (A : Matrix (Fin n) (Fin n) ℝ) (h : Aᵀ = -A) :
    NormedSpace.exp A * (NormedSpace.exp A)ᵀ = 1 := by
  rw [← Matrix.exp_transpose, h, ← Matrix.exp_add_of_commute A (-A) (Commute.neg_right rfl)]
  simp

/-- Речення 1 для чисел: `(1 + a/n)ⁿ → eᵃ`. -/
theorem power_limit (a : ℝ) :
    Tendsto (fun n : ℕ => (1 + a / n) ^ n) atTop (𝓝 (Real.exp a)) :=
  Real.tendsto_one_add_div_pow_exp a

/-- Зауваження 3: у разі дійсних власних значень `±x` слід експоненти не менший за `2`. -/
theorem trace_real (x : ℝ) : 2 ≤ Real.exp x + Real.exp (-x) := by
  have h1 := Real.add_one_le_exp x
  have h2 := Real.add_one_le_exp (-x)
  linarith

/-- Зауваження 3: у разі `±ix` він дорівнює `2 cos x ≥ −2`. -/
theorem trace_imaginary (x : ℝ) : -2 ≤ 2 * Real.cos x := by
  linarith [Real.neg_one_le_cos x]

/-- Задача 1: крок `E + hX` розтягує площину обертання у `√(1 + (hω)²)` разів. -/
theorem naive_step (a x y : ℝ) :
    (x - a * y) ^ 2 + (a * x + y) ^ 2 = (1 + a ^ 2) * (x ^ 2 + y ^ 2) := by
  ring

/-- Задача 3: середнє арифметичне двох діагональних тензорів має не менший визначник. -/
theorem swelling (a b : ℝ) : a * b ≤ ((a + b) / 2) * ((a + b) / 2) := by
  nlinarith [sq_nonneg (a - b)]

end Atlas.Al1202
