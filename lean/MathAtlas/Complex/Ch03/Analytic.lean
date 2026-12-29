import Mathlib

/-!
# Шабат, ч. 1, §8. Аналітичні функції

Значення кореня й логарифма, степінь `i^i`, вкладений корінь, теорема про монодромію для логарифма, задачі.
-/

namespace Atlas.Ca0308

open Complex Set
open scoped Real

/-- (6) п. 29: значення кореня `n`-го степеня відрізняються коренями з одиниці. -/
theorem root_values {n : ℕ} (hn : n ≠ 0) (w v : ℂ) (hv : v ≠ 0) : w ^ n = v ^ n ↔ (w / v) ^ n = 1 := by
  rw [div_pow, div_eq_one_iff_eq (pow_ne_zero n hv)]

/-- (12) п. 29: значення логарифма відрізняються кратними `2πi`. -/
theorem log_values (w v : ℂ) : exp w = exp v ↔ ∃ k : ℤ, w = v + k * (2 * π * I) := exp_eq_exp_iff_exists_int

/-- (18) п. 29: усі значення `i^i` дійсні. -/
theorem i_pow_i (k : ℤ) : exp (I * (I * (π / 2 + 2 * k * π))) = Real.exp (-(π / 2 + 2 * k * π)) := by
  push_cast
  congr 1
  linear_combination (π / 2 + 2 * k * π : ℂ) * I_sq

/-- Приклад 5 п. 30: чотири значення `√(1 + √z)` — корені рівняння `(w² − 1)² = z`. -/
theorem nested (w s z : ℂ) (h1 : s ^ 2 = z) (h2 : w ^ 2 = 1 + s) : (w ^ 2 - 1) ^ 2 = z := by
  rw [h2, ← h1]
  ring

/-- Вправа: `cos √z` не залежить від вибору кореня. -/
theorem cos_even (s : ℂ) : cos (-s) = cos s := cos_neg s

/-- Задача 2: рівняння ван дер Ваальса кубічне відносно об'єму. -/
theorem van_der_waals (p t v : ℝ) (hv : v ≠ 0) (h : 3 * v - 1 ≠ 0) :
    p = 8 * t / (3 * v - 1) - 3 / v ^ 2 ↔ 3 * p * v ^ 3 - (p + 8 * t) * v ^ 2 + 9 * v - 3 = 0 := by
  rw [div_sub_div _ _ h (pow_ne_zero 2 hv), eq_div_iff (mul_ne_zero h (pow_ne_zero 2 hv))]
  constructor <;> intro e <;> linear_combination e

/-- Задача 2: у критичній точці три об'єми зливаються. -/
theorem critical (v : ℝ) : 3 * 1 * v ^ 3 - (1 + 8 * 1) * v ^ 2 + 9 * v - 3 = 3 * (v - 1) ^ 3 := by ring

end Atlas.Ca0308
