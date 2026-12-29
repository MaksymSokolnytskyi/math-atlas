import Mathlib

/-!
# Шабат, ч. 1, §10. Геометричні принципи

Лема Шварца, максимум модуля; логарифмічний лишок, ряд Лагранжа й межа вібрації в скінченному вигляді.
-/

namespace Atlas.Ca0410

open Complex Set Metric

/-- П. 33, (2): логарифмічна похідна `(z − a)ⁿ φ` дорівнює `n/(z − a) + φ'/φ`. -/
theorem log_derivative (a z p q : ℂ) (n : ℕ) (hz : z ≠ a) (hp : p ≠ 0) :
    ((n + 1 : ℕ) * (z - a) ^ n * p + (z - a) ^ (n + 1) * q) / ((z - a) ^ (n + 1) * p) = (n + 1 : ℕ) / (z - a) + q / p := by
  have h : z - a ≠ 0 := sub_ne_zero.2 hz
  field_simp
  ring

/-- П. 33: на повідку `|g| < |f|` сума не обертається в нуль. -/
theorem leash (f g : ℂ) (h : ‖g‖ < ‖f‖) : f + g ≠ 0 := by
  intro h0
  rw [eq_neg_of_add_eq_zero_left h0, norm_neg] at h
  exact lt_irrefl _ h

/-- П. 35, теорема 1: якщо `|f|` має максимум в області, то `f` стала. -/
theorem maximum_modulus {f : ℂ → ℂ} {U : Set ℂ} {c : ℂ} (hc : IsPreconnected U) (ho : IsOpen U)
    (hd : DifferentiableOn ℂ f U) (hcU : c ∈ U) (hm : IsMaxOn (norm ∘ f) U c) : EqOn f (Function.const ℂ (f c)) U :=
  Complex.eqOn_of_isPreconnected_of_isMaxOn_norm hc ho hd hcU hm

/-- Задача 1: межа стійкості `κ = ((1 − w²)² + (2ζw)²)/(2(w² − 1))` не нижча за `2ζ(1 + ζ)`. -/
theorem chatter_floor (z x : ℝ) (hx : 0 < x) : 2 * z * (1 + z) ≤ (x ^ 2 + 4 * z ^ 2 * (x + 1)) / (2 * x) := by
  rw [le_div_iff₀ (by positivity)]
  nlinarith [sq_nonneg (x - 2 * z)]

/-- Задача 4: заміна Жуковського перетворює многочлен Чебишова на суму степенів (крок рекурсії). -/
theorem chebyshev_step (t : ℂ) (n : ℕ) (ht : t ≠ 0) :
    2 * ((t + t⁻¹) / 2) * ((t ^ (n + 1) + t⁻¹ ^ (n + 1)) / 2) - (t ^ n + t⁻¹ ^ n) / 2 = (t ^ (n + 2) + t⁻¹ ^ (n + 2)) / 2 := by
  have h : t * t⁻¹ = 1 := mul_inv_cancel₀ ht
  linear_combination (t ^ n + t⁻¹ ^ n) / 2 * h

end Atlas.Ca0410
