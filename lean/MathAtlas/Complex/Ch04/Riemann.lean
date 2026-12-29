import Mathlib

/-!
# Шабат, ч. 1, §11. Теорема Рімана

Крок доведення розтягує; група автоморфізмів; межа для велосипеда із заднім кермом.
-/

namespace Atlas.Ca0411

open Complex

/-- П. 38, в): множник кроку більший за одиницю: `(1 + b)/(2√b) > 1` при `0 < b < 1`. -/
theorem step_stretches (b : ℝ) (h0 : 0 < b) (h1 : b < 1) : 1 < (1 + b) / (2 * Real.sqrt b) := by
  have hs : 0 < Real.sqrt b := Real.sqrt_pos.2 h0
  rw [lt_div_iff₀ (by positivity)]
  have h2 : Real.sqrt b ≠ 1 := by
    intro h
    have := Real.sq_sqrt h0.le
    rw [h] at this
    linarith
  nlinarith [Real.sq_sqrt h0.le, sq_pos_of_ne_zero (sub_ne_zero.2 h2)]

/-- П. 38, в): якщо `f₀(a) = c ≠ 0`, центрування збільшує похідну. -/
theorem centring_stretches (c : ℝ) (h0 : 0 < c) (h1 : c < 1) : 1 < 1 / (1 - c ^ 2) := by
  rw [lt_div_iff₀ (by nlinarith)]
  nlinarith

/-- П. 38, а): вітки кореня не мають спільних значень: `w² = (−w)²`, а `w = −w` лише для нуля. -/
theorem branches_disjoint (w : ℂ) (h : w = -w) : w = 0 := by
  have h2 : (2 : ℂ) * w = 0 := by linear_combination h
  simpa using h2

/-- П. 36: конформної карти всієї площини на круг немає (теорема Ліувілля). -/
theorem no_map_of_plane (f : ℂ → ℂ) (hf : Differentiable ℂ f) (hb : ∀ z, ‖f z‖ < 1) (z w : ℂ) : f z = f w :=
  hf.apply_eq_apply_of_bounded (isBounded_iff_forall_norm_le.2 ⟨1, by rintro _ ⟨x, rfl⟩; exact (hb x).le⟩) z w

/-- Задача 2: запас `M < 2` вимагає, щоб нуль був утричі правіше за полюс. -/
theorem bicycle (p z : ℝ) (hp : 0 < p) (hz : p < z) (h : (z + p) / (z - p) < 2) : 3 * p < z := by
  rw [div_lt_iff₀ (by linarith)] at h
  linarith

end Atlas.Ca0411
