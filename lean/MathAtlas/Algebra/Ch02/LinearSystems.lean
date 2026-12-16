import Mathlib

/-!
Вінберг, «Курс алгебры», гл. 2 §1 — системи лінійних рівнянь.
Нотатка: vault/algebra/02-linear-algebra/02.01-linear-systems/al.02.01 Systems of linear equations.md

Система `AX = B` — `A *ᵥ x = b` для `A : Matrix (Fin m) (Fin n) K`. Елементарна матриця першого типу
`E + cE_ij` — `1 + c • Matrix.single i j 1`.
-/

set_option linter.unusedSectionVars false

namespace Atlas.Al0201

open Matrix

variable {K : Type*} [Field K]

/-- Теорема 2: однорідна система, в якій рівнянь менше, ніж невідомих, має ненульовий розв'язок. -/
theorem homogeneous_nontrivial {m n : ℕ} (h : m < n) (A : Matrix (Fin m) (Fin n) K) :
    ∃ v : Fin n → K, v ≠ 0 ∧ A *ᵥ v = 0 := by
  by_contra hc
  push Not at hc
  have hinj : Function.Injective A.mulVecLin := by
    rw [injective_iff_map_eq_zero]
    intro v hv
    by_contra hv0
    exact hc v hv0 (by simpa using hv)
  have := LinearMap.finrank_le_finrank_of_injective hinj
  simp at this
  omega

/-- Теорема 3, 1): розв'язки однорідної системи замкнені відносно додавання й множення на число. -/
theorem homogeneous_add {m n : Type*} [Fintype n] (A : Matrix m n K) {u v : n → K}
    (hu : A *ᵥ u = 0) (hv : A *ᵥ v = 0) : A *ᵥ (u + v) = 0 := by
  simp [mulVec_add, hu, hv]

theorem homogeneous_smul {m n : Type*} [Fintype n] (A : Matrix m n K) (c : K) {u : n → K}
    (hu : A *ᵥ u = 0) : A *ᵥ (c • u) = 0 := by
  simp [mulVec_smul, hu]

/-- Теорема 3, 2): якщо `u` — розв'язок `AX = B`, то `v` — розв'язок тоді й лише тоді, коли
`v − u` — розв'язок однорідної системи. -/
theorem solutions_affine {m n : Type*} [Fintype n] (A : Matrix m n K) {b : m → K} {u v : n → K}
    (hu : A *ᵥ u = b) : A *ᵥ v = b ↔ A *ᵥ (v - u) = 0 := by
  rw [mulVec_sub, hu, sub_eq_zero]

/-- Обернена до `E + cE_ij` (i ≠ j) — `E − cE_ij`. -/
theorem elementary_inv {n : Type*} [Fintype n] [DecidableEq n] {i j : n} (hij : i ≠ j) (c : K) :
    (1 + c • single i j (1 : K)) * (1 - c • single i j 1) = 1 := by
  have h0 : single i j (1 : K) * single i j 1 = 0 := single_mul_single_of_ne 1 i j i hij.symm 1
  simp only [add_mul, mul_sub, one_mul, mul_one, smul_mul_smul_comm, h0, smul_zero]
  abel

/-- Приклад 2: загальний розв'язок `x₁ = x₃ + 8, x₂ = −x₃ − 3, x₄ = −5` справді розв'язує систему. -/
theorem example2 (t : ℚ) :
    !![1, 2, 1, 0; 1, 3, 2, -1; 2, 1, -1, 3; 2, 0, -2, 3] *ᵥ ![t + 8, -t - 3, t, -5] =
      ![2, 4, -2, 1] := by
  ext i
  fin_cases i <;> simp [mulVec, dotProduct, Fin.sum_univ_four] <;> ring

/-- Задача 2 («Lights Out» 3×3 над 𝔽₂): натиснути кути й центр — увімкнути все поле. -/
theorem lights_out_3x3 :
    (!![1, 1, 0, 1, 0, 0, 0, 0, 0;
        1, 1, 1, 0, 1, 0, 0, 0, 0;
        0, 1, 1, 0, 0, 1, 0, 0, 0;
        1, 0, 0, 1, 1, 0, 1, 0, 0;
        0, 1, 0, 1, 1, 1, 0, 1, 0;
        0, 0, 1, 0, 1, 1, 0, 0, 1;
        0, 0, 0, 1, 0, 0, 1, 1, 0;
        0, 0, 0, 0, 1, 0, 1, 1, 1;
        0, 0, 0, 0, 0, 1, 0, 1, 1] : Matrix (Fin 9) (Fin 9) (ZMod 2)) *ᵥ
      ![1, 0, 1, 0, 1, 0, 1, 0, 1] = fun _ => 1 := by
  decide

end Atlas.Al0201
