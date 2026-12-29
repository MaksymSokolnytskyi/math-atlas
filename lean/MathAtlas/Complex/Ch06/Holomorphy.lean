import Mathlib

/-!
# Шабат, ч. 2, §2. Поняття голоморфності

Розрив при нарізній гладкості, нарізно лінійні функції, приріст по координатах; форма лінії, проби, гребінь.
-/

namespace Atlas.Ca0602

/-- П. 3: приклад автора — `xy/(x² + y²)`. -/
noncomputable def ridge (x y : ℝ) : ℝ := x * y / (x ^ 2 + y ^ 2)

/-- На обох осях функція тотожно нульова. -/
theorem ridge_axes (t : ℝ) : ridge t 0 = 0 ∧ ridge 0 t = 0 := by
  constructor <;> simp [ridge]

/-- А на діагоналі дорівнює `1/2` як завгодно близько до нуля. -/
theorem ridge_diagonal (t : ℝ) (ht : t ≠ 0) : ridge t t = 1 / 2 := by
  unfold ridge
  field_simp
  ring

/-- Нарізно лінійна функція є многочленом за сукупністю змінних (найпростіший випадок задачі 16). -/
theorem separately_affine (f : ℝ → ℝ → ℝ) (hx : ∀ y, ∃ a b, ∀ x, f x y = a * x + b) (hy : ∀ x, ∃ a b, ∀ y, f x y = a * y + b) :
    ∃ p q r s, ∀ x y, f x y = p * (x * y) + q * x + r * y + s := by
  obtain ⟨a0, b0, h0⟩ := hy 0
  obtain ⟨a1, b1, h1⟩ := hy 1
  refine ⟨a1 - a0, b1 - b0, a0, b0, fun x y => ?_⟩
  obtain ⟨a, b, h⟩ := hx y
  have e0 := h 0
  have e1 := h 1
  rw [h0 y] at e0
  rw [h1 y] at e1
  rw [h x]
  linear_combination (x - 1) * e0 - x * e1

/-- П. 5, (2) для двох змінних: приріст — сума приростів по координатах. -/
theorem telescoping (f : ℂ → ℂ → ℂ) (a b c d : ℂ) : f a b - f c d = (f a b - f c b) + (f c b - f c d) := by
  ring

/-- Задача 2: дійсна частина добутку = добуток вбирань мінус добуток дисперсій. -/
theorem twisted_line (x y : ℝ) :
    (1 - x * y) / ((1 + x ^ 2) * (1 + y ^ 2)) = 1 / (1 + x ^ 2) * (1 / (1 + y ^ 2)) - x / (1 + x ^ 2) * (y / (1 + y ^ 2)) := by
  have h1 : (1 + x ^ 2) ≠ 0 := by positivity
  have h2 : (1 + y ^ 2) ≠ 0 := by positivity
  field_simp

/-- Задача 3: `73` проби, кожна вдала з шансом не більше `3/4`. -/
theorem probes : ((3 : ℚ) / 4) ^ 73 < 1 / 10 ^ 9 := by norm_num

/-- Задача 4: за сталого `v` найкраще `u = −ρv`, а не нуль. -/
theorem best_knob (u v r : ℝ) : (1 - r ^ 2) * v ^ 2 ≤ u ^ 2 + 2 * r * u * v + v ^ 2 := by
  nlinarith [sq_nonneg (u + r * v)]

end Atlas.Ca0602
