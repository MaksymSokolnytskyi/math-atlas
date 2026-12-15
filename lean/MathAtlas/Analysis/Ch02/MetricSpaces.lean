import Mathlib

/-!
Шварц, т. 1, гл. II §1 — метричні простори, елементарні приклади.
Нотатка: vault/analysis/02-topology/02.01-metric-spaces/an.02.01 Metric spaces. Elementary examples.md

Наслідки нерівності трикутника (II, 1; 2), (II, 1; 3); приклади 2° і 4° (метрика |F x − F y|,
дискретна метрика); норми (II, 1; 4)–(II, 1; 7); нерівність Коші — Буняковського — Шварца
(II, 1; 10) і тотожність Лагранжа; задача 4 (мінімум 6/11); метрика Геммінга.
-/

namespace Atlas.An0201

open Finset

/-- (II, 1; 2): кожна сторона трикутника не менша за різницю двох інших. -/
theorem reverse_triangle {E : Type*} [MetricSpace E] (x y z : E) :
    |dist x y - dist y z| ≤ dist x z := by
  rw [abs_sub_le_iff]
  constructor
  · have := dist_triangle x z y
    rw [dist_comm z y] at this
    linarith
  · have := dist_triangle y x z
    rw [dist_comm y x] at this
    linarith

/-- (II, 1; 3): узагальнена нерівність трикутника (ламана). -/
theorem polygon {E : Type*} [MetricSpace E] (x : ℕ → E) (n : ℕ) :
    dist (x 0) (x n) ≤ ∑ i ∈ range n, dist (x i) (x (i + 1)) :=
  dist_le_range_sum_dist x n

/-- Приклад 2°: |F x − F y| — метрика, якщо F ін'єктивна (зокрема, строго монотонна).
Перевіряємо аксіому, яка залежить від F: додатність. -/
theorem transport_pos {F : ℝ → ℝ} (hF : Function.Injective F) {x y : ℝ} (h : x ≠ y) :
    0 < |F x - F y| :=
  abs_pos.mpr (sub_ne_zero.mpr (hF.ne h))

/-- Без ін'єктивності додатність ламається: F = x² склеює ±1. -/
theorem transport_needs_injective : |(-1 : ℝ) ^ 2 - 1 ^ 2| = 0 := by norm_num

/-- Приклад 4°: дискретна «відстань» 0/1. -/
def discreteDist {E : Type*} [DecidableEq E] (x y : E) : ℝ := if x = y then 0 else 1

/-- Дискретна метрика задовольняє нерівність трикутника. -/
theorem discrete_triangle {E : Type*} [DecidableEq E] (x y z : E) :
    discreteDist x z ≤ discreteDist x y + discreteDist y z := by
  unfold discreteDist
  split_ifs <;> simp_all

/-- (II, 1; 5): узагальнена умова опуклості для норми. -/
theorem norm_sum {V : Type*} [NormedAddCommGroup V] (s : Finset ℕ) (x : ℕ → V) :
    ‖∑ i ∈ s, x i‖ ≤ ∑ i ∈ s, ‖x i‖ :=
  norm_sum_le s x

/-- (II, 1; 6): ‖x − y‖ ≥ |‖x‖ − ‖y‖|. -/
theorem norm_sub_ge {V : Type*} [NormedAddCommGroup V] (x y : V) : |‖x‖ - ‖y‖| ≤ ‖x - y‖ :=
  abs_norm_sub_norm_le x y

/-- Відстань з норми інваріантна щодо зсуву… -/
theorem dist_translate {V : Type*} [NormedAddCommGroup V] (x y a : V) :
    dist (x - a) (y - a) = dist x y :=
  dist_sub_right x y a

/-- …і однорідна: d(λx, λy) = |λ| d(x, y). -/
theorem dist_homothety {V : Type*} [NormedAddCommGroup V] [NormedSpace ℝ V] (c : ℝ) (x y : V) :
    dist (c • x) (c • y) = |c| * dist x y := by
  rw [dist_smul₀, Real.norm_eq_abs]

/-- (II, 1; 7): кулі нормованого простору опуклі. -/
theorem ball_convex {V : Type*} [NormedAddCommGroup V] [NormedSpace ℝ V] (a : V) (r : ℝ) :
    Convex ℝ (Metric.closedBall a r) :=
  convex_closedBall a r

/-- (II, 1; 10): нерівність Коші — Буняковського — Шварца для скінченних сум. -/
theorem cauchy_schwarz (s : Finset ℕ) (a b : ℕ → ℝ) :
    (∑ i ∈ s, a i * b i) ^ 2 ≤ (∑ i ∈ s, a i ^ 2) * ∑ i ∈ s, b i ^ 2 :=
  sum_mul_sq_le_sq_mul_sq s a b

/-- Тотожність Лагранжа в ℝ²: різниця в КБШ — квадрат площі паралелограма. -/
theorem lagrange2 (a₁ a₂ b₁ b₂ : ℝ) :
    (a₁ ^ 2 + a₂ ^ 2) * (b₁ ^ 2 + b₂ ^ 2) - (a₁ * b₁ + a₂ * b₂) ^ 2 = (a₁ * b₂ - a₂ * b₁) ^ 2 := by
  ring

/-- Задача 4: на площині x + y + z = 1 маємо x² + 2y² + 3z² ≥ 6/11. -/
theorem problem_min {x y z : ℝ} (h : x + y + z = 1) : 6 / 11 ≤ x ^ 2 + 2 * y ^ 2 + 3 * z ^ 2 := by
  nlinarith [sq_nonneg (x - 2 * y), sq_nonneg (x - 3 * z), sq_nonneg (2 * y - 3 * z)]

/-- …і мінімум досягається в (6/11, 3/11, 2/11). -/
theorem problem_min_attained :
    (6 / 11 : ℝ) + 3 / 11 + 2 / 11 = 1 ∧
      (6 / 11 : ℝ) ^ 2 + 2 * (3 / 11) ^ 2 + 3 * (2 / 11) ^ 2 = 6 / 11 := by
  constructor <;> norm_num

/-- Метрика Геммінга задовольняє нерівність трикутника (задача 5). -/
theorem hamming_triangle {n : ℕ} (x y z : Fin n → Bool) :
    hammingDist x z ≤ hammingDist x y + hammingDist y z :=
  hammingDist_triangle x y z

end Atlas.An0201
