import Mathlib

/-!
# an.07.06 Теореми Асколі й Монтеля (Шварц, VII §6, с. 455–501)

* теорема Бера й границя рівностепенево неперервної сім'ї — через mathlib;
* задачі: код кривої, різницева схема, точка межі для методу Ньютона, корені многочленів із `±1`.
-/

namespace Atlas.An0706

open Filter Topology

/-- Наслідок 1 теореми 44: поточкова границя рівностепенево неперервних функцій неперервна. -/
theorem limit_continuous {X : Type*} [TopologicalSpace X] {F : ℕ → X → ℝ} {f : X → ℝ}
    (hF : Equicontinuous F) (h : Tendsto F atTop (𝓝 f)) : Continuous f :=
  h.continuous_of_equicontinuous hF

/-- Повний метричний простір — простір Бера. -/
theorem baire {X : Type*} [MetricSpace X] [CompleteSpace X] {U : ℕ → Set X}
    (ho : ∀ n, IsOpen (U n)) (hd : ∀ n, Dense (U n)) : Dense (⋂ n, U n) :=
  dense_iInter_of_isOpen_nat ho hd

/-- Задача 1: один біт повертає значення в коридор ширини `ε`. -/
theorem one_bit {c v w ε : ℝ} (h : |v - c| ≤ ε) (hw : |w - v| ≤ ε) :
    |w - (if c ≤ w then c + ε else c - ε)| ≤ ε := by
  rw [abs_le] at *
  split_ifs <;> constructor <;> linarith [h.1, h.2, hw.1, hw.2]

/-- Задача 2: пилкоподібні дані схема множить на `1 − 2r`. -/
theorem zigzag (r a : ℝ) : (1 - r) * a + r * (-a) = (1 - 2 * r) * a := by ring

/-- Задача 2: при `r > 1` множник за модулем більший за одиницю. -/
theorem unstable {r : ℝ} (h : 1 < r) : 1 < |1 - 2 * r| := by
  rw [abs_of_neg (by linarith)]
  linarith

/-- Задача 3: у точці з `z³ = −1/2` крок Ньютона для `z³ = 1` потрапляє в нуль. -/
theorem newton_to_zero {z : ℂ} (h : z ^ 3 = -1 / 2) : z - (z ^ 3 - 1) / (3 * z ^ 2) = 0 := by
  have hz : z ≠ 0 := by
    rintro rfl
    norm_num at h
  field_simp
  linear_combination 2 * h

theorem half_sum (n : ℕ) : ∑ k ∈ Finset.range n, (1 / 2 : ℝ) ^ (k + 1) = 1 - (1 / 2) ^ n := by
  induction n with
  | zero => simp
  | succ n ih =>
    rw [Finset.sum_range_succ, ih]
    ring

/-- Задача 4: многочлен з коефіцієнтами модуля 1 не має коренів у крузі `|z| ≤ 1/2`. -/
theorem no_small_roots (n : ℕ) (a : ℕ → ℂ) (ha : ∀ k, ‖a k‖ = 1) {z : ℂ} (hz : ‖z‖ ≤ 1 / 2) :
    1 + ∑ k ∈ Finset.range n, a k * z ^ (k + 1) ≠ 0 := by
  intro h
  have h1 : ‖∑ k ∈ Finset.range n, a k * z ^ (k + 1)‖ = 1 := by
    rw [eq_neg_of_add_eq_zero_right h]
    simp
  have h2 : ‖∑ k ∈ Finset.range n, a k * z ^ (k + 1)‖ ≤
      ∑ k ∈ Finset.range n, (1 / 2 : ℝ) ^ (k + 1) := by
    refine norm_sum_le_of_le _ fun k _ => ?_
    rw [norm_mul, ha, one_mul, norm_pow]
    exact pow_le_pow_left₀ (norm_nonneg z) hz _
  have h3 : (0 : ℝ) < (1 / 2) ^ n := by positivity
  rw [half_sum] at h2
  linarith

end Atlas.An0706
