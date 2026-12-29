import Mathlib

/-!
# Шабат, ч. 1, §9. Ріманові поверхні

Склеювання арксинуса, показникова функція на циліндрі, рід двократної поверхні, задачі автора 4, 8, 13, 15.
-/

namespace Atlas.Ca0309

open Complex Set
open scoped Real

/-- П. 31: сусідні смуги арксинуса відображаються з протилежним знаком — листи склеєно навхрест. -/
theorem sine_strips (w : ℂ) : sin (w + π) = -sin w := sin_add_pi w

/-- П. 32: `e^z` взаємно однозначна на `ℂ/2πiℤ`. -/
theorem exp_quotient (z w : ℂ) : exp z = exp w ↔ ∃ k : ℤ, z = w + k * (2 * π * I) := exp_eq_exp_iff_exists_int

/-- Рід двократної поверхні з `b` точками розгалуження: `2 − 2g = 2·2 − b`. -/
theorem double_cover (b g : ℤ) (h : 2 - 2 * g = 2 * 2 - b) : b = 2 * g + 2 := by linarith

/-- Задача 4: у замкненому крузі `|(z − 1)e^{1/(z−1)}| ≤ |z − 1|`, тому функція неперервна і в точці 1. -/
theorem author_4 (z : ℂ) (hz : ‖z‖ ≤ 1) : ‖(z - 1) * exp (1 / (z - 1))‖ ≤ ‖z - 1‖ := by
  rw [norm_mul, norm_exp]
  have h1 : (1 / (z - 1)).re ≤ 0 := by
    rw [one_div, inv_re]
    refine div_nonpos_of_nonpos_of_nonneg ?_ (normSq_nonneg _)
    have := (re_le_norm z).trans hz
    simpa using this
  exact mul_le_of_le_one_right (norm_nonneg _) (Real.exp_le_one_iff.2 h1)

/-- Задача 8: `sin z` — функція від `z(π − z)`: якщо `s² = π²/4 − z(π − z)`, то `sin z = cos s`. -/
theorem author_8 (z s : ℂ) (h : s ^ 2 = (π : ℂ) ^ 2 / 4 - z * (π - z)) : sin z = cos s := by
  have h2 : (s - (π / 2 - z)) * (s + (π / 2 - z)) = 0 := by linear_combination h
  rcases mul_eq_zero.1 h2 with h3 | h3
  · rw [sub_eq_zero.1 h3, cos_pi_div_two_sub]
  · rw [eq_neg_of_add_eq_zero_left h3, cos_neg, cos_pi_div_two_sub]

/-- Задача 3 (практична): для `R = 5`, `r = 3` відношення сторін карти тора дорівнює `3/4`. -/
theorem torus_ratio : (3 : ℝ) / Real.sqrt (5 ^ 2 - 3 ^ 2) = 3 / 4 := by
  rw [show (5 : ℝ) ^ 2 - 3 ^ 2 = 4 ^ 2 by norm_num, Real.sqrt_sq (by norm_num)]

end Atlas.Ca0309
