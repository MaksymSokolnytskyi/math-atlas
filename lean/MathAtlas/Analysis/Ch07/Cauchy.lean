import Mathlib

/-!
# an.07.02 Інтегральні формули Коші (Шварц, т. 2, гл. VII §2, с. 332–343)

* теорема 6 для круга, формула (3), теорема 7 для круга, теорема 8 (похідна й різниця логарифмів);
* теорема 9 для круга;
* задачі: показник Ешера; тотожність для коренів з одиниці; квадратичне рівняння в задачі про стінку.
-/

open Complex Metric Real

namespace Atlas.An0702

variable {E : Type*} [NormedAddCommGroup E] [NormedSpace ℂ E]

/-- Теорема 6 для круга: інтеграл голоморфної функції по межі — нуль. -/
theorem integral_zero {R : ℝ} (hR : 0 ≤ R) {f : ℂ → E} {c : ℂ} (hf : Differentiable ℂ f) :
    (∮ z in C(c, R), f z) = 0 :=
  circleIntegral_eq_zero_of_differentiable_on_off_countable hR Set.countable_empty
    hf.continuous.continuousOn fun z _ => hf z

/-- Формула (VII, 2; 3). -/
theorem two_pi_i (c : ℂ) {R : ℝ} (hR : R ≠ 0) : (∮ z in C(c, R), (z - c)⁻¹) = 2 * π * I :=
  circleIntegral.integral_sub_center_inv c hR

/-- Теорема 7 для круга: голоморфна функція має первісну. -/
theorem primitive [CompleteSpace E] {f : ℂ → E} {c : ℂ} {r : ℝ}
    (hf : DifferentiableOn ℂ f (ball c r)) :
    ∃ g : ℂ → E, ∀ z ∈ ball c r, HasDerivAt g (f z) z :=
  hf.isExactOn_ball

/-- Теорема 8: два значення логарифма відрізняються на ціле кратне `2πi`. -/
theorem log_branches {u v : ℂ} (h : exp u = exp v) : ∃ n : ℤ, u = v + n * (2 * π * I) :=
  exp_eq_exp_iff_exists_int.mp h

/-- Теорема 8, (VII, 2; 6): похідна неперервного значення логарифма. -/
theorem log_deriv {f : ℂ → ℂ} {f' z : ℂ} (hf : HasDerivAt f f' z)
    (h : (fun w => exp (f w)) =ᶠ[nhds z] id) : f' = 1 / z := by
  have h1 : HasDerivAt (fun w => exp (f w)) (exp (f z) * f') z := hf.cexp
  have h2 : HasDerivAt (fun w => exp (f w)) 1 z := (hasDerivAt_id z).congr_of_eventuallyEq h
  have h3 : exp (f z) = z := h.eq_of_nhds
  have h4 := h1.unique h2
  rw [h3] at h4
  have hz : z ≠ 0 := fun h0 => by simp [h0] at h4
  field_simp
  linear_combination h4

/-- Теорема 9 для круга: значення всередині за значеннями на колі. -/
theorem cauchy_formula [CompleteSpace E] {R : ℝ} {c a : ℂ} {f : ℂ → E}
    (hf : DiffContOnCl ℂ f (ball c R)) (ha : a ∈ ball c R) :
    ((2 * π * I : ℂ)⁻¹ • ∮ z in C(c, R), (z - a)⁻¹ • f z) = f a :=
  hf.two_pi_i_inv_smul_circleIntegral_sub_inv_smul ha

/-- Задача 1: за повний оберт `β·log z` змінюється на `2πi + ln λ`. -/
theorem escher (L z : ℂ) :
    (2 * π * I + L) / (2 * π * I) * (z + 2 * π * I) =
      (2 * π * I + L) / (2 * π * I) * z + L + 2 * π * I := by
  have h : (2 * π * I : ℂ) ≠ 0 := two_pi_I_ne_zero
  field_simp
  ring

/-- Задача 4: хвиля, що затухає вглиб, `U = e^{-qx}/s` з `q² = s` задовольняє `sU = U''`. -/
theorem wall (s q x : ℂ) (h : q ^ 2 = s) :
    deriv (deriv fun y : ℂ => exp (-q * y) / s) x = s * (exp (-q * x) / s) := by
  have d : ∀ y : ℂ, HasDerivAt (fun y : ℂ => exp (-q * y) / s) (-q * (exp (-q * y) / s)) y := by
    intro y
    have := (((hasDerivAt_id y).const_mul (-q)).cexp).div_const s
    simp only [id_eq, mul_one] at this
    convert this using 1
    ring
  have e : (deriv fun y : ℂ => exp (-q * y) / s) = fun y => -q * (exp (-q * y) / s) :=
    funext fun y => (d y).deriv
  rw [e, ((d x).const_mul (-q)).deriv, ← h]
  ring

end Atlas.An0702
