import Mathlib

/-!
# an.06.06 Інтегрування форм на орієнтованому многовиді (Шварц, т. 2, гл. VI §6, с. 183–213)

* розмірність 1: `reverse`, `substitution`, `fold`, `estimate`, `angle_circle`;
* задачі нотатки: `planimeter`, `plug_balance`, `carnot_bound`, `sums_differ`, `sums_mean`.
-/

open MeasureTheory intervalIntegral

namespace Atlas.An0606

theorem reverse (f : ℝ → ℝ) (a b : ℝ) : ∫ t in b..a, f t = -∫ t in a..b, f t :=
  integral_symm a b

/-- Теорема 34 на прямій: `∫ H*ϖ = ∫ ϖ`. -/
theorem substitution (g h h' : ℝ → ℝ) (a b : ℝ) (hh : ∀ x, HasDerivAt h (h' x) x)
    (hc : Continuous h') (hg : Continuous g) :
    ∫ x in a..b, g (h x) * h' x = ∫ y in h a..h b, g y :=
  integral_comp_mul_deriv (fun x _ => hh x) hc.continuousOn hg

theorem fold : ∫ x in (-1 : ℝ)..1, 2 * x = 0 := by
  rw [intervalIntegral.integral_const_mul, integral_id]
  norm_num

theorem estimate (f : ℝ → ℝ) (a b C : ℝ) (h : ∀ x ∈ Set.uIoc a b, ‖f x‖ ≤ C) :
    ‖∫ x in a..b, f x‖ ≤ C * |b - a| :=
  norm_integral_le_of_norm_le_const h

/-- `∫ (x dy − y dx)/(x² + y²) = 2π` по колу радіуса `r`. -/
theorem angle_circle (r : ℝ) (hr : r ≠ 0) :
    ∫ t in (0 : ℝ)..(2 * Real.pi),
      (r * Real.cos t * (r * Real.cos t) - r * Real.sin t * (-(r * Real.sin t))) /
        ((r * Real.cos t) ^ 2 + (r * Real.sin t) ^ 2) = 2 * Real.pi := by
  have h : ∀ t : ℝ, (r * Real.cos t * (r * Real.cos t) - r * Real.sin t * (-(r * Real.sin t))) /
      ((r * Real.cos t) ^ 2 + (r * Real.sin t) ^ 2) = 1 := by
    intro t
    have h1 : (r * Real.cos t) ^ 2 + (r * Real.sin t) ^ 2 = r ^ 2 := by
      have := Real.sin_sq_add_cos_sq t
      linear_combination r ^ 2 * this
    rw [h1, div_eq_one_iff_eq (pow_ne_zero 2 hr)]
    linarith
  simp only [h, intervalIntegral.integral_const, sub_zero, smul_eq_mul, mul_one]

/-- Планіметр: `T = J + ℓe`, `e = (c, s)`, `e′ = θ′·(−s, c)`. -/
theorem planimeter (a b a' b' c s w l : ℝ) (h : c ^ 2 + s ^ 2 = 1) :
    ((a + l * c) * (b' + l * (w * c)) - (b + l * s) * (a' + l * (-(w * s)))) / 2
      - (a * b' - b * a') / 2 =
    l * (b' * c - a' * s) + l ^ 2 * w / 2
      + l / 2 * ((a' * s + a * (w * c)) - (b' * c + b * (-(w * s)))) := by
  linear_combination l ^ 2 * w / 2 * h

/-- Куля-затичка, `R = 5`, `a = 3`, висота центра `4`: рівновага при глибині `18`. -/
theorem plug_balance : Real.pi * (2 * 5 ^ 3 / 3 + 5 ^ 2 * 4 - 4 ^ 3 / 3) =
    Real.pi * 3 ^ 2 * 18 := by
  ring

theorem carnot_bound (hot cold q₁ q₂ s : ℝ) (hh : 0 < hot) (hc : 0 ≤ cold) (h₁ : 0 < q₁)
    (hq : q₁ ≤ hot * s) (hr : cold * s ≤ q₂) : 1 - q₂ / q₁ ≤ 1 - cold / hot := by
  have : cold / hot ≤ q₂ / q₁ := by
    rw [div_le_div_iff₀ hh h₁]
    nlinarith [mul_le_mul_of_nonneg_left hq hc, mul_le_mul_of_nonneg_left hr hh.le]
  linarith

theorem sums_differ (w : ℕ → ℝ) (n : ℕ) :
    ∑ i ∈ Finset.range n, w (i + 1) * (w (i + 1) - w i)
      - ∑ i ∈ Finset.range n, w i * (w (i + 1) - w i) =
    ∑ i ∈ Finset.range n, (w (i + 1) - w i) ^ 2 := by
  rw [← Finset.sum_sub_distrib]
  exact Finset.sum_congr rfl fun i _ => by ring

theorem sums_mean (w : ℕ → ℝ) (n : ℕ) :
    ∑ i ∈ Finset.range n, (w i + w (i + 1)) / 2 * (w (i + 1) - w i) =
      w n ^ 2 / 2 - w 0 ^ 2 / 2 := by
  rw [← Finset.sum_range_sub (fun i => w i ^ 2 / 2)]
  exact Finset.sum_congr rfl fun i _ => by ring

end Atlas.An0606
