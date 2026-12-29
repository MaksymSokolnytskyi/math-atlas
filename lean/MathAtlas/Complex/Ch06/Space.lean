import Mathlib

/-!
# Шабат, ч. 2, §1. Комплексний простір

Дві метрики, комплексні й дійсні площини, розшарування Гопфа, оцінка піка, проєкція на остов.
-/

namespace Atlas.Ca0601

/-- П. 1, (13): `ρ ≤ |·|` — кожна координата не більша за евклідову норму. -/
theorem coordinate_le {n : ℕ} (z : Fin n → ℂ) (k : Fin n) : ‖z k‖ ^ 2 ≤ ∑ j, ‖z j‖ ^ 2 :=
  Finset.single_le_sum (f := fun j => ‖z j‖ ^ 2) (fun _ _ => sq_nonneg _) (Finset.mem_univ k)

/-- П. 1, (13): `|·|² ≤ n ρ²`. -/
theorem norm_le_max {n : ℕ} (z : Fin n → ℂ) (r : ℝ) (h : ∀ j, ‖z j‖ ≤ r) : ∑ j, ‖z j‖ ^ 2 ≤ n * r ^ 2 := by
  calc ∑ j, ‖z j‖ ^ 2 ≤ ∑ _j : Fin n, r ^ 2 := Finset.sum_le_sum fun j _ => pow_le_pow_left₀ (norm_nonneg _) (h j) 2
    _ = n * r ^ 2 := by simp

/-- Дійсна площина `ℝ² ⊂ ℂ²` не комплексна: разом із `z` і `iz` вона містить лише нуль. -/
theorem real_plane (z : ℂ) (h : z.im = 0) (hi : (Complex.I * z).im = 0) : z = 0 := by
  have hr : z.re = 0 := by simpa using hi
  exact Complex.ext hr h

/-- Відображення Гопфа влучає у сферу. -/
theorem hopf_on_sphere (a b c d : ℝ) :
    (2 * (a * c + b * d)) ^ 2 + (2 * (b * c - a * d)) ^ 2 + ((a ^ 2 + b ^ 2) - (c ^ 2 + d ^ 2)) ^ 2 =
      ((a ^ 2 + b ^ 2) + (c ^ 2 + d ^ 2)) ^ 2 := by
  ring

/-- Відображення Гопфа не помічає спільного множника модуля 1. -/
theorem hopf_phase (u z w : ℂ) (hu : u * (starRingEnd ℂ) u = 1) :
    (u * z) * (starRingEnd ℂ) (u * w) = z * (starRingEnd ℂ) w := by
  rw [map_mul]
  linear_combination (z * (starRingEnd ℂ) w) * hu

/-- Задача 2: пік не більший за `n` середніх. -/
theorem peak_bound {n : ℕ} (a : Fin n → ℝ) : (∑ k, a k) ^ 2 ≤ n * ∑ k, a k ^ 2 := by
  simpa using sq_sum_le_card_mul_sum_sq (s := Finset.univ) (f := a)

/-- Задача 3: від `z` до кола радіуса `r` не ближче, ніж `| |z| − r |`. -/
theorem circle_distance (z w : ℂ) (r : ℝ) (h : ‖w‖ = r) : |‖z‖ - r| ≤ ‖z - w‖ := by
  rw [← h]
  exact abs_norm_sub_norm_le z w

end Atlas.Ca0601
