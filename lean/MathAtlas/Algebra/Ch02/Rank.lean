import Mathlib

/-!
Вінберг, «Курс алгебры», гл. 2 §3 — ранг матриці.
Нотатка: vault/algebra/02-linear-algebra/02.03-rank/al.02.03 Rank of a matrix.md

У mathlib `Matrix.rank A` — розмірність образу `A.mulVecLin`, тобто ранг системи **стовпців**;
теорема 4 Вінберга (`rank_transpose`) каже, що це те саме, що ранг рядків.
-/

set_option linter.unusedSectionVars false

namespace Atlas.Al0203

open Matrix Module

variable {K : Type*} [Field K]

/-- Теорема 3: розмірність простору розв'язків однорідної системи — `n − rk A`. -/
theorem rank_nullity {m n : ℕ} (A : Matrix (Fin m) (Fin n) K) :
    A.rank + finrank K (LinearMap.ker A.mulVecLin) = n := by
  have := LinearMap.finrank_range_add_finrank_ker A.mulVecLin
  rw [Module.finrank_fin_fun] at this
  rwa [finrank_range_mulVecLin] at this

/-- Теорема 4: ранг рядків дорівнює рангу стовпців. -/
theorem rank_transpose' {m n : Type*} [Fintype m] [Fintype n] (A : Matrix m n K) :
    Aᵀ.rank = A.rank :=
  rank_transpose A

/-- Теорема 5: ранг добутку не перевищує рангу кожного множника. -/
theorem rank_mul_le {l m n : Type*} [Fintype m] [Fintype n] (A : Matrix l m K) (B : Matrix m n K) :
    (A * B).rank ≤ min A.rank B.rank :=
  le_min (rank_mul_le_left A B) (rank_mul_le_right A B)

/-- Теорема 7, «⇒»: оборотна матриця невироджена. -/
theorem rank_of_invertible {n : ℕ} (A : Matrix (Fin n) (Fin n) K) (h : IsUnit A) : A.rank = n := by
  simpa using rank_of_isUnit A h

/-- Теорема 7, «⇐»: невироджена матриця оборотна. -/
theorem invertible_of_rank {n : ℕ} (A : Matrix (Fin n) (Fin n) K) (h : A.rank = n) : IsUnit A := by
  rw [isUnit_iff_isUnit_det, isUnit_iff_ne_zero]
  intro hdet
  obtain ⟨v, hv0, hv⟩ := exists_mulVec_eq_zero_iff.mpr hdet
  have hrn := rank_nullity A
  have hker : 0 < finrank K (LinearMap.ker A.mulVecLin) :=
    Module.finrank_pos_iff_exists_ne_zero.mpr ⟨⟨v, by simpa using hv⟩, by simpa using hv0⟩
  omega

/-- Приклад 1: `(1 2; 3 5)⁻¹ = (−5 2; 3 −1)`. -/
theorem example1 : (!![1, 2; 3, 5] : Matrix (Fin 2) (Fin 2) ℚ)⁻¹ = !![-5, 2; 3, -1] := by
  apply inv_eq_left_inv
  ext i j
  fin_cases i <;> fin_cases j <;> simp [Matrix.mul_apply, Fin.sum_univ_two] <;> norm_num

/-- Контрприклад на умову «поле»: над `ℤ` матриця `(2)` має повний ранг, але не оборотна. -/
theorem not_invertible_over_Z : ¬ IsUnit (!![2] : Matrix (Fin 1) (Fin 1) ℤ) := by
  rw [isUnit_iff_isUnit_det]
  simp [Int.isUnit_iff]

end Atlas.Al0203
