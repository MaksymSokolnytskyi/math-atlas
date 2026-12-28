import Mathlib

/-!
# Арнольд, гл. 4, §30. Стискальні відображення

Оцінка точності `d/(1 − λ)`, єдиність, контрприклад `√(x² + 1)`; задачі: мапа на підлозі, запізнілий момент,
межа для повторних транзакцій.
-/

namespace Atlas.De0430

/-- П. 3: відстань від наближення до нерухомої точки — не більша за `d/(1 − λ)`. -/
theorem accuracy {M : Type*} [MetricSpace M] {f : M → M} {k : ℝ} (hk : k < 1)
    (h : ∀ x y, dist (f x) (f y) ≤ k * dist x y) {p : M} (hp : f p = p) (x : M) :
    dist x p ≤ dist x (f x) / (1 - k) := by
  have h1 := dist_triangle x (f x) p
  have h2 := h x p
  rw [hp] at h2
  rw [le_div_iff₀ (by linarith)]
  linarith

/-- П. 2: нерухома точка одна. -/
theorem fixed_unique {M : Type*} [MetricSpace M] {f : M → M} {k : ℝ} (hk : k < 1)
    (h : ∀ x y, dist (f x) (f y) ≤ k * dist x y) {p q : M} (hp : f p = p) (hq : f q = q) : p = q := by
  have h1 := h p q
  rw [hp, hq] at h1
  have h2 := dist_nonneg (x := p) (y := q)
  exact dist_le_zero.1 (by nlinarith)

/-- Задача 2, с. 270: `√(x² + 1)` строго зменшує відстані… -/
theorem sqrt_strict {x y : ℝ} (h : x < y) : |√(y ^ 2 + 1) - √(x ^ 2 + 1)| < y - x := by
  have hx := Real.sq_sqrt (show 0 ≤ x ^ 2 + 1 by positivity)
  have hy := Real.sq_sqrt (show 0 ≤ y ^ 2 + 1 by positivity)
  have ax : |x| < √(x ^ 2 + 1) := Real.lt_sqrt_of_sq_lt (by rw [sq_abs]; linarith)
  have ay : |y| < √(y ^ 2 + 1) := Real.lt_sqrt_of_sq_lt (by rw [sq_abs]; linarith)
  have bx := abs_lt.1 ax
  have byy := abs_lt.1 ay
  have hs : 0 < √(x ^ 2 + 1) + √(y ^ 2 + 1) := by linarith [abs_nonneg x, abs_nonneg y]
  have e : (√(y ^ 2 + 1) - √(x ^ 2 + 1)) * (√(x ^ 2 + 1) + √(y ^ 2 + 1)) = (y - x) * (y + x) := by
    linear_combination hy - hx
  rw [abs_lt]
  constructor
  · nlinarith
  · nlinarith

/-- …але нерухомої точки не має. -/
theorem sqrt_no_fixed (x : ℝ) : √(x ^ 2 + 1) ≠ x := by
  intro h
  have := Real.sq_sqrt (show 0 ≤ x ^ 2 + 1 by positivity)
  rw [h] at this
  linarith

/-- Задача 1: точка мапи, що лежить над собою. -/
theorem map_point {a b z : ℂ} (h : a ≠ 1) : a * z + b = z ↔ z = b / (1 - a) := by
  have h' : 1 - a ≠ 0 := sub_ne_zero.2 h.symm
  rw [eq_div_iff h']
  constructor <;> intro e <;> linear_combination -e

/-- Задача 2: якщо джерело повільніше за світло, запізнілий момент один. -/
theorem retarded_unique {E : Type*} [NormedAddCommGroup E] {r : ℝ → E} {v c t s₁ s₂ : ℝ} {p : E} (hv : v < c)
    (h : ∀ s t, ‖r s - r t‖ ≤ v * |s - t|) (h1 : ‖p - r s₁‖ = c * (t - s₁)) (h2 : ‖p - r s₂‖ = c * (t - s₂)) :
    s₁ = s₂ := by
  have h3 := abs_norm_sub_norm_le (p - r s₁) (p - r s₂)
  rw [h1, h2, sub_sub_sub_cancel_left] at h3
  have h4 := h s₂ s₁
  have h5 := abs_nonneg (s₂ - s₁)
  have h6 : c * |s₂ - s₁| ≤ |c * (t - s₁) - c * (t - s₂)| := by
    have : c * (t - s₁) - c * (t - s₂) = c * (s₂ - s₁) := by ring
    rw [this, abs_mul]
    exact mul_le_mul_of_nonneg_right (le_abs_self c) h5
  have h7 : |s₂ - s₁| = 0 := by nlinarith
  linarith [abs_eq_zero.1 h7]

/-- Задача 4: рівновага `y = c·e^y` можлива лише при `c ≤ 1/e`. -/
theorem storm_limit {c y : ℝ} (h : y = c * Real.exp y) : c ≤ Real.exp (-1) := by
  have h1 : y ≤ Real.exp (y - 1) := by linarith [Real.add_one_le_exp (y - 1)]
  have h2 : Real.exp (y - 1) = Real.exp (-1) * Real.exp y := by rw [← Real.exp_add]; ring_nf
  have h3 := Real.exp_pos y
  rw [h2] at h1
  nlinarith

end Atlas.De0430
