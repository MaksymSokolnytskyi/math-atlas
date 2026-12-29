import Mathlib

/-!
# Шабат, ч. 1, §13. Розклади цілих і мероморфних функцій

Поправка в ряді котангенса, оцінка залишку в теоремі 2, повторювачі, втрачений відлік.
-/

namespace Atlas.Ca0513

/-- П. 42, приклад 2: поправлений доданок спадає як `1/n²`. -/
theorem corrected_term (z a : ℂ) (ha : a ≠ 0) (hz : z ≠ a) : 1 / (z - a) + 1 / a = z / ((z - a) * a) := by
  have h : z - a ≠ 0 := sub_ne_zero.2 hz
  field_simp
  ring

/-- П. 42, теорема 2: ядро з відкинутими членами (один крок геометричної прогресії). -/
theorem kernel_step (z w : ℂ) (hw : w ≠ 0) (h : w ≠ z) : 1 / (w - z) - 1 / w = z / (w * (w - z)) := by
  have h1 : w - z ≠ 0 := sub_ne_zero.2 h
  field_simp
  ring

/-- П. 43: нескінченний добуток синуса — границя (теорема mathlib). -/
theorem sine_product (z : ℂ) :
    Filter.Tendsto (fun n : ℕ => (Real.pi : ℂ) * z * ∏ j ∈ Finset.range n, (1 - z ^ 2 / ((j : ℂ) + 1) ^ 2)) Filter.atTop
      (nhds (Complex.sin (Real.pi * z))) :=
  Complex.tendsto_euler_sin_prod z

/-- П. 42, (7) для `π ctg πz` (теорема mathlib). -/
theorem cot_expansion (z : ℂ) (hz : z ∈ Complex.integerComplement) :
    (Real.pi : ℂ) * Complex.cot (Real.pi * z) - 1 / z = ∑' n : ℕ, (1 / (z - (n + 1)) + 1 / (z + (n + 1))) :=
  cot_series_rep' hz

/-- Задача 2: `n` повторювачів дають не менше за `2√(ag)`. -/
theorem repeaters (a g n : ℝ) (hn : 0 < n) : 4 * (a * g) ≤ (a / n + n * g) ^ 2 := by
  have h : a / n * (n * g) = a * g := by field_simp
  nlinarith [sq_nonneg (a / n - n * g)]

/-- Задача 4: втрачений відлік однозначно визначений рівнянням `x = r x + s`. -/
theorem lost_sample (x s r : ℝ) (hr : r < 1) (h : x = r * x + s) : x = s / (1 - r) := by
  rw [eq_div_iff (by linarith)]
  linarith

end Atlas.Ca0513
