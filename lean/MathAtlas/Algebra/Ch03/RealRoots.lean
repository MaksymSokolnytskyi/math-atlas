import Mathlib

/-!
Вінберг, «Курс алгебры», гл. 3 §4 — корені многочленів з дійсними коефіцієнтами.
Нотатка: vault/algebra/03-polynomials/03.04-real-roots/
-/

namespace Atlas.Al0304

open Polynomial

/-- Теорема 1: разом з коренем `c` многочлен з дійсними коефіцієнтами має корінь `c̄`. -/
theorem conj_root (f : ℝ[X]) {c : ℂ} (h : aeval c f = 0) : aeval (starRingEnd ℂ c) f = 0 := by
  rw [aeval_conj, h, map_zero]

/-- Наслідок: незвідні над ℝ многочлени мають степінь не більше 2. -/
theorem irreducible_deg_le_two {f : ℝ[X]} (hf : Irreducible f) : f.degree ≤ 2 :=
  hf.degree_le_two

/-- Приклад 2: розклад над ℝ многочлена з прикладу 2.3. -/
theorem example2 :
    ((X - C (2 : ℝ)) ^ 3 * (X ^ 2 + X + 1) : ℝ[X]) =
      X ^ 5 - C 5 * X ^ 4 + C 7 * X ^ 3 - C 2 * X ^ 2 + C 4 * X - C 8 := by
  simp only [map_ofNat]
  ring

/-- Приклад 3: `x⁴ + x² − 4x + 1` має корінь в (0, 1) — теорема про проміжне значення. -/
theorem example3_root :
    ∃ x ∈ Set.Icc (0 : ℝ) 1, x ^ 4 + x ^ 2 - 4 * x + 1 = 0 := by
  have hc : ContinuousOn (fun x : ℝ => x ^ 4 + x ^ 2 - 4 * x + 1) (Set.Icc 0 1) := by fun_prop
  have h := intermediate_value_Icc' (zero_le_one' ℝ) hc
  obtain ⟨x, hx, hx0⟩ := h (by norm_num : (0 : ℝ) ∈ Set.Icc _ _)
  exact ⟨x, hx, hx0⟩

/-- Теорема 2 (Декарт): додатних коренів з кратностями не більше, ніж змін знака. -/
theorem descartes (f : ℝ[X]) : f.roots.countP (0 < ·) ≤ f.signVariations :=
  roots_countP_pos_le_signVariations f

/-- Лема 2, ключовий крок: теорема Ролля. -/
theorem rolle {f : ℝ → ℝ} {a b : ℝ} (hab : a < b) (hf : ContinuousOn f (Set.Icc a b))
    (h : f a = f b) : ∃ c ∈ Set.Ioo a b, deriv f c = 0 :=
  exists_deriv_eq_zero hab hf h

end Atlas.Al0304
