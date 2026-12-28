import Mathlib

/-!
# Арнольд, гл. 5, §36. Індекси особливих точок векторного поля

Близькі поля не зникають разом; лічба вершин і перевалів; непарність числа зображень лінзи; степінь
протилежного відображення.
-/

namespace Atlas.De0536

/-- П. 2: якщо `w` відрізняється від `v` менш ніж на довжину `v`, то жоден вектор відрізка між ними не нуль. -/
theorem no_zero_between {E : Type*} [NormedAddCommGroup E] [NormedSpace ℝ E] {v w : E} (h : ‖w - v‖ < ‖v‖) {t : ℝ}
    (h0 : 0 ≤ t) (h1 : t ≤ 1) : v + t • (w - v) ≠ 0 := by
  intro e
  have hv : v = -(t • (w - v)) := eq_neg_of_add_eq_zero_left e
  have : ‖v‖ ≤ ‖w - v‖ := by
    calc ‖v‖ = ‖t • (w - v)‖ := by rw [← norm_neg (t • (w - v)), ← hv]
      _ = t * ‖w - v‖ := by rw [norm_smul, Real.norm_of_nonneg h0]
      _ ≤ 1 * ‖w - v‖ := mul_le_mul_of_nonneg_right h1 (norm_nonneg _)
      _ = ‖w - v‖ := one_mul _
  exact absurd h (not_lt.2 this)

/-- П. 1: поле `zⁿ` на колі `z = e^{it}` повернуте на кут `nt`, тобто робить `n` обертів. -/
theorem power_turns (n : ℤ) (t : ℝ) : Complex.exp (t * Complex.I) ^ n = Complex.exp ((n * t : ℝ) * Complex.I) := by
  rw [← Complex.exp_intCast_mul]
  congr 1
  push_cast
  ring

/-- Задача 1: у трикутнику з різними висотами рівно одна вершина середня. -/
theorem one_middle {a b c : ℝ} (hab : a ≠ b) (hbc : b ≠ c) (hac : a ≠ c) :
    ((if (b < a) = (c < a) then 0 else 1) + (if (a < b) = (c < b) then 0 else 1) + (if (a < c) = (b < c) then 0 else 1)
      : ℕ) = 1 := by
  rcases lt_or_gt_of_ne hab with h1 | h1 <;> rcases lt_or_gt_of_ne hbc with h2 | h2 <;>
    rcases lt_or_gt_of_ne hac with h3 | h3 <;>
    first
      | (exfalso; linarith)
      | simp [h1, h2, h3, h1.not_gt, h2.not_gt, h3.not_gt]

/-- Задача 1: сума індексів `V − F/2` дорівнює `V − E + F`, бо кожне ребро належить двом трикутникам. -/
theorem index_sum {V E F : ℝ} (h : 2 * E = 3 * F) : V - F / 2 = V - E + F := by linarith

/-- Задача 2: якщо індекси `±1` дають у сумі `1`, то точок непарна кількість. -/
theorem images_odd {p m : ℕ} (h : (p : ℤ) - m = 1) : Odd (p + m) := ⟨m, by omega⟩

/-- П. 8: степінь відображення `x ↦ −x` визначається знаком `det(−1) = (−1)ⁿ`. -/
theorem antipodal (n : ℕ) : (-(1 : Matrix (Fin n) (Fin n) ℝ)).det = (-1) ^ n := by
  rw [Matrix.det_neg, Matrix.det_one, Fintype.card_fin, mul_one]

end Atlas.De0536
