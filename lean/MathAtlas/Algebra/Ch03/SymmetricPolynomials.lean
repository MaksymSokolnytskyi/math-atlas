import Mathlib

/-!
Вінберг, «Курс алгебры», гл. 3 §8 — симетричні многочлени.
Нотатка: vault/algebra/03-polynomials/03.08-symmetric-polynomials/
-/

namespace Atlas.Al0308

open MvPolynomial

/-- Теорема 1 (існування): кожен симетричний многочлен — многочлен від σ₁, …, σₙ. -/
theorem theorem1_exists (R : Type*) [CommRing R] (n : ℕ) :
    Function.Surjective (esymmAlgHom (Fin n) R n) :=
  esymmAlgHom_surjective R (by simp)

/-- Теорема 1 (єдиність): представлення через σ₁, …, σₙ єдине. -/
theorem theorem1_unique (R : Type*) [CommRing R] (n : ℕ) :
    Function.Injective (esymmAlgHom (Fin n) R n) :=
  esymmAlgHom_injective R (by simp)

/-- Тотожності Ньютона (задача 3). -/
theorem newton (σ R : Type*) [Fintype σ] [CommRing R] (k : ℕ) (hk : 0 < k) :
    psum σ R k = (-1) ^ (k + 1) * k * esymm σ R k -
      ∑ a ∈ Finset.HasAntidiagonal.antidiagonal k with a.1 ∈ Set.Ioo 0 k,
        (-1) ^ a.1 * esymm σ R a.1 * psum σ R a.2 :=
  psum_eq_mul_esymm_sub_sum σ R k hk

variable {R : Type*} [CommRing R]

/-- Приклад 3: перестановка двох змінних міняє знак Вандермонда. -/
theorem vandermonde_antisymmetric (a b c : R) :
    (b - a) * (c - a) * (c - b) = -((a - b) * (c - b) * (c - a)) := by ring

/-- (15): s₂ = σ₁² − 2σ₂ (n = 3). -/
theorem eq15 (a b c : R) :
    a ^ 2 + b ^ 2 + c ^ 2 = (a + b + c) ^ 2 - 2 * (a * b + a * c + b * c) := by ring

/-- (19), приклад 6: s₃ = σ₁³ − 3σ₁σ₂ + 3σ₃ (n = 3). -/
theorem eq19 (a b c : R) :
    a ^ 3 + b ^ 3 + c ^ 3 =
      (a + b + c) ^ 3 - 3 * (a + b + c) * (a * b + a * c + b * c) + 3 * (a * b * c) := by ring

/-- Приклад 7: (x₁x₂ + x₃x₄)(x₁x₃ + x₂x₄)(x₁x₄ + x₂x₃) = σ₁²σ₄ + σ₃² − 4σ₂σ₄. -/
theorem example7 (a b c d : R) :
    (a * b + c * d) * (a * c + b * d) * (a * d + b * c) =
      (a + b + c + d) ^ 2 * (a * b * c * d) +
        (a * b * c + a * b * d + a * c * d + b * c * d) ^ 2 -
          4 * (a * b + a * c + a * d + b * c + b * d + c * d) * (a * b * c * d) := by ring

/-- Задача 1: многочлен симетричний — бо дорівнює σ₁³ − 4σ₁σ₂ + 8σ₃. -/
theorem problem1 (a b c d : R) :
    (a + b - c - d) * (a - b + c - d) * (a - b - c + d) =
      (a + b + c + d) ^ 3 - 4 * (a + b + c + d) * (a * b + a * c + a * d + b * c + b * d + c * d) +
        8 * (a * b * c + a * b * d + a * c * d + b * c * d) := by ring

/-- Приклад 8 і задача 2: для коренів x⁴ + px² + qx + r (σ₁ = 0, σ₂ = p, σ₃ = −q):
(c₁ + c₂ − c₃ − c₄)² = 4(d₁ − p) і (23). -/
theorem problem2 (c₁ c₂ c₃ : R) :
    let c₄ := -(c₁ + c₂ + c₃)
    let p := c₁ * c₂ + c₁ * c₃ + c₁ * c₄ + c₂ * c₃ + c₂ * c₄ + c₃ * c₄
    let q := -(c₁ * c₂ * c₃ + c₁ * c₂ * c₄ + c₁ * c₃ * c₄ + c₂ * c₃ * c₄)
    (c₁ + c₂ - c₃ - c₄) ^ 2 = 4 * (c₁ * c₂ + c₃ * c₄ - p) ∧
      (c₁ + c₂ - c₃ - c₄) * (c₁ - c₂ + c₃ - c₄) * (c₁ - c₂ - c₃ + c₄) = -8 * q := by
  simp only
  constructor <;> ring

/-- Дискримінант кубічного: V² = σ₁²σ₂² − 4σ₁³σ₃ − 4σ₂³ + 18σ₁σ₂σ₃ − 27σ₃². -/
theorem vandermonde_sq (a b c : R) :
    ((b - a) * (c - a) * (c - b)) ^ 2 =
      (a + b + c) ^ 2 * (a * b + a * c + b * c) ^ 2 - 4 * (a + b + c) ^ 3 * (a * b * c) -
          4 * (a * b + a * c + b * c) ^ 3 +
        18 * (a + b + c) * (a * b + a * c + b * c) * (a * b * c) - 27 * (a * b * c) ^ 2 := by ring

end Atlas.Al0308
