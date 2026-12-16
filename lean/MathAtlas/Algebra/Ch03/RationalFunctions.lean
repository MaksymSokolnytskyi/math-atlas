import Mathlib

/-!
Вінберг, «Курс алгебры», гл. 3 §10 — поле раціональних дробів.
Нотатка: vault/algebra/03-polynomials/03.10-rational-functions/
-/

namespace Atlas.Al0310

open Polynomial

/-- Поле відношень: кожен елемент — частка a/b елементів кільця. -/
theorem quot_surjective (A K : Type*) [CommRing A] [Field K] [Algebra A K] [IsFractionRing A K]
    (z : K) : ∃ a, ∃ b ∈ nonZeroDivisors A, algebraMap A K a / algebraMap A K b = z :=
  IsFractionRing.div_surjective A z

/-- Нескоротний вигляд у ℚ: num/den = r і (num, den) = 1. -/
theorem rat_reduced (r : ℚ) : (r.num : ℚ) / r.den = r ∧ r.num.natAbs.Coprime r.den :=
  ⟨Rat.num_div_den r, r.reduced⟩

/-- K(x): кожна раціональна дріб — num/denom. -/
theorem ratfunc_num_div_denom {K : Type*} [Field K] (x : RatFunc K) :
    algebraMap K[X] (RatFunc K) x.num / algebraMap K[X] (RatFunc K) x.denom = x :=
  RatFunc.num_div_denom x

/-- Пропозиція 2 (34): f = gq + r, deg r < deg g. -/
theorem proposition2 {K : Type*} [Field K] (f : K[X]) {g : K[X]} (hg : g ≠ 0) :
    g * (f / g) + f % g = f ∧ (f % g).degree < g.degree :=
  ⟨EuclideanDomain.div_add_mod f g, degree_mod_lt f hg⟩

/-- Пропозиція 3 для двох взаємно простих нормованих знаменників. -/
theorem proposition3 {R : Type*} [CommRing R] (K : Type*) [Field K] [Algebra R[X] K]
    [FaithfulSMul R[X] K] (f : R[X]) {g₁ g₂ : R[X]} (h₁ : g₁.Monic) (h₂ : g₂.Monic)
    (hc : IsCoprime g₁ g₂) :
    ∃ q r₁ r₂ : R[X], r₁.degree < g₁.degree ∧ r₂.degree < g₂.degree ∧
      (algebraMap R[X] K f) / (algebraMap R[X] K g₁ * algebraMap R[X] K g₂) =
        algebraMap R[X] K q + algebraMap R[X] K r₁ / algebraMap R[X] K g₁ +
          algebraMap R[X] K r₂ / algebraMap R[X] K g₂ :=
  div_eq_quo_add_rem_div_add_rem_div K f h₁ h₂ hc

/-- Приклад 2: x/((x+1)(x²+1)²) = −1/(4(x+1)) + (x−1)/(4(x²+1)) + (x+1)/(2(x²+1)²). -/
theorem example2 (x : ℝ) (hx : x + 1 ≠ 0) :
    x / ((x + 1) * (x ^ 2 + 1) ^ 2) =
      -1 / (4 * (x + 1)) + (x - 1) / (4 * (x ^ 2 + 1)) + (x + 1) / (2 * (x ^ 2 + 1) ^ 2) := by
  have h2 : x ^ 2 + 1 ≠ 0 := by positivity
  field_simp
  ring

/-- Задача 3 при n = 2: 1/(x² − 1) = ½(1/(x − 1) − 1/(x + 1)). -/
theorem problem3_n2 (x : ℝ) (h1 : x - 1 ≠ 0) (h2 : x + 1 ≠ 0) :
    1 / (x ^ 2 - 1) = (1 / 2) * (1 / (x - 1) + (-1) / (x - (-1))) := by
  have h : x ^ 2 - 1 ≠ 0 := by
    have : x ^ 2 - 1 = (x - 1) * (x + 1) := by ring
    rw [this]; exact mul_ne_zero h1 h2
  have h2' : x - -1 ≠ 0 := by simpa using h2
  field_simp
  ring

end Atlas.Al0310
