import Mathlib

/-!
# de.01.01 Фазові простори (Арнольд, §1, с. 11–35)

* розв'язки рівнянь росту, вибуху й логістичного; квота вилову;
* малі коливання: енергія, сфери у фазовому просторі сферичного маятника;
* годинник: стала швидкість і стискання.
-/

namespace Atlas.De0101

/-- П. 6: `x = x₀ eᵏᵗ` задовольняє `ẋ = kx`. -/
theorem growth (k c t : ℝ) :
    HasDerivAt (fun s => c * Real.exp (k * s)) (k * (c * Real.exp (k * t))) t := by
  have h := (((hasDerivAt_id' t).const_mul k).exp).const_mul c
  convert h using 1
  ring

/-- П. 7: `x = 1/(C − t)` задовольняє `ẋ = x²` і не доживає до `t = C`. -/
theorem explosion (c t : ℝ) (h : c - t ≠ 0) :
    HasDerivAt (fun s => (c - s)⁻¹) (((c - t)⁻¹) ^ 2) t := by
  have h1 : HasDerivAt (fun s => c - s) (-1) t := by
    simpa using (hasDerivAt_id t).const_sub c
  convert h1.inv h using 1
  field_simp

/-- П. 9: за квоти `c > 1/4` популяція спадає за будь-якої чисельності. -/
theorem overfishing {c : ℝ} (h : 1 / 4 < c) (x : ℝ) : (1 - x) * x - c < 0 := by
  nlinarith [sq_nonneg (x - 1 / 2)]

/-- П. 9: точки `1/2 ± d` — рівноваги при `c = 1/4 − d²`. -/
theorem equilibria (d x : ℝ) :
    (1 - x) * x - (1 / 4 - d ^ 2) = 0 ↔ x = 1 / 2 - d ∨ x = 1 / 2 + d := by
  constructor
  · intro h
    have h1 : (x - (1 / 2 - d)) * (x - (1 / 2 + d)) = 0 := by linear_combination -h
    rcases mul_eq_zero.mp h1 with h2 | h2
    · left; linarith
    · right; linarith
  · rintro (rfl | rfl) <;> ring

/-- П. 10: відносна квота дає той самий найбільший улов `1/4`. -/
theorem relative_quota (p : ℝ) : p * (1 - p) ≤ 1 / 4 := by
  nlinarith [sq_nonneg (p - 1 / 2)]

/-- П. 15: вектор швидкості `(x₂, −x₁)` перпендикулярний до радіуса й має ту саму довжину. -/
theorem rotation_field (a b : ℝ) : a * b + b * (-a) = 0 ∧ b ^ 2 + (-a) ^ 2 = a ^ 2 + b ^ 2 := by
  constructor <;> ring

/-- П. 18, задача 1: рух сферичного маятника лишається на сфері. -/
theorem stays_on_sphere (a b c d t : ℝ) :
    (a * Real.cos t + b * Real.sin t) ^ 2 + (b * Real.cos t - a * Real.sin t) ^ 2 +
        ((c * Real.cos t + d * Real.sin t) ^ 2 + (d * Real.cos t - c * Real.sin t) ^ 2) =
      a ^ 2 + b ^ 2 + (c ^ 2 + d ^ 2) := by
  linear_combination (a ^ 2 + b ^ 2 + c ^ 2 + d ^ 2) * Real.sin_sq_add_cos_sq t

/-- Задача 4: відхилення енергії від усталеної множиться на `q` за кожне коливання. -/
theorem clock_contracts {q e s : ℝ} (hs : s = q * s + e) (w : ℝ) :
    q * w + e - s = q * (w - s) := by
  linear_combination -hs

end Atlas.De0101
