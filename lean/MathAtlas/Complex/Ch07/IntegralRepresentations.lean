import Mathlib

/-!
# Шабат, ч. 2, §6. Інтегральні зображення

Розклад Хефера, скорочення неголоморфних частин у формулі Вейля; рівноваги, очищення проєктора.
-/

namespace Atlas.Ca0706

/-- Коефіцієнти Хефера для `W = z₂² + z₁`. -/
theorem hefer (a b z w : ℂ) : (b ^ 2 + a) - (w ^ 2 + z) = (a - z) * 1 + (b - w) * (b + w) := by
  ring

/-- П. 18: у різниці форм `Ω_i − Ω_j` спряжені величини `a', b'` входять лише множником `aa' + bb'`. -/
theorem weil_difference (a b a' b' p₁ p₂ q₁ q₂ : ℂ) :
    (p₁ * b' - p₂ * a') * (a * q₁ + b * q₂) - (q₁ * b' - q₂ * a') * (a * p₁ + b * p₂)
      = (a * a' + b * b') * (p₁ * q₂ - p₂ * q₁) := by
  ring

/-- Задача 1: ідеальний процесор дає `(N − 1)/(N + 1)`. -/
theorem ideal_score (n : ℝ) (h : 0 < n) : n * n * (2 / (n * (n + 1))) - 1 = (n - 1) / (n + 1) := by
  field_simp
  ring

/-- Задача 2: якщо `g·P = 1`, то `P` не має нулів. -/
theorem no_hidden_zero (g p : ℂ) (h : g * p = 1) : p ≠ 0 := by
  rintro rfl
  simp at h

/-- Задача 3: сума обернених якобіанів у чотирьох рівновагах конкуренції. -/
theorem competition (a b : ℝ) (ha : 1 - a ≠ 0) (hb : 1 - b ≠ 0) :
    1 + 1 / -(1 - b) + 1 / -(1 - a) + (1 - a * b) / ((1 - a) * (1 - b)) = 0 := by
  field_simp
  ring

/-- Задача 4: крок `x ↦ x(3 − x²)/2` для `P = (1 + x)/2` — це `3P² − 2P³`. -/
theorem purification (x : ℝ) :
    (1 + x * (3 - x ^ 2) / 2) / 2 = 3 * ((1 + x) / 2) ^ 2 - 2 * ((1 + x) / 2) ^ 3 := by
  ring

/-- Задача 4: відхилення від `±1` щокроку майже підноситься до квадрата. -/
theorem quadratic_convergence (x : ℝ) :
    1 - (x * (3 - x ^ 2) / 2) ^ 2 = (1 - x ^ 2) ^ 2 * (4 - x ^ 2) / 4 := by
  ring

end Atlas.Ca0706
