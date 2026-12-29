import Mathlib

/-!
# Шабат, ч. 2, §10. Мероморфні функції та проблеми Кузена

Узгодженість дробів, коцикл і розбиття одиниці, розклад Хефера й збереження енергії.
-/

namespace Atlas.Ca0910

/-- П. 30: узгодженість дробів транзитивна в кільці без дільників нуля. -/
theorem fraction_trans {R : Type*} [CommRing R] [IsDomain R] (a b c a' b' c' : R) (hb : b' ≠ 0)
    (h₁ : a * b' = b * a') (h₂ : b * c' = c * b') : a * c' = c * a' := by
  apply mul_right_cancel₀ hb
  linear_combination c' * h₁ + a' * h₂

/-- П. 31, теорема 2: усереднення з вагами перетворює коцикл на різницю. -/
theorem glue {ι : Type*} (s : Finset ι) (e ha hb : ι → ℝ) (h : ℝ) (he : ∑ i ∈ s, e i = 1)
    (hc : ∀ i ∈ s, hb i - ha i = h) : ∑ i ∈ s, e i * hb i - ∑ i ∈ s, e i * ha i = h := by
  rw [← Finset.sum_sub_distrib]
  calc ∑ i ∈ s, (e i * hb i - e i * ha i) = ∑ i ∈ s, e i * h :=
        Finset.sum_congr rfl fun i hi => by rw [← mul_sub, hc i hi]
    _ = h := by rw [← Finset.sum_mul, he, one_mul]

/-- Задача 1: сума вздовж трикутника показує саме похибку, а не самі годинники. -/
theorem triangle (a b c err : ℝ) : (b - a) + (c - b + err) + (a - c) = err := by ring

/-- Теорема 2 (Хефер) для кубічної частини `x²y − y³/3`. -/
theorem hefer_cubic (x y u v : ℝ) :
    (u ^ 2 * v - v ^ 3 / 3) - (x ^ 2 * y - y ^ 3 / 3)
      = (u - x) * ((u + x) * (v + y) / 2)
        + (v - y) * ((u ^ 2 + x ^ 2) / 2 - (v ^ 2 + v * y + y ^ 2) / 3) := by
  ring

/-- Задача 4: крок `(Δq, Δp) = τ(P₂, −P₁)` не змінює `H`, бо `ΔH = P₁Δq + P₂Δp`. -/
theorem energy (P₁ P₂ τ : ℝ) : P₁ * (τ * P₂) + P₂ * (-(τ * P₁)) = 0 := by ring

end Atlas.Ca0910
