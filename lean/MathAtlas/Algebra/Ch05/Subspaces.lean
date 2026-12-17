import Mathlib

/-!
# Вінберг, гл. 5 §1 — підпростори

* означення 2 і наслідок теореми 1 (формула Грассмана): `grassmann`;
* узгоджений базис з одним підпростором ⇔ існування доповнення: `exists_complement`,
  `dim_direct_sum`;
* два підпростори незалежні ⇔ перетин нульовий (означення 3): `indep_pair_iff`;
* приклад 1 (char K ≠ 2): `sym_add_skew`; приклад 2: `even_add_odd`;
* приклад 4 (градуювання многочленів): `homogeneous_mul`; задача 3: `unit_mul_unit`.
-/

namespace Atlas.Al0501

open Module

variable {K V : Type*} [Field K] [AddCommGroup V] [Module K V]

/-- Наслідок теореми 1: dim(U + W) + dim(U ∩ W) = dim U + dim W. -/
theorem grassmann (U W : Submodule K V) [FiniteDimensional K U] [FiniteDimensional K W] :
    finrank K ↥(U ⊔ W) + finrank K ↥(U ⊓ W) = finrank K U + finrank K W :=
  Submodule.finrank_sup_add_finrank_inf_eq U W

/-- Узгоджений базис з U існує: у U є доповнення W, V = U ⊕ W. -/
theorem exists_complement (U : Submodule K V) : ∃ W : Submodule K V, IsCompl U W :=
  U.exists_isCompl

/-- dim(U ⊕ W) = dim U + dim W. -/
theorem dim_direct_sum [FiniteDimensional K V] {U W : Submodule K V} (h : IsCompl U W) :
    finrank K U + finrank K W = finrank K V :=
  Submodule.finrank_add_eq_of_isCompl h

/-- Означення 3 для двох підпросторів: незалежність ⇔ U ∩ W = 0. -/
theorem indep_pair_iff (U W : Submodule K V) :
    iSupIndep (fun b : Bool => if b then U else W) ↔ Disjoint U W := by
  rw [iSupIndep_pair (i := true) (j := false) (by decide) (by decide)]
  simp

/-- Приклад 1: при char K ≠ 2 кожна матриця — сума симетричної і кососиметричної. -/
theorem sym_add_skew {n : Type*} [Fintype n] [Invertible (2 : K)] (A : Matrix n n K) :
    ∃ S T : Matrix n n K, S.transpose = S ∧ T.transpose = -T ∧ A = S + T := by
  refine ⟨⅟(2 : K) • (A + A.transpose), ⅟(2 : K) • (A - A.transpose), ?_, ?_, ?_⟩
  · rw [Matrix.transpose_smul, Matrix.transpose_add, Matrix.transpose_transpose, add_comm]
  · rw [Matrix.transpose_smul, Matrix.transpose_sub, Matrix.transpose_transpose, ← smul_neg,
      neg_sub]
  · rw [← smul_add, add_add_sub_cancel, ← two_smul K A, smul_smul, invOf_mul_self, one_smul]

/-- Приклад 2: кожна функція ℝ → ℝ — сума парної і непарної. -/
theorem even_add_odd (f : ℝ → ℝ) :
    ∃ g h : ℝ → ℝ, (∀ x, g (-x) = g x) ∧ (∀ x, h (-x) = -h x) ∧ f = g + h := by
  refine ⟨fun x => (f x + f (-x)) / 2, fun x => (f x - f (-x)) / 2, ?_, ?_, ?_⟩
  · intro x; simp [add_comm]
  · intro x; simp only [neg_neg]; ring
  · funext x; simp only [Pi.add_apply]; ring

/-- Приклад 4: A_d A_e ⊂ A_(d+e) для однорідних многочленів. -/
theorem homogeneous_mul {σ R : Type*} [CommSemiring R] {φ ψ : MvPolynomial σ R} {m n : ℕ}
    (hφ : φ.IsHomogeneous m) (hψ : ψ.IsHomogeneous n) : (φ * ψ).IsHomogeneous (m + n) :=
  hφ.mul hψ

/-- Задача 3: E_ij E_jk = E_ik — степені j − i і k − j додаються. -/
theorem unit_mul_unit {n : Type*} [Fintype n] [DecidableEq n] (i j k : n) :
    Matrix.single i j (1 : K) * Matrix.single j k 1 = Matrix.single i k 1 := by
  rw [Matrix.single_mul_single_same, one_mul]

end Atlas.Al0501
