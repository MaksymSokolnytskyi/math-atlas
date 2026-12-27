import Mathlib

/-!
# an.06.08 Застосування форм до алгебраїчної топології (Шварц, т. 2, гл. VI §8, с. 245–324)

* теорема 50: гомотопність — відношення еквівалентності;
* теорема 51: відрізок між відображеннями — гомотопія; опукла множина однозв'язна;
* теорема 58: тотожність, з якої випливає замкненість форми тілесного кута;
* формула (57): індекс кола відносно внутрішньої точки;
* теорема 68: теорема Даламбера; теорема 69: арифметика парності;
* задачі: число Черна двозонної моделі, кількість кубітів торичного коду.
-/

namespace Atlas.An0608

/-- Теорема 50: гомотопність неперервних відображень — відношення еквівалентності. -/
theorem homotopy_equivalence (X Y : Type*) [TopologicalSpace X] [TopologicalSpace Y] :
    Equivalence (ContinuousMap.Homotopic (X := X) (Y := Y)) :=
  ContinuousMap.Homotopic.equivalence

/-- Теорема 51, серце доведення: якщо зсув коротший за відстань до `a`, відрізок оминає `a`. -/
theorem straight_line {E : Type*} [NormedAddCommGroup E] [NormedSpace ℝ E] {x y a : E}
    (h : ‖y - x‖ < ‖x - a‖) {t : ℝ} (h0 : 0 ≤ t) (h1 : t ≤ 1) : x + t • (y - x) ≠ a := by
  intro ha
  have e : x - a = -(t • (y - x)) := by rw [← ha]; abel
  have : ‖x - a‖ ≤ ‖y - x‖ := by
    rw [e, norm_neg, norm_smul, Real.norm_of_nonneg h0]
    exact mul_le_of_le_one_left (norm_nonneg _) h1
  linarith

/-- Теорема 56 для кола: непорожня опукла множина однозв'язна. -/
theorem convex_simply_connected {E : Type*} [NormedAddCommGroup E] [NormedSpace ℝ E] {s : Set E}
    (hs : Convex ℝ s) (hne : s.Nonempty) : SimplyConnectedSpace s := by
  have : ContractibleSpace s := hs.contractibleSpace hne
  infer_instance

/-- Теорема 58: сума частинних похідних поля `x / r ^ N` дорівнює нулю (`r2` — квадрат радіуса). -/
theorem divergence_free {N : ℕ} (x : Fin N → ℝ) {r2 : ℝ} (h : r2 = ∑ j, x j ^ 2) (h0 : r2 ≠ 0) :
    ∑ j, (1 - N * x j ^ 2 / r2) = 0 := by
  rw [Finset.sum_sub_distrib, ← Finset.sum_div, ← Finset.mul_sum, ← h]
  simp [h0]

/-- Формула (57): індекс кола відносно точки всередині дорівнює одиниці. -/
theorem circle_index {c a : ℂ} {R : ℝ} (ha : a ∈ Metric.ball c R) :
    (2 * Real.pi * Complex.I)⁻¹ * ∮ z in C(c, R), (z - a)⁻¹ = 1 := by
  rw [circleIntegral.integral_sub_inv_of_mem_ball ha]
  exact inv_mul_cancel₀ Complex.two_pi_I_ne_zero

/-- Наслідок 1 теореми 68 (Даламбер): многочлен додатного степеня має корінь. -/
theorem dalembert (p : Polynomial ℂ) (hp : 0 < p.degree) : ∃ z, p.IsRoot z :=
  Complex.exists_root hp

/-- Теорема 69: поле без нулів вимагає `(-1) ^ N = 1`, тобто парного `N`. -/
theorem even_only (N : ℕ) : (-1 : ℤ) ^ N = 1 ↔ Even N :=
  neg_one_pow_eq_one_iff_even (by decide)

/-- Число Черна двозонної моделі як сума знаків перетинів променя. -/
noncomputable def chern (m : ℝ) : ℤ :=
  (if -2 < m then 1 else 0) - 2 * (if 0 < m then 1 else 0) + (if 2 < m then 1 else 0)

/-- Задача 1: значення числа Черна. -/
theorem chern_values (m : ℝ) :
    (m < -2 → chern m = 0) ∧ (-2 < m → m < 0 → chern m = 1) ∧
      (0 < m → m < 2 → chern m = -1) ∧ (2 < m → chern m = 0) := by
  refine ⟨fun h => ?_, fun h h' => ?_, fun h h' => ?_, fun h => ?_⟩ <;> unfold chern
  · rw [ite_eq_right (by linarith), ite_eq_right (by linarith), ite_eq_right (by linarith)]; norm_num
  · rw [ite_eq_left h, ite_eq_right (by linarith), ite_eq_right (by linarith)]; norm_num
  · rw [ite_eq_left (by linarith), ite_eq_left h, ite_eq_right (by linarith)]; norm_num
  · rw [ite_eq_left (by linarith), ite_eq_left (by linarith), ite_eq_left h]; norm_num

/-- Задача 4: ребра мінус незалежні перевірки вершин і граней — рівно два кубіти. -/
theorem toric_qubits (n : ℕ) (hn : 0 < n) : 2 * n ^ 2 - 2 * (n ^ 2 - 1) = 2 := by
  have : 1 ≤ n ^ 2 := Nat.one_le_pow _ _ hn
  omega

end Atlas.An0608
