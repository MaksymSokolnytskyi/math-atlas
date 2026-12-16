import Mathlib

/-!
Вінберг, «Курс алгебры», гл. 1 §8 — алгебра матриць.
Нотатка: vault/algebra/01-structures/01.08-matrix-algebra/al.01.08 The matrix algebra.md

`Matrix m n K` — матриці `m × n`; `Lₙ(K)` Вінберга — `Matrix (Fin n) (Fin n) K`; матрична одиниця
`E_ij` — `Matrix.single i j 1`; транспонування — `Aᵀ`.
-/

set_option linter.unusedSectionVars false

namespace Atlas.Al0108

open Matrix

/-- Приклад 1. -/
theorem example1 : !![(1 : ℤ), 0, 2; 0, -1, 3] * !![2, -1; 0, 5; 1, 1] = !![4, 1; 3, -2] := by
  decide

/-- Приклад 2: добуток матриць поворотів — поворот на суму кутів. -/
theorem rotation_mul (a b : ℝ) :
    !![Real.cos a, -Real.sin a; Real.sin a, Real.cos a] *
        !![Real.cos b, -Real.sin b; Real.sin b, Real.cos b] =
      !![Real.cos (a + b), -Real.sin (a + b); Real.sin (a + b), Real.cos (a + b)] := by
  ext i j
  fin_cases i <;> fin_cases j <;>
    simp [Matrix.mul_apply, Fin.sum_univ_two, Real.cos_add, Real.sin_add] <;> ring

variable {K : Type*} [Field K] {l m n o : Type*} [Fintype m] [Fintype n]

/-- (9): асоціативність множення матриць. -/
theorem mul_assoc' (A : Matrix l m K) (B : Matrix m n K) (C : Matrix n o K) :
    A * B * C = A * (B * C) :=
  Matrix.mul_assoc A B C

/-- (11): дистрибутивність. -/
theorem mul_add' (A : Matrix l m K) (B C : Matrix m n K) : A * (B + C) = A * B + A * C :=
  Matrix.mul_add A B C

/-- (12): `(λA)B = A(λB) = λ(AB)`. -/
theorem smul_mul' (c : K) (A : Matrix l m K) (B : Matrix m n K) :
    (c • A) * B = c • (A * B) ∧ A * (c • B) = c • (A * B) :=
  ⟨Matrix.smul_mul c A B, Matrix.mul_smul A c B⟩

/-- (10): `AE = A`, `EA = A`. -/
theorem mul_one' [DecidableEq n] (A : Matrix m n K) : A * (1 : Matrix n n K) = A := Matrix.mul_one A

/-- Транспонування: `(AB)ᵀ = BᵀAᵀ`. -/
theorem transpose_mul' (A : Matrix l m K) (B : Matrix m n K) : (A * B)ᵀ = Bᵀ * Aᵀ :=
  Matrix.transpose_mul A B

/-- «Негативна» властивість 1): `L₂` не комутативна. -/
theorem not_comm : (!![(1 : ℤ), 0; 0, 0] * !![0, 1; 0, 0]) ≠ (!![0, 1; 0, 0] * !![1, 0; 0, 0]) := by
  decide

/-- Властивість 2): є ненульові матриці з нульовим квадратом. -/
theorem nilpotent : (!![(0 : ℤ), 1; 0, 0]) ^ 2 = 0 := by decide

/-- Задача 1: таблиця множення матричних одиниць, `E_ij E_jk = E_ik`. -/
theorem units_mul_same [DecidableEq l] [DecidableEq m] [DecidableEq n] (i : l) (j : m) (k : n) :
    single i j (1 : K) * single j k (1 : K) = single i k (1 : K) := by
  simp [Matrix.single_mul_single_same]

/-- Задача 2: матриця, що комутує з усіма матричними одиницями, скалярна. -/
theorem scalar_of_commute [DecidableEq n] {M : Matrix n n K}
    (h : Pairwise fun i j => Commute (single i j 1) M) : M ∈ Set.range (scalar n) :=
  Matrix.mem_range_scalar_of_commute_single h

end Atlas.Al0108
