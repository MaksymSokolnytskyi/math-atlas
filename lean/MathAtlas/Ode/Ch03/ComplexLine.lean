import Mathlib

/-!
# Арнольд, гл. 3, §19. Лінійне рівняння з комплексним фазовим простором

`ż = λz`: розв'язок `e^{λt} z₀`, довжина й кут; дійсна й уявна частини; задачі про дрейф, шар Екмана й нейрон.
-/

namespace Atlas.De0319

open Complex

/-- П. 4: `e^{λt} z₀` — розв'язок рівняння `ż = λz` (час дійсний). -/
theorem line_solves (r z : ℂ) (t : ℝ) :
    HasDerivAt (fun s : ℝ => cexp (r * s) * z) (r * (cexp (r * t) * z)) t := by
  have h : HasDerivAt (fun s : ℝ => r * (s : ℂ)) r t := by
    simpa using (Complex.ofRealCLM.hasDerivAt (x := t)).const_mul r
  have h2 := h.cexp.mul_const z
  convert h2 using 1
  ring

/-- Формула (4): довжина множиться на `e^{αt}`. -/
theorem line_norm (a w t : ℝ) (z : ℂ) :
    ‖cexp ((a + w * I) * t) * z‖ = Real.exp (a * t) * ‖z‖ := by
  rw [norm_mul, Complex.norm_exp]
  congr 2
  simp

/-- Дійсна частина розв'язку з початком `1`: згасне коливання. -/
theorem line_re (a w t : ℝ) : (cexp ((a + w * I) * t)).re = Real.exp (a * t) * Real.cos (w * t) := by
  rw [Complex.exp_re]
  simp

/-- Логарифмічна спіраль `r = e^{kφ}`, `k = α/ω`. -/
theorem spiral {a w : ℝ} (hw : w ≠ 0) (t : ℝ) : Real.exp (a * t) = Real.exp (a / w * (w * t)) := by
  congr 1
  field_simp

/-- Задача 1: при сталій швидкості дрейфу сили врівноважені; заряд і маса скорочуються. -/
theorem drift_velocity {e b w : ℂ} (hb : b ≠ 0) : w * (e / b) - I * w * (-I * e / b) = 0 := by
  field_simp
  linear_combination (w * e) * Complex.I_sq

/-- Задача 2: показник спіралі Екмана: `((1 + i)/D)² = 2i/D²`. -/
theorem ekman_exponent {d : ℂ} (hd : d ≠ 0) : ((1 + I) / d) ^ 2 = 2 * I / d ^ 2 := by
  field_simp
  linear_combination Complex.I_sq

/-- Задача 4: усталений стан нейрона `x ↦ λx + u` на вхід `cⁿ`. -/
theorem neuron_response {p c : ℂ} (h : c ≠ p) (n : ℕ) :
    p * (c ^ (n + 1) / (c - p)) + c ^ (n + 1) = c ^ (n + 2) / (c - p) := by
  have : c - p ≠ 0 := sub_ne_zero.mpr h
  field_simp
  ring

end Atlas.De0319
