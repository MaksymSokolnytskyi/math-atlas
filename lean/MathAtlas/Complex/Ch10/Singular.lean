import Mathlib

/-!
# Шабат, ч. 2, §15. Аналітичність множини особливостей

Крок (8) теореми Кнезера, висновок теореми Гартогса, критична лінія ґратки.
-/

namespace Atlas.Ca1015

/-- С. 529, (8): якщо `Re w = 0` і `Re (l * w) = 0`, а `Im l ≠ 0`, то `w = 0`. -/
theorem tangent_is_complex (l w : ℂ) (hl : l.im ≠ 0) (h1 : w.re = 0) (h2 : (l * w).re = 0) :
    w = 0 := by
  rw [Complex.mul_re, h1, mul_zero, zero_sub, neg_eq_zero] at h2
  exact Complex.ext h1 ((mul_eq_zero.mp h2).resolve_left hl)

/-- С. 522–523: `ab = 0` і `(a - 1)b = 0` дають `b = 0`. -/
theorem shift_excludes (a b : ℂ) (h1 : a * b = 0) (h2 : (a - 1) * b = 0) : b = 0 := by
  linear_combination h1 - h2

/-- Задача 2: критична лінія — дробово-лінійна. -/
theorem critical_line (x y : ℝ) (hx : 0 < x) (hy : 0 < y) :
    (1 - x ^ 2) * (1 - y ^ 2) = 4 * x * y ∧ x * y < 1 ↔ y = (1 - x) / (1 + x) := by
  have h0 : 1 + x ≠ 0 := by positivity
  rw [eq_div_iff h0]
  constructor
  · rintro ⟨h, hxy⟩
    have key : (1 - x * y - x - y) * (1 - x * y + x + y) = 0 := by linear_combination h
    rcases mul_eq_zero.mp key with h' | h'
    · linear_combination -h'
    · linarith
  · intro h
    refine ⟨?_, by nlinarith⟩
    linear_combination (-(1 - x * y + x + y)) * h

/-- Задача 2: для однакових зв'язків критичне значення `√2 - 1`. -/
theorem isotropic : (√2 - 1 : ℝ) = (1 - (√2 - 1)) / (1 + (√2 - 1)) := by
  have h : √2 * √2 = 2 := Real.mul_self_sqrt (by norm_num)
  have h0 : (0 : ℝ) < √2 := by positivity
  rw [eq_div_iff (by linarith)]
  linear_combination h

end Atlas.Ca1015
