import Mathlib

/-!
# Шабат, ч. 2, §3. Голоморфні функції

Логарифмічна опуклість, тотожності Ньютона для двох нулів, спряжені радіуси; каскади, фільтр.
-/

namespace Atlas.Ca0603

/-- Лінійна функція, нульова в дійсних точках, нульова всюди (найпростіший випадок єдиності). -/
theorem real_points (a b : ℂ) (h : ∀ x y : ℝ, a * x + b * y = 0) (z w : ℂ) : a * z + b * w = 0 := by
  have ha : a = 0 := by simpa using h 1 0
  have hb : b = 0 := by simpa using h 0 1
  simp [ha, hb]

/-- А на комплексній прямій `z₂ = 0` нуля замало. -/
theorem zero_on_a_line : (∀ z : ℂ, (fun _ w : ℂ => w) z 0 = 0) ∧ (fun _ w : ℂ => w) (0 : ℂ) 1 ≠ 0 := by
  simp

/-- Теорема 3: якщо члени обмежені в двох точках, то обмежені і в середній за логарифмами. -/
theorem log_convex (p q M t : ℝ) (hp : 0 ≤ p) (hq : 0 ≤ q) (hpM : p ≤ M) (hqM : q ≤ M) (h0 : 0 ≤ t) (h1 : t ≤ 1) :
    p ^ t * q ^ (1 - t) ≤ M := by
  have h := Real.geom_mean_le_arith_mean2_weighted h0 (sub_nonneg.mpr h1) hp hq (by ring)
  nlinarith [mul_le_mul_of_nonneg_left hpM h0, mul_le_mul_of_nonneg_left hqM (sub_nonneg.mpr h1)]

/-- Теорема 5, крок 4 для двох нулів: коефіцієнти через суми степенів. -/
theorem newton_two (u v : ℂ) : u * v = ((u + v) ^ 2 - (u ^ 2 + v ^ 2)) / 2 := by
  ring

/-- Задача 2: точка межі області збіжності на діагоналі. -/
theorem diagonal_radius : 2 * (√2 - 1) + (√2 - 1) ^ 2 = 1 := by
  have h : √2 ^ 2 = 2 := Real.sq_sqrt (by norm_num)
  linear_combination h

/-- Задача 3: з двох каскадів зі сталим добутком підсилень найшвидші однакові. -/
theorem equal_steps (x y : ℝ) : 4 * (x * y) ≤ (x + y) ^ 2 := by
  nlinarith [sq_nonneg (x - y)]

/-- Задача 4: достатня умова стійкості. -/
theorem stable_of_small (a b c z w : ℂ) (h : ‖a‖ + ‖b‖ + ‖c‖ < 1) (hz : ‖z‖ ≤ 1) (hw : ‖w‖ ≤ 1) :
    1 - a * z - b * w - c * (z * w) ≠ 0 := by
  intro e
  have e1 : (1 : ℂ) = a * z + b * w + c * (z * w) := by linear_combination e
  have h1 : (1 : ℝ) ≤ ‖a * z‖ + ‖b * w‖ + ‖c * (z * w)‖ := by
    calc (1 : ℝ) = ‖(1 : ℂ)‖ := by simp
      _ = ‖a * z + b * w + c * (z * w)‖ := by rw [← e1]
      _ ≤ _ := norm_add₃_le
  rw [norm_mul, norm_mul, norm_mul, norm_mul] at h1
  have h2 : ‖z‖ * ‖w‖ ≤ 1 := mul_le_one₀ hz (norm_nonneg _) hw
  nlinarith [mul_le_mul_of_nonneg_left hz (norm_nonneg a), mul_le_mul_of_nonneg_left hw (norm_nonneg b),
    mul_le_mul_of_nonneg_left h2 (norm_nonneg c)]

/-- Задача 4: рядок і стовпець окремо стійкі, а разом — ні: нуль знаменника всередині бікруга. -/
theorem hidden_zero : 1 - (3 / 5 : ℚ) * (5 / 6) - 3 / 5 * (5 / 6) = 0 ∧ (5 / 6 : ℚ) < 1 := by
  norm_num

end Atlas.Ca0603
