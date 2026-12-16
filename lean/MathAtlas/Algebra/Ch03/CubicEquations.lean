import Mathlib

/-!
Вінберг, «Курс алгебры», гл. 3 §9 — кубічні рівняння.
Нотатка: vault/algebra/03-polynomials/03.09-cubic-equations/
-/

namespace Atlas.Al0309

variable {R : Type*} [CommRing R]

/-- Квадратний тричлен: D = a₀²(c₁ − c₂)², якщо a₀x² + a₁x + a₂ = a₀(x − c₁)(x − c₂). -/
theorem quadratic_disc (a₀ c₁ c₂ : R) :
    discrim a₀ (-a₀ * (c₁ + c₂)) (a₀ * c₁ * c₂) = a₀ ^ 2 * (c₁ - c₂) ^ 2 := by
  unfold discrim; ring

/-- Корінь квадратного рівняння дає D = (2a₀x + a₁)² (mathlib). -/
theorem disc_square {a b c x : R} (h : a * (x * x) + b * x + c = 0) :
    discrim a b c = (2 * a * x + b) ^ 2 :=
  discrim_eq_sq_of_quadratic_eq_zero h

/-- (28): для x³ + px + q з коренями c₁, c₂, c₃ (σ₁ = 0): D = −4p³ − 27q². -/
theorem eq28 (c₁ c₂ : R) :
    let c₃ := -(c₁ + c₂)
    let p := c₁ * c₂ + c₁ * c₃ + c₂ * c₃
    let q := -(c₁ * c₂ * c₃)
    ((c₁ - c₂) * (c₁ - c₃) * (c₂ - c₃)) ^ 2 = -4 * p ^ 3 - 27 * q ^ 2 := by
  simp only; ring

/-- Зауваження 3: дискримінант загального кубічного через коефіцієнти. -/
theorem remark3 (a₀ c₁ c₂ c₃ : R) :
    let a₁ := -a₀ * (c₁ + c₂ + c₃)
    let a₂ := a₀ * (c₁ * c₂ + c₁ * c₃ + c₂ * c₃)
    let a₃ := -a₀ * (c₁ * c₂ * c₃)
    a₀ ^ 4 * ((c₁ - c₂) * (c₁ - c₃) * (c₂ - c₃)) ^ 2 =
      a₁ ^ 2 * a₂ ^ 2 - 4 * a₁ ^ 3 * a₃ - 4 * a₀ * a₂ ^ 3 + 18 * a₀ * a₁ * a₂ * a₃ -
        27 * a₀ ^ 2 * a₃ ^ 2 := by
  simp only; ring

/-- Симетричні вирази від h₁ = x₁ + ωx₂ + ω²x₃, h₂ = x₁ + ω²x₂ + ωx₃ (ω² + ω + 1 = 0). -/
theorem h_symmetric {ω x₁ x₂ x₃ : R} (hω : ω ^ 2 + ω + 1 = 0) :
    let h₁ := x₁ + ω * x₂ + ω ^ 2 * x₃
    let h₂ := x₁ + ω ^ 2 * x₂ + ω * x₃
    let σ₁ := x₁ + x₂ + x₃
    let σ₂ := x₁ * x₂ + x₁ * x₃ + x₂ * x₃
    let σ₃ := x₁ * x₂ * x₃
    h₁ * h₂ = σ₁ ^ 2 - 3 * σ₂ ∧ h₁ ^ 3 + h₂ ^ 3 = 2 * σ₁ ^ 3 - 9 * σ₁ * σ₂ + 27 * σ₃ := by
  simp only
  have hp : (x₁ + ω * x₂ + ω ^ 2 * x₃) * (x₁ + ω ^ 2 * x₂ + ω * x₃) =
      (x₁ + x₂ + x₃) ^ 2 - 3 * (x₁ * x₂ + x₁ * x₃ + x₂ * x₃) := by
    linear_combination
      ((ω - 1) * (x₂ ^ 2 + x₃ ^ 2) + (x₁ * x₂ + x₁ * x₃) + (ω ^ 2 - ω + 1) * x₂ * x₃) * hω
  have hs : (x₁ + ω * x₂ + ω ^ 2 * x₃) + (x₁ + ω ^ 2 * x₂ + ω * x₃) = 2 * x₁ - x₂ - x₃ := by
    linear_combination (x₂ + x₃) * hω
  refine ⟨hp, ?_⟩
  have key : ∀ a b : R, a ^ 3 + b ^ 3 = (a + b) ^ 3 - 3 * (a * b) * (a + b) := fun a b => by ring
  rw [key, hp, hs]; ring

/-- Формула Кардано: якщо d₁d₂ = −3p і d₁³ + d₂³ = −27q, то c = (d₁ + d₂)/3 — корінь x³ + px + q. -/
theorem cardano {K : Type*} [Field K] [CharZero K] {p q d₁ d₂ : K} (h1 : d₁ * d₂ = -3 * p)
    (h2 : d₁ ^ 3 + d₂ ^ 3 = -27 * q) :
    ((d₁ + d₂) / 3) ^ 3 + p * ((d₁ + d₂) / 3) + q = 0 := by
  have hp : p = -(d₁ * d₂) / 3 := by linear_combination h1 / 3
  have hq : q = -(d₁ ^ 3 + d₂ ^ 3) / 27 := by linear_combination h2 / 27
  subst hp hq; ring

/-- Задача 3: d₁ − d₂ = (c₁ − c₄)(c₂ − c₃) тощо, тож D(квартики) = D(кубічної резольвенти). -/
theorem problem3 (c₁ c₂ c₃ c₄ : R) :
    let d₁ := c₁ * c₂ + c₃ * c₄
    let d₂ := c₁ * c₃ + c₂ * c₄
    let d₃ := c₁ * c₄ + c₂ * c₃
    ((d₁ - d₂) * (d₁ - d₃) * (d₂ - d₃)) ^ 2 =
      ((c₁ - c₂) * (c₁ - c₃) * (c₁ - c₄) * (c₂ - c₃) * (c₂ - c₄) * (c₃ - c₄)) ^ 2 := by
  simp only; ring

end Atlas.Al0309
