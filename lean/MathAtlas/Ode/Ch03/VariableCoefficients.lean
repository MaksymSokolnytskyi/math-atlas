import Mathlib

/-!
# Арнольд, гл. 3, §27. Лінійні неавтономні рівняння

Вронскіан гойдалки сталий; «заморожені» коефіцієнти обманюють; зведення до вигляду `ẍ + Qx = 0`; кутова швидкість
Штурма; задачі: лінза зберігає фазову площу, відмови сплесками, адіабатичний інваріант.
-/

namespace Atlas.De0327

/-- П. 6, приклад 1: для `ẍ = −q(t)x` вронскіан `x₁ẋ₂ − x₂ẋ₁` не змінюється. -/
theorem swing_wronskian {x₁ y₁ x₂ y₂ q : ℝ → ℝ} {t : ℝ} (h1 : HasDerivAt x₁ (y₁ t) t)
    (h2 : HasDerivAt y₁ (-(q t * x₁ t)) t) (h3 : HasDerivAt x₂ (y₂ t) t)
    (h4 : HasDerivAt y₂ (-(q t * x₂ t)) t) :
    HasDerivAt (fun s => x₁ s * y₂ s - x₂ s * y₁ s) 0 t := by
  have h := (h1.mul h4).sub (h3.mul h2)
  convert h using 1
  ring

/-- Контрприклад: слід `−1/2`, визначник `1/2` — за кожного `t` обидва власні числа ліворуч. -/
theorem frozen_trace_det {c s : ℝ} (h : c ^ 2 + s ^ 2 = 1) :
    (-1 + 3 / 2 * c ^ 2) + (-1 + 3 / 2 * s ^ 2) = -1 / 2 ∧
      (-1 + 3 / 2 * c ^ 2) * (-1 + 3 / 2 * s ^ 2) - (1 - 3 / 2 * s * c) * (-1 - 3 / 2 * s * c) = 1 / 2 := by
  constructor
  · linear_combination 3 / 2 * h
  · linear_combination -3 / 2 * h

/-- …а розв'язок `e^{t/2}(−cos t, sin t)` росте. -/
theorem frozen_solution_grows (t : ℝ) :
    HasDerivAt (fun s : ℝ => -(Real.exp (s / 2) * Real.cos s))
        ((-1 + 3 / 2 * Real.cos t ^ 2) * (-(Real.exp (t / 2) * Real.cos t)) +
          (1 - 3 / 2 * Real.sin t * Real.cos t) * (Real.exp (t / 2) * Real.sin t)) t ∧
      HasDerivAt (fun s : ℝ => Real.exp (s / 2) * Real.sin s)
        ((-1 - 3 / 2 * Real.sin t * Real.cos t) * (-(Real.exp (t / 2) * Real.cos t)) +
          (-1 + 3 / 2 * Real.sin t ^ 2) * (Real.exp (t / 2) * Real.sin t)) t := by
  have h0 : HasDerivAt (fun s : ℝ => s / 2) (1 / 2) t := (hasDerivAt_id' t).div_const 2
  have he : HasDerivAt (fun s : ℝ => Real.exp (s / 2)) (Real.exp (t / 2) * (1 / 2)) t := h0.exp
  have hp := Real.sin_sq_add_cos_sq t
  constructor
  · convert (he.mul (Real.hasDerivAt_cos t)).neg using 1
    linear_combination (-(3 / 2) * Real.exp (t / 2) * Real.cos t) * hp
  · convert he.mul (Real.hasDerivAt_sin t) using 1
    linear_combination (3 / 2 * Real.exp (t / 2) * Real.sin t) * hp

/-- П. 7, твердження 4: `φ̇ = (qx² + y²)/(x² + y²)`; при більшому `q` кут росте не повільніше. -/
theorem faster_angle {q Q x y : ℝ} (h : q ≤ Q) (hr : 0 < x ^ 2 + y ^ 2) :
    (q * x ^ 2 + y ^ 2) / (x ^ 2 + y ^ 2) ≤ (Q * x ^ 2 + y ^ 2) / (x ^ 2 + y ^ 2) := by
  gcongr

/-- П. 7: заміна `x = u·z` з `u̇ = −pu/2` прибирає `ẋ` з `ẍ + pẋ + qx = 0`. -/
theorem normal_form (u p dp q z dz ddz : ℝ) :
    (((p ^ 2 / 4 - dp / 2) * u) * z + 2 * (-(p * u) / 2) * dz + u * ddz) +
        p * ((-(p * u) / 2) * z + u * dz) + q * (u * z) =
      u * (ddz + (q - p ^ 2 / 4 - dp / 2) * z) := by
  ring

/-- Задача 2: проліт і тонка лінза зберігають фазову площу. -/
theorem lens_preserves_area (d f : ℝ) :
    (!![1, d; 0, 1] * !![1, 0; -1 / f, 1] : Matrix (Fin 2) (Fin 2) ℝ).det = 1 := by
  rw [Matrix.det_mul, Matrix.det_fin_two_of, Matrix.det_fin_two_of]
  ring

/-- Задача 3: середнє кубів не менше за куб середнього — сплески відмов шкодять. -/
theorem bursts_hurt {a b w : ℝ} (ha : 0 ≤ a) (hb : 0 ≤ b) (h0 : 0 ≤ w) (h1 : w ≤ 1) :
    (w * a + (1 - w) * b) ^ 3 ≤ w * a ^ 3 + (1 - w) * b ^ 3 := by
  have h := (convexOn_pow 3).2 (Set.mem_Ici.2 ha) (Set.mem_Ici.2 hb) h0 (sub_nonneg.2 h1)
    (by ring)
  simpa [smul_eq_mul] using h

end Atlas.De0327
