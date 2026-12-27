import Mathlib

/-!
# de.01.02 Векторні поля на прямій (Арнольд, §2, с. 35–48)

* неєдиність для `ẋ³ = x²`; сідло перевернутого маятника;
* перший інтеграл Лотки — Вольтерра, невироджена рівновага;
* цикли системи `ṙ = cr − r³ + r⁵`; епідемія.
-/

namespace Atlas.De0102

/-- П. 2: `φ = (t/3)³` — розв'язок рівняння `ẋ³ = x²` (тобто `ẋ = x^{2/3}`), що стартує з нуля. -/
theorem second_solution (t : ℝ) :
    HasDerivAt (fun s : ℝ => (s / 3) ^ 3) ((t / 3) ^ 2) t ∧
      ((t / 3) ^ 2) ^ 3 = ((t / 3) ^ 3) ^ 2 := by
  constructor
  · have h := ((hasDerivAt_id' t).div_const 3).pow 3
    convert h using 1
    norm_num
    ring
  · ring

/-- П. 5, задача 5: на фазових кривих перевернутого маятника `x₁² − x₂²` стале. -/
theorem saddle_invariant {x y : ℝ → ℝ} {t : ℝ} (hx : HasDerivAt x (y t) t)
    (hy : HasDerivAt y (x t) t) : HasDerivAt (fun s => x s ^ 2 - y s ^ 2) 0 t := by
  have h := (hx.pow 2).sub (hy.pow 2)
  convert h using 1
  norm_num
  ring

/-- П. 7: `p + q = bx − l ln x + ay − k ln y` стале вздовж розв'язків Лотки — Вольтерра. -/
theorem prey_invariant {x y : ℝ → ℝ} {t k a l b : ℝ} (h0 : x t ≠ 0) (h1 : y t ≠ 0)
    (hx : HasDerivAt x (k * x t - a * x t * y t) t)
    (hy : HasDerivAt y (-l * y t + b * x t * y t) t) :
    HasDerivAt (fun s => b * x s - l * Real.log (x s) + (a * y s - k * Real.log (y s))) 0 t := by
  have h := ((hx.const_mul b).sub ((hx.log h0).const_mul l)).add
    ((hy.const_mul a).sub ((hy.log h1).const_mul k))
  convert h using 1
  field_simp
  ring

/-- П. 7: якобіан у рівновазі дорівнює `ab`, тож за `a, b ≠ 0` він не нуль. -/
theorem equilibrium_jacobian {a b : ℝ} (ha : a ≠ 0) (hb : b ≠ 0) :
    Matrix.det !![0, -a; b, 0] ≠ 0 := by
  simp [Matrix.det_fin_two_of, ha, hb]

/-- П. 7, задача 3: при `c > 1/4` циклів немає — радіус лише росте. -/
theorem no_cycles {c r : ℝ} (hc : 1 / 4 < c) (hr : 0 < r) : 0 < c * r - r ^ 3 + r ^ 5 := by
  have h : 0 < c - r ^ 2 + r ^ 4 := by nlinarith [sq_nonneg (r ^ 2 - 1 / 2)]
  have h1 : c * r - r ^ 3 + r ^ 5 = r * (c - r ^ 2 + r ^ 4) := by ring
  rw [h1]
  exact mul_pos hr h

/-- Задача 2: `I + S − ln S / R` стале вздовж епідемії `Ṡ = −RSI`, `İ = (RS − 1)I`. -/
theorem epidemic_invariant {s i : ℝ → ℝ} {t R : ℝ} (hR : R ≠ 0) (h0 : s t ≠ 0)
    (hs : HasDerivAt s (-R * s t * i t) t) (hi : HasDerivAt i ((R * s t - 1) * i t) t) :
    HasDerivAt (fun u => i u + s u - Real.log (s u) / R) 0 t := by
  have h := (hi.add hs).sub ((hs.log h0).div_const R)
  convert h using 1
  field_simp
  ring

end Atlas.De0102
