import Mathlib

/-!
# al.09.05 Алгебраїчні розширення (Вінберг, гл. 9 §5, с. 407–420)

* теореми 2–3: `finite_algebraic`, `tower`; теорема 7: `field_card`, `pow_card`;
* теореми 8–12: `integral_add`, `integral_mul`, `closure_idem`, `closure_finite`;
* приклад 3 (`cubic_roots`), ненормальність `ℤ[√−3]` (`omega_integral`);
* задачі нотатки: `trisection`, `norm_golden`.
-/

namespace Atlas.Al0905

section Fields

variable (K L M : Type*) [Field K] [Field L] [Field M] [Algebra K L] [Algebra L M] [Algebra K M]
  [IsScalarTower K L M]

theorem finite_algebraic [FiniteDimensional K L] : Algebra.IsAlgebraic K L :=
  Algebra.IsAlgebraic.of_finite K L

theorem tower : Module.finrank K L * Module.finrank L M = Module.finrank K M :=
  Module.finrank_mul_finrank K L M

theorem field_card (p n : ℕ) [Fact p.Prime] (h : n ≠ 0) : Nat.card (GaloisField p n) = p ^ n :=
  GaloisField.card p n h

theorem pow_card [Fintype K] (a : K) : a ^ Fintype.card K = a :=
  FiniteField.pow_card a

end Fields

section Rings

variable {A B : Type*} [CommRing A] [CommRing B] [Algebra A B]

theorem integral_add {u v : B} (hu : IsIntegral A u) (hv : IsIntegral A v) :
    IsIntegral A (u + v) :=
  hu.add hv

theorem integral_mul {u v : B} (hu : IsIntegral A u) (hv : IsIntegral A v) :
    IsIntegral A (u * v) :=
  hu.mul hv

theorem closure_idem : integralClosure (integralClosure A B) B = ⊥ :=
  integralClosure_idem

/-- Теорема 12. -/
theorem closure_finite (A K L : Type*) [CommRing A] [IsDomain A] [IsIntegrallyClosed A]
    [IsNoetherianRing A] [Field K] [Algebra A K] [IsFractionRing A K] [CharZero K] [Field L]
    [Algebra K L] [Algebra A L] [IsScalarTower A K L] [FiniteDimensional K L] :
    Module.Finite A (integralClosure A L) :=
  IsIntegralClosure.finite A K L (integralClosure A L)

end Rings

/-- Якщо `α` — корінь `x³ − 3x + 1`, то й `α² − 2` — корінь. -/
theorem cubic_roots {R : Type*} [CommRing R] {a : R} (h : a ^ 3 - 3 * a + 1 = 0) :
    (a ^ 2 - 2) ^ 3 - 3 * (a ^ 2 - 2) + 1 = 0 := by
  linear_combination (a ^ 3 - 3 * a - 1) * h

/-- `ω = (1 + s)/2`, `s² = −3`: ціле рівняння `ω² − ω + 1 = 0`. -/
theorem omega_integral {s : ℂ} (h : s ^ 2 = -3) : ((1 + s) / 2) ^ 2 - (1 + s) / 2 + 1 = 0 := by
  linear_combination h / 4

theorem trisection : 8 * Real.cos (Real.pi / 9) ^ 3 - 6 * Real.cos (Real.pi / 9) - 1 = 0 := by
  have h := Real.cos_three_mul (Real.pi / 9)
  rw [show 3 * (Real.pi / 9) = Real.pi / 3 by ring, Real.cos_pi_div_three] at h
  linear_combination -2 * h

/-- Норма `a + bφ` дорівнює `a² + ab − b²`; `φ′ = 1 − φ`. -/
theorem norm_golden {R : Type*} [CommRing R] {x : R} (a b : R) (h : x ^ 2 = x + 1) :
    (a + b * x) * (a + b * (1 - x)) = a ^ 2 + a * b - b ^ 2 := by
  linear_combination -b ^ 2 * h

end Atlas.Al0905
