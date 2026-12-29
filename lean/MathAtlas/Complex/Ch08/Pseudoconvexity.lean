import Mathlib

/-!
# Шабат, ч. 2, §8. Псевдоопуклість

Форма Леві квадратичної функції, визначник Леві, ланцюжок для затримок, квантова швидкість, сідла.
-/

namespace Atlas.Ca0808

/-- П. 24: для `φ = |z|²` розклад Тейлора — це `2·Re(ā·w) + |w|²`: перед формою Леві стоїть `1`. -/
theorem taylor_norm (a w : ℂ) :
    Complex.normSq (a + w) = Complex.normSq a + 2 * (starRingEnd ℂ a * w).re + Complex.normSq w := by
  simp [Complex.normSq_apply, Complex.mul_re]
  ring

/-- П. 24, (13): визначник Леві при `φ₁ = 0`, `φ₂ = 1/2`. -/
theorem levi_special (a b c d : ℝ) :
    -(!![0, 0, 1/2; 0, a, b; 1/2, c, d] : Matrix (Fin 3) (Fin 3) ℝ).det = a / 4 := by
  simp [Matrix.det_fin_three]
  ring

/-- Приклад 1: трубчаста область `x₂ < ψ(x₁)`; `p = ψ'`, `q = ψ''`. -/
theorem levi_tube (p q : ℝ) :
    -(!![0, -p/2, 1/2; -p/2, -q/4, 0; 1/2, 0, 0] : Matrix (Fin 3) (Fin 3) ℝ).det = -q / 16 := by
  simp [Matrix.det_fin_three]
  ring

/-- Задача 1: якщо `|λ| ≥ 1`, то `z = λ^{-τ}` лежить у крузі. -/
theorem delay_in_disc (l : ℂ) (h : 1 ≤ ‖l‖) (t : ℕ) : ‖(l⁻¹) ^ t‖ ≤ 1 := by
  rw [norm_pow, norm_inv]
  exact pow_le_one₀ (by positivity) (inv_le_one_of_one_le₀ h)

/-- Задача 2: для кубіта під полем `(n₁, 0, n₃)`/2 дисперсія енергії в стані `|0⟩` дорівнює `n₁²/4`. -/
theorem spread (n₁ n₃ : ℝ) (h : n₁ ^ 2 + n₃ ^ 2 = 1) : 1 / 4 - (n₃ / 2) ^ 2 = (n₁ / 2) ^ 2 := by
  linear_combination -(1 / 4) * h

/-- Задача 4: сума значень квадратичної форми на `ω` та `iω` не бачить голоморфної частини. -/
theorem two_directions (h : ℝ) (k w : ℂ) :
    (h * Complex.normSq w + (k * w ^ 2).re) + (h * Complex.normSq w + (k * (Complex.I * w) ^ 2).re)
      = 2 * h * Complex.normSq w := by
  have : (Complex.I * w) ^ 2 = -(w ^ 2) := by rw [mul_pow, Complex.I_sq]; ring
  rw [this, mul_neg, Complex.neg_re]
  ring

end Atlas.Ca0808
