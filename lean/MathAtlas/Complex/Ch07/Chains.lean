import Mathlib

/-!
# Шабат, ч. 2, §5. Теорема Коші — Пуанкаре

Межа межі, обернена теорема Коші; зсунута поверхня, датчики, комплексний крок, сітка.
-/

namespace Atlas.Ca0705

/-- П. 12: `∂∂ = 0` для трикутника — коефіцієнти при вершинах взаємно знищуються. -/
theorem boundary_triangle (p₀ p₁ p₂ : ℤ) : (p₂ - p₁) - (p₂ - p₀) + (p₁ - p₀) = 0 := by
  ring

/-- П. 12 для тетраедра: кожне ребро входить двічі з протилежними знаками. -/
theorem boundary_tetrahedron (e₀₁ e₀₂ e₀₃ e₁₂ e₁₃ e₂₃ : ℤ) :
    (e₂₃ - e₁₃ + e₁₂) - (e₂₃ - e₀₃ + e₀₂) + (e₁₃ - e₀₃ + e₀₁) - (e₁₂ - e₀₂ + e₀₁) = 0 := by
  ring

/-- Приклад до теореми 3: дійсний якобіан множення на `a + bi` — квадрат модуля. -/
theorem jacobian (a b : ℝ) : a * a - (-b) * b = Complex.normSq ⟨a, b⟩ := by
  simp [Complex.normSq_apply]

/-- Задача 1: на висоті `k` хвиля зникає — повний квадрат. -/
theorem shifted_wave (x k : ℂ) :
    Complex.I * k * (x + Complex.I * k) - (x + Complex.I * k) ^ 2 / 2 = -(x ^ 2 / 2) - k ^ 2 / 2 := by
  linear_combination (k ^ 2 / 2) * Complex.I_sq

/-- Задача 2: у циклі з чотирьох ребер без трикутників одна дірка. -/
theorem square_hole : (4 : ℤ) - (4 - 1) - 0 = 1 := by norm_num

/-- Задача 3: для кубічного многочлена комплексний крок помиляється лише на `h²`. -/
theorem complex_step (x h : ℝ) : ((⟨x, h⟩ : ℂ) ^ 3).im = h * (3 * x ^ 2 - h ^ 2) := by
  simp [pow_succ, Complex.mul_im, Complex.mul_re]
  ring

/-- Задача 4: дискретна дивергенція ротора вздовж однієї осі. -/
theorem no_charge (e₀₀ e₁₀ e₀₁ e₁₁ : ℝ) : ((e₁₁ - e₁₀) - (e₀₁ - e₀₀)) - ((e₁₁ - e₀₁) - (e₁₀ - e₀₀)) = 0 := by
  ring

end Atlas.Ca0705
