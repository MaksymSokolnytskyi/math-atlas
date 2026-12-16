import Mathlib

/-!
Вінберг, «Курс алгебры», гл. 2 §4 — визначники.
Нотатка: vault/algebra/02-linear-algebra/02.04-determinants/al.02.04 Determinants.md

`Matrix.det` у mathlib означений формулою (12) Вінберга: сума за перестановками `σ` знака `sign σ` на
добуток `∏ i, A (σ i) i` (по стовпцях — що те саме за теоремою 3).
-/

set_option linter.unusedSectionVars false

namespace Atlas.Al0204

open Matrix

variable {K : Type*} [Field K] {n : Type*} [Fintype n] [DecidableEq n]

/-- Приклад 1: визначник матриці повороту дорівнює 1. -/
theorem example1 (α : ℝ) : !![Real.cos α, -Real.sin α; Real.sin α, Real.cos α].det = 1 := by
  rw [det_fin_two_of]
  nlinarith [Real.cos_sq_add_sin_sq α]

/-- Приклад 2: `det (1 2 3; 4 5 6; 7 8 9) = 0`. -/
theorem example2 : (!![1, 2, 3; 4, 5, 6; 7, 8, 9] : Matrix (Fin 3) (Fin 3) ℤ).det = 0 := by
  rw [det_fin_three]
  rfl

/-- Пропозиція 1: транспозиція — непарна перестановка. -/
theorem transposition_odd {α : Type*} [Fintype α] [DecidableEq α] {x y : α} (h : x ≠ y) :
    Equiv.Perm.sign (Equiv.swap x y) = -1 :=
  Equiv.Perm.sign_swap h

/-- Теорема 1, 1): лінійність за рядком. -/
theorem det_row_add (A : Matrix n n K) (i : n) (u v : n → K) :
    (A.updateRow i (u + v)).det = (A.updateRow i u).det + (A.updateRow i v).det :=
  det_updateRow_add A i u v

/-- Кососиметричність у формі «два однакові рядки ⇒ det = 0» (зауваження 1). -/
theorem det_equal_rows (A : Matrix n n K) {i j : n} (hij : i ≠ j) (h : A i = A j) : A.det = 0 :=
  det_zero_of_row_eq hij h

/-- Пропозиція 2: перетворення типу 1 не змінює визначника. -/
theorem det_row_op (A : Matrix n n K) {i j : n} (hij : i ≠ j) (c : K) :
    (A.updateRow i (A i + c • A j)).det = A.det :=
  det_updateRow_add_smul_self A hij c

/-- Теорема 2: матриця невироджена (оборотна) ⇔ `det ≠ 0`. -/
theorem nondegenerate_iff_det (A : Matrix n n K) : IsUnit A ↔ A.det ≠ 0 := by
  rw [isUnit_iff_isUnit_det, isUnit_iff_ne_zero]

/-- Теорема 3: `det Aᵀ = det A`. -/
theorem det_transpose' (A : Matrix n n K) : Aᵀ.det = A.det :=
  det_transpose A

/-- Теорема 4 (кут нулів). -/
theorem det_block {m : Type*} [Fintype m] [DecidableEq m] (B : Matrix m m K) (D : Matrix m n K)
    (C : Matrix n n K) : (fromBlocks B D 0 C).det = B.det * C.det :=
  det_fromBlocks_zero₂₁ B D C

/-- Приклад 5: визначник Вандермонда (13). -/
theorem vandermonde {k : ℕ} (x : Fin k → K) :
    (Matrix.vandermonde x).det = ∏ i, ∏ j ∈ Finset.Ioi i, (x j - x i) :=
  det_vandermonde x

/-- Теорема 5: розкладання за рядком. -/
theorem laplace {k : ℕ} (A : Matrix (Fin k.succ) (Fin k.succ) K) (i : Fin k.succ) :
    A.det = ∑ j, (-1) ^ (i.val + j.val) * A i j * (A.submatrix i.succAbove j.succAbove).det :=
  det_succ_row A i

/-- Теорема 6: `det AB = det A · det B`. -/
theorem det_mul' (A B : Matrix n n K) : (A * B).det = A.det * B.det :=
  det_mul A B

end Atlas.Al0204
