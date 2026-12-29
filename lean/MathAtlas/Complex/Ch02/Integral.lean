import Mathlib

/-!
# Шабат, ч. 1, §4. Інтеграл

Степені на колі; оцінка; ключові кроки леми про трикутник; формула Ньютона — Лейбніца вздовж шляху;
теорема Коші для прямокутника й для круга з неперервністю до межі; формула Коші; моменти двох дротів.
-/

namespace Atlas.Ca0204

open Complex MeasureTheory Metric Set
open scoped Real Interval

/-- (2) п. 14: `∮ (z − a)ⁿ dz = 0` при `n ≠ −1`. -/
theorem powers (a : ℂ) (r : ℝ) {n : ℤ} (hn : n ≠ -1) : (∮ z in C(a, r), (z - a) ^ n) = 0 :=
  circleIntegral.integral_sub_zpow_of_ne hn a a r

/-- (2) п. 14: `∮ dz/(z − a) = 2πi`. -/
theorem two_pi_i (a : ℂ) {r : ℝ} (hr : r ≠ 0) : (∮ z in C(a, r), (z - a)⁻¹) = 2 * π * I :=
  circleIntegral.integral_sub_center_inv a hr

/-- (9) п. 14 для кола: інтеграл не більший за максимум, помножений на довжину. -/
theorem estimate {f : ℂ → ℂ} {a : ℂ} {r M : ℝ} (hr : 0 ≤ r) (h : ∀ z ∈ sphere a r, ‖f z‖ ≤ M) :
    ‖∮ z in C(a, r), f z‖ ≤ 2 * π * r * M :=
  circleIntegral.norm_integral_le_of_norm_le_const hr h

/-- Лема 2 п. 15, крок поділу: з чотирьох доданків хоч один не менший за чверть суми. -/
theorem quarter (w : Fin 4 → ℂ) : ∃ k, ‖∑ j, w j‖ / 4 ≤ ‖w k‖ := by
  by_contra! h
  have h1 : ‖∑ j, w j‖ ≤ ∑ j, ‖w j‖ := norm_sum_le _ _
  have h2 : ∑ j, ‖w j‖ < ∑ _j : Fin 4, ‖∑ j, w j‖ / 4 :=
    Finset.sum_lt_sum_of_nonempty Finset.univ_nonempty fun k _ => h k
  simp only [Finset.sum_const, Finset.card_univ, Fintype.card_fin, nsmul_eq_mul] at h2
  push_cast at h2
  linarith

/-- Лема 2 п. 15, останній крок: `M ≤ ε P²` для всіх `ε > 0` дає `M ≤ 0`. -/
theorem squeeze (M P : ℝ) (h : ∀ ε > 0, M ≤ ε * P ^ 2) : M ≤ 0 := by
  by_contra! hM
  have hP : 0 < P ^ 2 + 1 := by positivity
  have := h (M / (2 * (P ^ 2 + 1))) (by positivity)
  rw [div_mul_eq_mul_div, le_div_iff₀ (by positivity)] at this
  nlinarith [sq_nonneg P]

/-- Теорема 4 п. 15: інтеграл уздовж гладкого шляху — приріст первісної. -/
theorem newton_leibniz {F f : ℂ → ℂ} {z z' : ℝ → ℂ} {a b : ℝ}
    (hF : ∀ t ∈ uIcc a b, HasDerivAt F (f (z t)) (z t)) (hz : ∀ t ∈ uIcc a b, HasDerivAt z (z' t) t)
    (hi : IntervalIntegrable (fun t => f (z t) * z' t) volume a b) :
    ∫ t in a..b, f (z t) * z' t = F (z b) - F (z a) :=
  intervalIntegral.integral_eq_sub_of_hasDerivAt (f := fun t => F (z t))
    (fun t ht => (hF t ht).comp_of_eq t (hz t ht) rfl) hi

/-- Зауваження 2 п. 15: у `1/z` немає первісної на `ℂ \ {0}`. -/
theorem no_primitive : ¬ ∃ F : ℂ → ℂ, ∀ z ≠ 0, HasDerivAt F z⁻¹ z := by
  rintro ⟨F, hF⟩
  have h0 : (∮ z in C(0, 1), z⁻¹) = 0 :=
    circleIntegral.integral_eq_zero_of_hasDerivWithinAt zero_le_one fun z hz =>
      (hF z (by rintro rfl; simp at hz)).hasDerivWithinAt
  have h1 := two_pi_i 0 (one_ne_zero (α := ℝ))
  simp only [sub_zero] at h1
  rw [h0] at h1
  exact two_pi_I_ne_zero h1.symm

/-- Теорема Коші для прямокутника; неперервності похідної не вимагаємо. -/
theorem cauchy_rectangle (f : ℂ → ℂ) (z w : ℂ)
    (h : DifferentiableOn ℂ f ([[z.re, w.re]] ×ℂ [[z.im, w.im]])) :
    (∫ x : ℝ in z.re..w.re, f (x + z.im * I)) - (∫ x : ℝ in z.re..w.re, f (x + w.im * I)) +
      I • (∫ y : ℝ in z.im..w.im, f (re w + y * I)) - I • ∫ y : ℝ in z.im..w.im, f (re z + y * I) = 0 :=
  integral_boundary_rect_eq_zero_of_differentiableOn f z w h

/-- Теорема 2 п. 17 для круга: досить неперервності до межі. -/
theorem cauchy_closed_disk {f : ℂ → ℂ} {a : ℂ} {r : ℝ} (hr : 0 ≤ r)
    (hc : ContinuousOn f (closedBall a r)) (hd : ∀ z ∈ ball a r, DifferentiableAt ℂ f z) :
    (∮ z in C(a, r), f z) = 0 :=
  circleIntegral_eq_zero_of_differentiable_on_off_countable hr countable_empty hc
    fun z hz => hd z hz.1

/-- Теорема 1' п. 18 для круга. -/
theorem cauchy_formula {f : ℂ → ℂ} {a w : ℂ} {r : ℝ} (hw : w ∈ ball a r)
    (hc : ContinuousOn f (closedBall a r)) (hd : ∀ z ∈ ball a r, DifferentiableAt ℂ f z) :
    ((2 * π * I : ℂ)⁻¹ • ∮ z in C(a, r), (z - w)⁻¹ • f z) = f w :=
  two_pi_I_inv_smul_circleIntegral_sub_inv_smul_of_differentiable_on_off_countable countable_empty hw hc
    fun z hz => hd z hz.1

/-- Задача 1: у `(U + c/z)²` коефіцієнт при `1/z` дорівнює `2Uc`. -/
theorem blasius_square (U c z : ℂ) (hz : z ≠ 0) :
    (U + c / z) ^ 2 = U ^ 2 + 2 * U * c / z + c ^ 2 / z ^ 2 := by
  field_simp
  ring

/-- Задача 2: моменти двох дротів пов'язані сумою й добутком їхніх координат. -/
theorem two_wires (I₁ I₂ u v : ℂ) (k : ℕ) :
    I₁ * u ^ (k + 2) + I₂ * v ^ (k + 2)
      = (u + v) * (I₁ * u ^ (k + 1) + I₂ * v ^ (k + 1)) - u * v * (I₁ * u ^ k + I₂ * v ^ k) := by
  ring

end Atlas.Ca0204
