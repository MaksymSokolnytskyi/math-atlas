import Mathlib

/-!
# Арнольд, гл. 3, §17. Матриця експоненти: дійсні різні власні числа

Доданок `e^{λt} ξ` — розв'язок; приклад маятника з сильним тертям; перевернутий маятник; дискретний випадок;
задачі про генератор, репліки й перехідний ріст.
-/

namespace Atlas.De0317

/-- П. 1: власний вектор дає розв'язок `e^{λt} ξ`. -/
theorem mode_solves {E : Type*} [NormedAddCommGroup E] [NormedSpace ℝ E] (A : E →L[ℝ] E) {ξ : E} {l_ : ℝ}
    (h : A ξ = l_ • ξ) (t : ℝ) :
    HasDerivAt (fun s => Real.exp (l_ * s) • ξ) (A (Real.exp (l_ * t) • ξ)) t := by
  have h1 : HasDerivAt (fun s => Real.exp (l_ * s)) (Real.exp (l_ * t) * l_) t := by
    simpa using ((hasDerivAt_id t).const_mul l_).exp
  have h2 := h1.smul_const ξ
  rw [map_smul, h, smul_smul]
  exact h2

/-- П. 2: при `k = 10/3` власні числа маятника `-1/3` і `-3`. -/
theorem pendulum_eigenvectors :
    (!![0, 1; -1, -10 / 3] : Matrix (Fin 2) (Fin 2) ℝ).mulVec ![-3, 1] = (-1 / 3 : ℝ) • ![-3, 1] ∧
      (!![0, 1; -1, -10 / 3] : Matrix (Fin 2) (Fin 2) ℝ).mulVec ![1, -3] = (-3 : ℝ) • ![1, -3] := by
  constructor <;> ext i <;> fin_cases i <;> simp [Matrix.mulVec, dotProduct, Fin.sum_univ_two] <;> norm_num

/-- П. 2, задача 2: корені `λ² + kλ - 1 = 0` мають різні знаки при будь-якому терті. -/
theorem inverted_saddle {a b : ℝ} (hp : a * b = -1) : a < 0 ∧ 0 < b ∨ b < 0 ∧ 0 < a := by
  have h : a * b < 0 := by linarith
  rcases mul_neg_iff.mp h with h | h
  · exact Or.inr ⟨h.2, h.1⟩
  · exact Or.inl ⟨h.1, h.2⟩

/-- П. 3: степінь власного числа задовольняє рекурентне правило. -/
theorem power_recurrence {q p r : ℝ} (h : q ^ 2 = p * q + r) (n : ℕ) :
    q ^ (n + 2) = p * q ^ (n + 1) + r * q ^ n := by
  rw [pow_add, h]
  ring

/-- Задача 2: у момент максимуму активності материнського й дочірнього нуклідів рівні. -/
theorem peak_equal_activity {m d a b : ℝ} (h : a * m - b * d = 0) : a * m = b * d := by
  linarith

/-- Задача 3: середній час до втрати двох копій. -/
theorem mean_time_to_loss {l_ m x y : ℝ} (hl : 0 < l_) (h2 : 2 * l_ * x = 1 + m * y) (h1 : (l_ + m) * y = 2 * l_ * x) :
    x + y = (3 * l_ + m) / (2 * l_ ^ 2) := by
  have hy : y = 1 / l_ := by
    field_simp
    linarith
  subst hy
  field_simp at *
  linarith

/-- Задача 4: `e^{-s} - e^{-2s} ≤ 1/4`, рівність при `e^{-s} = 1/2`. -/
theorem streak_bound (s : ℝ) : Real.exp (-s) - Real.exp (-2 * s) ≤ 1 / 4 := by
  have h : Real.exp (-2 * s) = Real.exp (-s) ^ 2 := by
    rw [← Real.exp_natCast_mul]
    congr 1
    push_cast
    ring
  rw [h]
  nlinarith [sq_nonneg (Real.exp (-s) - 1 / 2)]

end Atlas.De0317
