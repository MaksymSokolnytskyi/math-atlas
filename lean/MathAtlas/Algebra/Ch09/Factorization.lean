import Mathlib

/-!
# al.09.07 Розклад на прості множники (Вінберг, гл. 9 §7, с. 431–440)

* теореми 3–4: `factorial_normal`, `polynomial_factorial`, `mvPolynomial_factorial`;
* лема 3: `finite_domain`; приклад 4: `norm_ne_two`, `norm_ne_three`, `six`;
* задачі нотатки: `surface`, `three_means`, `composition`.
-/

namespace Atlas.Al0907

theorem factorial_normal (A : Type*) [CommRing A] [IsDomain A] [UniqueFactorizationMonoid A] :
    IsIntegrallyClosed A :=
  inferInstance

theorem polynomial_factorial (A : Type*) [CommRing A] [IsDomain A] [UniqueFactorizationMonoid A] :
    UniqueFactorizationMonoid (Polynomial A) :=
  inferInstance

theorem mvPolynomial_factorial (K : Type*) [Field K] (n : ℕ) :
    UniqueFactorizationMonoid (MvPolynomial (Fin n) K) :=
  inferInstance

theorem finite_domain (A : Type*) [CommRing A] [IsDomain A] [Finite A] : IsField A :=
  Finite.isField_of_domain A

theorem norm_ne_two (a b : ℤ) : a ^ 2 + 5 * b ^ 2 ≠ 2 := by
  intro h
  have h1 : b ^ 2 < 1 := by nlinarith [sq_nonneg a]
  have hb : b = 0 := by nlinarith [sq_nonneg b, sq_nonneg (b - 1), sq_nonneg (b + 1)]
  subst hb
  have h2 : a < 2 := by nlinarith
  have h3 : -2 < a := by nlinarith
  interval_cases a <;> omega

theorem norm_ne_three (a b : ℤ) : a ^ 2 + 5 * b ^ 2 ≠ 3 := by
  intro h
  have h1 : b ^ 2 < 1 := by nlinarith [sq_nonneg a]
  have hb : b = 0 := by nlinarith [sq_nonneg b, sq_nonneg (b - 1), sq_nonneg (b + 1)]
  subst hb
  have h2 : a < 2 := by nlinarith
  have h3 : -2 < a := by nlinarith
  interval_cases a <;> omega

/-- `2 · 3 = (1 + √−5)(1 − √−5)`. -/
theorem six : (2 * 3 : ℤ√(-5)) = ⟨1, 1⟩ * ⟨1, -1⟩ := by
  ext <;> simp

theorem surface (x y z : ℝ) : x ^ 3 + y ^ 3 + z ^ 3 - 3 * x * y * z =
    (x + y + z) * (((x - y) ^ 2 + (y - z) ^ 2 + (z - x) ^ 2) / 2) := by
  ring

theorem three_means (x y z : ℝ) (hx : 0 ≤ x) (hy : 0 ≤ y) (hz : 0 ≤ z) :
    3 * x * y * z ≤ x ^ 3 + y ^ 3 + z ^ 3 := by
  have h := surface x y z
  have h' : 0 ≤ (x + y + z) * (((x - y) ^ 2 + (y - z) ^ 2 + (z - x) ^ 2) / 2) := by positivity
  linarith

/-- Добуток двох чисел вигляду `2x² + 2xy + 3y²` має вигляд `X² + 5Y²`. -/
theorem composition (x y u v : ℤ) :
    (2 * x ^ 2 + 2 * x * y + 3 * y ^ 2) * (2 * u ^ 2 + 2 * u * v + 3 * v ^ 2) =
      (2 * x * u + x * v + y * u - 2 * y * v) ^ 2 + 5 * (x * v + y * u + y * v) ^ 2 := by
  ring

end Atlas.Al0907
