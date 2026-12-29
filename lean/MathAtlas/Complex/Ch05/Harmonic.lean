import Mathlib

/-!
# Шабат, ч. 1, §14. Гармонічні й субгармонічні функції

Середнє й максимум, ядро Пуассона, контрприклад до задачі 19, обертове сідло.
-/

namespace Atlas.Ca0514

/-- П. 44: якщо значення — середнє чотирьох сусідів і не менше за кожне з них, усі рівні (дискретний принцип максимуму). -/
theorem discrete_maximum (u a b c d : ℝ) (h : u = (a + b + c + d) / 4) (ha : a ≤ u) (hb : b ≤ u) (hc : c ≤ u) (hd : d ≤ u) :
    a = u ∧ b = u ∧ c = u ∧ d = u := by
  refine ⟨?_, ?_, ?_, ?_⟩ <;> linarith

/-- П. 45, (4): ядро Пуассона додатне. -/
theorem kernel_positive (r c : ℝ) (h0 : 0 ≤ r) (h1 : r < 1) (hc : c ≤ 1) : 0 < (1 - r ^ 2) / (1 - 2 * r * c + r ^ 2) := by
  have h2 : 0 < 1 - r ^ 2 := by nlinarith
  have h3 : 0 < 1 - 2 * r * c + r ^ 2 := by nlinarith [mul_le_mul_of_nonneg_left hc h0, sq_pos_of_pos (sub_pos.2 h1)]
  exact div_pos h2 h3

/-- Нерівність Гарнака: верхня межа ядра. -/
theorem harnack_upper (r c : ℝ) (h0 : 0 ≤ r) (h1 : r < 1) (hc : c ≤ 1) :
    (1 - r ^ 2) / (1 - 2 * r * c + r ^ 2) ≤ (1 + r) / (1 - r) := by
  have h3 : 0 < 1 - 2 * r * c + r ^ 2 := by nlinarith [mul_le_mul_of_nonneg_left hc h0, sq_pos_of_pos (sub_pos.2 h1)]
  rw [div_le_div_iff₀ h3 (sub_pos.2 h1)]
  nlinarith [mul_nonneg (mul_nonneg h0 (sub_nonneg.2 hc)) (by linarith : (0 : ℝ) ≤ 1 + r)]

/-- П. 45: найбільше значення середнього не більше за найбільше значення даних. -/
theorem average_le (s : Finset ℕ) (w u : ℕ → ℝ) (M : ℝ) (hw : ∀ i ∈ s, 0 ≤ w i) (h1 : ∑ i ∈ s, w i = 1) (hu : ∀ i ∈ s, u i ≤ M) :
    ∑ i ∈ s, w i * u i ≤ M := by
  calc ∑ i ∈ s, w i * u i ≤ ∑ i ∈ s, w i * M := Finset.sum_le_sum fun i hi => mul_le_mul_of_nonneg_left (hu i hi) (hw i hi)
    _ = M := by rw [← Finset.sum_mul, h1, one_mul]

/-- Обертове сідло: характеристичне рівняння `μ² + 2w²μ + (w⁴ − 1) = 0`, `μ = λ²`, при `w > 1` має лише від'ємні дійсні корені. -/
theorem spinning_saddle (w μ : ℝ) (hw : 1 < w) (h : μ ^ 2 + (2 * w ^ 2) * μ + (w ^ 4 - 1) = 0) : μ < 0 := by
  by_contra h0
  have h1 : 0 ≤ μ := not_lt.1 h0
  have h2 : 1 < w ^ 2 := by nlinarith
  nlinarith [mul_nonneg (by positivity : (0 : ℝ) ≤ 2 * w ^ 2) h1, sq_nonneg μ]

end Atlas.Ca0514
