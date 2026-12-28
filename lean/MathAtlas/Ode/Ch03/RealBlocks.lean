import Mathlib

/-!
# Арнольд, гл. 3, §20. Комплексифікація дійсного лінійного рівняння

Дійсна й уявна частини розв'язку; дія на площині, натягнутій на них; комплексна структура з характеристичного
рівняння; маятник із тертям; задачі.
-/

namespace Atlas.De0320

open Complex

variable {E : Type*} [AddCommGroup E] [Module ℝ E]

/-- Лема 2 (алгебраїчна частина): `x + iy` — власний вектор ⇔ `Ax = αx − ωy`, `Ay = ωx + αy`.
Тоді площина `⟨x, y⟩` інваріантна. -/
theorem plane_invariant (A : E →ₗ[ℝ] E) {x y : E} {a w : ℝ} (hx : A x = a • x - w • y)
    (hy : A y = w • x + a • y) (p q : ℝ) :
    A (p • x + q • y) = (p * a + q * w) • x + (q * a - p * w) • y := by
  rw [map_add, map_smul, map_smul, hx, hy]
  module

/-- П. 3 (виноска): якщо `A² − 2αA + (α² + ω²)E = 0`, то `I = (A − αE)/ω` задовольняє `I² = −E`. -/
theorem complex_structure {R : Type*} [Ring R] [Algebra ℝ R] {A : R} {a w : ℝ} (hw : w ≠ 0)
    (h : A * A - (2 * a) • A + (a ^ 2 + w ^ 2) • (1 : R) = 0) :
    (w⁻¹ • (A - a • (1 : R))) * (w⁻¹ • (A - a • (1 : R))) = -1 := by
  have h1 : (A - a • (1 : R)) * (A - a • (1 : R)) = -(w ^ 2 • (1 : R)) := by
    have : (A - a • (1 : R)) * (A - a • (1 : R)) =
        (A * A - (2 * a) • A + (a ^ 2 + w ^ 2) • (1 : R)) - w ^ 2 • (1 : R) := by
      simp only [sub_mul, mul_sub, smul_mul_assoc, mul_smul_comm, one_mul, mul_one]
      module
    rw [this, h, zero_sub]
  rw [smul_mul_smul_comm, h1, smul_neg, smul_smul]
  have : w⁻¹ * w⁻¹ * w ^ 2 = 1 := by field_simp
  rw [this, one_smul]

/-- П. 6: сума спряжених доданків дійсна. -/
theorem conjugate_pair (c z : ℂ) :
    c * z + (starRingEnd ℂ) c * (starRingEnd ℂ) z = ((2 * (c * z).re : ℝ) : ℂ) := by
  rw [← map_mul, Complex.add_conj]

/-- П. 5: при `|k| < 2` корені `λ² + kλ + 1` дорівнюють `−k/2 ± iω`, `ω² = 1 − k²/4`. -/
theorem pendulum_roots {k w : ℝ} (h : w ^ 2 = 1 - k ^ 2 / 4) :
    ((-k / 2 + w * I : ℂ)) ^ 2 + k * (-k / 2 + w * I) + 1 = 0 := by
  have h' : (w : ℂ) ^ 2 = 1 - (k : ℂ) ^ 2 / 4 := by exact_mod_cast h
  linear_combination (w : ℂ) ^ 2 * Complex.I_sq - h'

/-- Задача 1 автора: `x⁗ + 4x = 0`, корені `±1 ± i`. -/
theorem quartic_root : (1 + I) ^ 4 + 4 = 0 := by
  linear_combination (I ^ 2 + 4 * I + 5) * Complex.I_sq

/-- Задача 2: власне число кола з трьох генів, `λ = −1 − g ω`, `ω³ = 1`. -/
theorem ring_eigenvector {g w : ℂ} (h : w ^ 3 = 1) :
    -(1 : ℂ) - g * w ^ 2 * w ^ 0 = -1 - g * w ^ 2 ∧ -w - g * 1 = (-1 - g * w ^ 2) * w ∧
      -w ^ 2 - g * w = (-1 - g * w ^ 2) * w ^ 2 := by
  refine ⟨by ring, ?_, ?_⟩
  · linear_combination (g) * h
  · linear_combination (g * w) * h

/-- Задача 4: комплексні корені `λ² − c(1+v)λ + cv` мають модуль `√(cv)`. -/
theorem cycle_modulus {c v : ℝ} {z : ℂ} (h1 : z + (starRingEnd ℂ) z = (c * (1 + v) : ℝ))
    (h2 : z * (starRingEnd ℂ) z = (c * v : ℝ)) : Complex.normSq z = c * v ∧ 2 * z.re = c * (1 + v) := by
  constructor
  · rw [Complex.mul_conj] at h2
    exact_mod_cast h2
  · rw [Complex.add_conj] at h1
    exact_mod_cast h1

end Atlas.De0320
