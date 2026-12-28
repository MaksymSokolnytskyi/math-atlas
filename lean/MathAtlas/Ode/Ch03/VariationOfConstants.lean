import Mathlib

/-!
# Арнольд, гл. 3, §29. Варіація сталих

Формула `φ = g c`: рівняння для `c` найпростіше; осцилятор під дією сили; задачі: резонансний доданок і поворот
перигелію, рейтинг зі згасанням зберігає порядок, поштовх унизу не змінює фази.
-/

namespace Atlas.De0329

/-- П. 3, теорема: якщо `ġ = a g`, то похідна `g c` дорівнює `a (g c) + g ċ`. -/
theorem deriv_product {𝔸 : Type*} [NormedRing 𝔸] [NormedAlgebra ℝ 𝔸] {g c : ℝ → 𝔸} {a c' : 𝔸} {t : ℝ}
    (hg : HasDerivAt g (a * g t) t) (hc : HasDerivAt c c' t) :
    HasDerivAt (fun s => g s * c s) (a * (g t * c t) + g t * c') t := by
  have h := hg.mul hc
  rw [mul_assoc] at h
  exact h

/-- П. 3, теорема: `g c` розв'язує `ẋ = a x + h` рівно коли `ċ = g⁻¹ h`. -/
theorem variation_iff {𝔸 : Type*} [NormedRing 𝔸] [NormedAlgebra ℝ 𝔸] {g c : ℝ → 𝔸} {a c' h u : 𝔸} {t : ℝ}
    (hg : HasDerivAt g (a * g t) t) (hc : HasDerivAt c c' t) (hu : u * g t = 1) (hu' : g t * u = 1) :
    HasDerivAt (fun s => g s * c s) (a * (g t * c t) + h) t ↔ c' = u * h := by
  constructor
  · intro H
    have := (deriv_product hg hc).unique H
    have h1 : g t * c' = h := add_left_cancel this
    rw [← h1, ← mul_assoc, hu, one_mul]
  · intro H
    have := deriv_product hg hc
    rwa [H, ← mul_assoc (g t) u h, hu', one_mul] at this

/-- П. 3, задача 1: `x = c₁ cos t + c₂ sin t` з `ċ₁ = −f sin t`, `ċ₂ = f cos t` розв'язує `ẍ + x = f`. -/
theorem forced_oscillator {c₁ c₂ f : ℝ → ℝ} {t : ℝ} (h1 : HasDerivAt c₁ (-(f t * Real.sin t)) t)
    (h2 : HasDerivAt c₂ (f t * Real.cos t) t) :
    HasDerivAt (fun s => c₁ s * Real.cos s + c₂ s * Real.sin s) (-(c₁ t * Real.sin t) + c₂ t * Real.cos t) t ∧
      HasDerivAt (fun s => -(c₁ s * Real.sin s) + c₂ s * Real.cos s)
        (f t - (c₁ t * Real.cos t + c₂ t * Real.sin t)) t := by
  have hp := Real.sin_sq_add_cos_sq t
  constructor
  · convert (h1.mul (Real.hasDerivAt_cos t)).add (h2.mul (Real.hasDerivAt_sin t)) using 1
    ring
  · convert (h1.mul (Real.hasDerivAt_sin t)).neg.add (h2.mul (Real.hasDerivAt_cos t)) using 1
    linear_combination (-f t) * hp

/-- Задача 2: резонансний доданок `2 cos φ` дає розв'язок `φ sin φ`, що росте. -/
theorem secular_term (φ : ℝ) :
    HasDerivAt (fun s => s * Real.sin s) (Real.sin φ + φ * Real.cos φ) φ ∧
      HasDerivAt (fun s => Real.sin s + s * Real.cos s) (2 * Real.cos φ - φ * Real.sin φ) φ := by
  constructor
  · convert (hasDerivAt_id' φ).mul (Real.hasDerivAt_sin φ) using 1
    ring
  · convert (Real.hasDerivAt_sin φ).add ((hasDerivAt_id' φ).mul (Real.hasDerivAt_cos φ)) using 1
    ring

/-- Задача 3: спільний множник згасання не змінює порядку. -/
theorem decay_keeps_order (r t a b : ℝ) :
    a * Real.exp (-(r * t)) ≤ b * Real.exp (-(r * t)) ↔ a ≤ b :=
  mul_le_mul_iff_of_pos_right (Real.exp_pos _)

/-- Задача 4: поштовх у нижній точці (`x = 0`) міняє розмах, але не нуль фази: `x` лишається нулем. -/
theorem kick_at_bottom {A ψ k : ℝ} (h : Real.sin ψ = 0) :
    (A * Real.sin ψ) * Real.cos ψ - (A * Real.cos ψ + k) * Real.sin ψ = 0 := by
  rw [h]
  ring

end Atlas.De0329
