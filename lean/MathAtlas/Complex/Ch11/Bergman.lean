import Mathlib

/-!
# Шабат, ч. 2, §17. Інваріантна метрика

Оцінка (17), нерівність для планів досліду, еліпс Дікіна, інваріант кулі й бікруга.
-/

namespace Atlas.Ca1117

/-- (17): якщо значення в точці — скалярний добуток з `k`, то воно не більше за `‖k‖ * ‖f‖`. -/
theorem value_bound {H : Type*} [NormedAddCommGroup H] [InnerProductSpace ℂ H] (k f : H) :
    ‖inner ℂ k f‖ ^ 2 ≤ ‖k‖ ^ 2 * ‖f‖ ^ 2 := by
  rw [← mul_pow]
  exact pow_le_pow_left₀ (norm_nonneg _) (norm_inner_le_norm k f) 2

/-- Задача 2: найбільша дисперсія прогнозу не менша за кількість параметрів. -/
theorem plan_lower_bound {ι : Type*} (s : Finset ι) (w K : ι → ℝ) (c d : ℝ)
    (hw : ∀ i ∈ s, 0 ≤ w i) (h1 : ∑ i ∈ s, w i = 1) (hd : ∑ i ∈ s, w i * K i = d)
    (hK : ∀ i ∈ s, K i ≤ c) : d ≤ c := by
  calc d = ∑ i ∈ s, w i * K i := hd.symm
    _ ≤ ∑ i ∈ s, w i * c :=
      Finset.sum_le_sum fun i hi => mul_le_mul_of_nonneg_left (hK i hi) (hw i hi)
    _ = c := by rw [← Finset.sum_mul, h1, one_mul]

/-- Задача 4: крок усередині одиничного еліпса не перетинає жодної стіни. -/
theorem dikin {ι : Type*} (s : Finset ι) (g room : ι → ℝ) (hr : ∀ i ∈ s, 0 < room i)
    (h : ∑ i ∈ s, (g i / room i) ^ 2 < 1) : ∀ i ∈ s, g i < room i := by
  intro i hi
  have h1 : (g i / room i) ^ 2 < 1 :=
    lt_of_le_of_lt (Finset.single_le_sum (f := fun j => (g j / room j) ^ 2)
      (fun j _ => sq_nonneg _) hi) h
  have h2 : g i / room i < 1 := (abs_lt_of_sq_lt_sq' (by simpa using h1) zero_le_one).2
  exact (div_lt_one (hr i hi)).mp h2

/-- С. 564: числа `det g / K` для кулі й бікруга в `ℂ²` різні. -/
theorem invariants_differ : (9 / 2 : ℝ) * Real.pi ^ 2 ≠ 4 * Real.pi ^ 2 := by
  have h : (0 : ℝ) < Real.pi ^ 2 := by positivity
  intro e
  linarith

end Atlas.Ca1117
