import Mathlib

/-!
# an.07.05 Обчислення визначених інтегралів лишками (Шварц, §VII.5, с. 427–455)

* ∫ dx/(1+x²) = π; формула доповнення; поворот променя у гамма-функції;
* розклади на прості дроби за теоремами 33 і 34;
* задачі: полюси рейки, поріг синхронізації, маятник Гюйгенса.
-/

open Complex MeasureTheory Set

namespace Atlas.An0705

/-- Найпростіший випадок теореми 32. -/
theorem lorentz_total : ∫ x : ℝ, (1 + x ^ 2)⁻¹ = Real.pi :=
  integral_univ_inv_one_add_sq

/-- (VII, 5; 51): формула доповнення. -/
theorem reflection (z : ℂ) : Gamma z * Gamma (1 - z) = Real.pi / sin (Real.pi * z) :=
  Complex.Gamma_mul_Gamma_one_sub z

/-- (VII, 5; 69) для дійсного додатного `r`: розтяг променя. -/
theorem scaled_ray {a : ℂ} {r : ℝ} (ha : 0 < a.re) (hr : 0 < r) :
    ∫ t : ℝ in Ioi 0, (t : ℂ) ^ (a - 1) * exp (-(r * t)) = (1 / r) ^ a * Gamma a :=
  Complex.integral_cpow_mul_exp_neg_mul_Ioi ha hr

/-- (VII, 5; 69) при `α = 1/2` після заміни `r = t²`: промінь можна повернути (`b` комплексне). -/
theorem rotated_ray {b : ℂ} (hb : 0 < b.re) :
    ∫ t : ℝ in Ioi 0, exp (-b * (t : ℂ) ^ 2) = (Real.pi / b) ^ (1 / 2 : ℂ) / 2 :=
  integral_gaussian_complex_Ioi hb

/-- (VII, 5; 21): лишки згортки протилежні. -/
theorem convolution_fraction {x t a b : ℂ} (h1 : t - a ≠ 0) (h2 : x - t - b ≠ 0)
    (h3 : x - a - b ≠ 0) :
    1 / ((t - a) * (x - t - b)) = 1 / (x - a - b) * (1 / (t - a) + 1 / (x - t - b)) := by
  field_simp
  ring

/-- Задача 1: до критичної швидкості чотири полюси `±a ± ib`. -/
theorem beam_poles {k a b c : ℂ} (h1 : a ^ 2 + b ^ 2 = 1) (h2 : a ^ 2 - b ^ 2 = c ^ 2) :
    k ^ 4 - 2 * c ^ 2 * k ^ 2 + 1 = ((k - I * b) ^ 2 - a ^ 2) * ((k + I * b) ^ 2 - a ^ 2) := by
  have hI : I ^ 2 = -1 := I_sq
  have e : ((k - I * b) ^ 2 - a ^ 2) * ((k + I * b) ^ 2 - a ^ 2) =
      (k ^ 2 + I ^ 2 * b ^ 2 - a ^ 2) ^ 2 - 4 * I ^ 2 * b ^ 2 * k ^ 2 := by ring
  rw [e, hI]
  linear_combination (2 * k ^ 2) * h2 - (a ^ 2 + b ^ 2 + 1) * h1

/-- Задача 4: усталена злагодженість. -/
theorem order_steady {g K r : ℝ} (hK : K ≠ 0) (hr : r ≠ 0)
    (h : -g * r + K / 2 * r * (1 - r ^ 2) = 0) : r ^ 2 = 1 - 2 * g / K := by
  have e : K * (1 - r ^ 2) = 2 * g := by
    apply mul_left_cancel₀ hr
    linear_combination 2 * h
  field_simp
  linear_combination -e

end Atlas.An0705
