import Mathlib

/-!
# al.08.04 Алгебра Грассмана (Вінберг, гл. 8 §4, с. 360–371)

* `x ∧ x = 0`, `x ∧ y = −y ∧ x` (`wedge_self`, `wedge_swap`); розмірність `Λᵖ` (`dim_power`);
* теорема 1 1), у простий бік: залежні вектори дають нуль (`wedge_eq_zero`);
* співвідношення Плюккера (69) при `n = 4`, `p = 2` в обидва боки (`plucker`, `plucker_converse`);
* теорема 3 при `n = 4`: `det A = (pf A)²` (`det_eq_pf_sq`);
* (62) у координатах (`trace_wedge_square`).
-/

namespace Atlas.Al0804

variable {K V : Type*} [Field K] [AddCommGroup V] [Module K V]

open ExteriorAlgebra

/-- `x ∧ x = 0`. -/
theorem wedge_self (x : V) : ι K x * ι K x = 0 := ι_sq_zero x

/-- `x ∧ y = −y ∧ x`. -/
theorem wedge_swap (x y : V) : ι K x * ι K y = -(ι K y * ι K x) :=
  eq_neg_of_add_eq_zero_left (ι_add_mul_swap x y)

/-- `dim Λᵖ(V) = C(n, p)`. -/
theorem dim_power (p : ℕ) [Module.Finite K V] :
    Module.finrank K (⋀[K]^p V) = (Module.finrank K V).choose p :=
  exteriorPower.finrank_eq K V p

/-- Теорема 1 1): якщо `a₁, …, a_p` лінійно залежні, то `a₁ ∧ … ∧ a_p = 0`. -/
theorem wedge_eq_zero {p : ℕ} (a : Fin p → V) (h : ¬LinearIndependent K a) :
    ιMulti K p a = 0 :=
  AlternatingMap.map_linearDependent _ a h

/-- (69): мінори матриці `2 × 4` задовольняють співвідношення Плюккера. -/
theorem plucker {R : Type*} [CommRing R] (a b : Fin 4 → R) :
    (a 0 * b 1 - a 1 * b 0) * (a 2 * b 3 - a 3 * b 2) +
      (a 1 * b 2 - a 2 * b 1) * (a 0 * b 3 - a 3 * b 0) +
      (a 2 * b 0 - a 0 * b 2) * (a 1 * b 3 - a 3 * b 1) = 0 := by
  ring

/-- Теорема 2 при `n = 4`, `p = 2`: числа з (69) і `μ₁₂ ≠ 0` — мінори деякої матриці. -/
theorem plucker_converse (m12 m13 m14 m23 m24 m34 : K) (h0 : m12 ≠ 0)
    (h : m12 * m34 - m13 * m24 + m14 * m23 = 0) :
    ∃ a b : Fin 4 → K, a 0 * b 1 - a 1 * b 0 = m12 ∧ a 0 * b 2 - a 2 * b 0 = m13 ∧
      a 0 * b 3 - a 3 * b 0 = m14 ∧ a 1 * b 2 - a 2 * b 1 = m23 ∧
      a 1 * b 3 - a 3 * b 1 = m24 ∧ a 2 * b 3 - a 3 * b 2 = m34 := by
  refine ⟨![m12, 0, -m23, -m24], ![0, 1, m13 / m12, m14 / m12], ?_, ?_, ?_, ?_, ?_, ?_⟩
  · simp
  · simp; field_simp
  · simp; field_simp
  · simp
  · simp
  · simp
    field_simp
    linear_combination -h

/-- Теорема 3 2) при `n = 4`: `det A = (a₁₂a₃₄ − a₁₃a₂₄ + a₁₄a₂₃)²`. -/
theorem det_eq_pf_sq {R : Type*} [CommRing R] (a b c d e f : R) :
    (!![0, a, b, c; -a, 0, d, e; -b, -d, 0, f; -c, -e, -f, 0] : Matrix (Fin 4) (Fin 4) R).det =
      (a * f - b * e + c * d) ^ 2 := by
  simp [Matrix.det_succ_row_zero, Fin.sum_univ_succ, Fin.succAbove]
  ring

/-- (62): `Σᵢⱼ (aᵢᵢaⱼⱼ − aᵢⱼaⱼᵢ) = (tr A)² − tr A²`; ліворуч — подвоєний слід `Λ²A`. -/
theorem trace_wedge_square {n : Type*} [Fintype n] (A : Matrix n n K) :
    ∑ i, ∑ j, (A i i * A j j - A i j * A j i) = A.trace ^ 2 - (A * A).trace := by
  simp only [Finset.sum_sub_distrib, Matrix.trace, Matrix.diag, Matrix.mul_apply, sq,
    Finset.sum_mul_sum]

end Atlas.Al0804
