import Mathlib

/-!
# Шабат, ч. 2, §4. Многовиди й форми

Орієнтація комплексних карт, розклад форми на бістепені, склеювання; голоморфна форма катеноїда, рівняння Ріккаті у двох картах.
-/

namespace Atlas.Ca0704

/-- П. 9: дійсний якобіан множення на `a + bi` додатний, тому комплексні многовиди орієнтовні. -/
theorem jacobian (a b : ℝ) : Matrix.det !![a, -b; b, a] = a ^ 2 + b ^ 2 := by
  rw [Matrix.det_fin_two_of]
  ring

/-- П. 10: `a dx + b dy = p dz + q dz̄`. -/
theorem split_types (a b x y : ℂ) :
    (a - Complex.I * b) / 2 * (x + Complex.I * y) + (a + Complex.I * b) / 2 * (x - Complex.I * y) = a * x + b * y := by
  linear_combination (-b * y) * Complex.I_sq

/-- П. 10: добуток двох 1-форм на площині множиться на якобіан. -/
theorem wedge (a₁ a₂ b₁ b₂ p q r s : ℝ) :
    (a₁ * p + a₂ * r) * (b₁ * q + b₂ * s) - (a₁ * q + a₂ * s) * (b₁ * p + b₂ * r) =
      (a₁ * b₂ - a₂ * b₁) * (p * s - q * r) := by
  ring

/-- П. 11, задача 3: склеювання не збільшує похибки. -/
theorem glue (e u v ε : ℝ) (h0 : 0 ≤ e) (h1 : e ≤ 1) (hu : |u| ≤ ε) (hv : |v| ≤ ε) : |e * u + (1 - e) * v| ≤ ε := by
  rw [abs_le] at *
  constructor <;> nlinarith [mul_nonneg h0 (sub_nonneg.mpr hu.2), mul_nonneg (sub_nonneg.mpr h1) (sub_nonneg.mpr hv.2),
    mul_nonneg h0 (by linarith [hu.1] : 0 ≤ u + ε), mul_nonneg (sub_nonneg.mpr h1) (by linarith [hv.1] : 0 ≤ v + ε)]

/-- Задача 1: форма `(sh ζ, −i ch ζ, 1)dζ` ізотропна. -/
theorem isotropic (z : ℂ) : Complex.sinh z ^ 2 + (-Complex.I * Complex.cosh z) ^ 2 + 1 ^ 2 = 0 := by
  have h := Complex.cosh_sq_sub_sinh_sq z
  linear_combination Complex.cosh z ^ 2 * Complex.I_sq - h

/-- Задача 2: рівняння `y' = q − y²` у карті `w = 1/y` має вигляд `w' = 1 − q w²`. -/
theorem riccati (q y : ℝ) (h : y ≠ 0) : -(q - y ^ 2) / y ^ 2 = 1 - q * (1 / y) ^ 2 := by
  field_simp
  ring

end Atlas.Ca0704
