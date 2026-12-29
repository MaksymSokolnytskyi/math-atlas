import Mathlib

/-!
# Шабат, ч. 2, §12. Застосування

Вм'ятий полікруг, стала в оцінці Хермандера, абстрактна щілина, дивізори.
-/

namespace Atlas.Ca0912

/-- П. 37: коцикл вм'ятого полікруга — кограниця. `A`, `B` — головні частини, `R`, `R'` — правильні. -/
theorem dented {G : Type*} [AddCommGroup G] (A B R R' r : G) (h : R + R' + r = 0) :
    (-A) - (R + B + R') = -A - B + r ∧ R - (-A) = A + R ∧ (R + B + R') - R = B + R' := by
  refine ⟨?_, by abel, by abel⟩
  rw [← sub_eq_zero]
  calc -A - (R + B + R') - (-A - B + r) = -(R + R' + r) := by abel
    _ = 0 := by rw [h, neg_zero]

/-- П. 39, (14): функція `e^t / t` не менша за `e`, тому найкраща вага — `a = Д⁻²`. -/
theorem best_weight (t : ℝ) : Real.exp 1 * t ≤ Real.exp t := by
  have h := Real.add_one_le_exp (t - 1)
  calc Real.exp 1 * t ≤ Real.exp 1 * Real.exp (t - 1) := by
        have := Real.exp_pos 1
        nlinarith
    _ = Real.exp t := by rw [← Real.exp_add]; ring_nf

/-- Щілина: якщо `a‖h‖² ≤ ‖T*h‖² = E‖h‖²` для ненульового `h`, то `E ≥ a`. -/
theorem gap (a E n : ℝ) (hn : 0 < n) (h : a * n ≤ E * n) : a ≤ E :=
  le_of_mul_le_mul_right h hn

/-- П. 39, лема 1: з оцінки `‖h‖ ≤ c‖T*h‖` функціонал `T*h ↦ (f, h)` визначено коректно й обмежено. -/
theorem functional_bound {H : Type*} [NormedAddCommGroup H] [InnerProductSpace ℂ H]
    (f h t : H) (c : ℝ) (hc : ‖h‖ ≤ c * ‖t‖) : ‖inner ℂ f h‖ ≤ c * ‖f‖ * ‖t‖ := by
  have := norm_inner_le_norm (𝕜 := ℂ) f h
  nlinarith [norm_nonneg f]

/-- П. 38, теорема 3: дивізор добутку `fψ`. -/
theorem divisors {G : Type*} [AddCommGroup G] (a b c : G) : (a - b) + (b + c) = a + c := by abel

end Atlas.Ca0912
