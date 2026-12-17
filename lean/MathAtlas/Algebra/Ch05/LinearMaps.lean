import Mathlib

/-!
# Вінберг, гл. 5 §2 — лінійні відображення

* відображення визначається образами базисних векторів: `ext_basis`, `exists_of_basis`;
* ядро й ін'єктивність: `injective_iff_ker`;
* теорема 1 (`dim Im φ = rk A`): `rank_toLin`; теорема 2: `rank_nullity`;
* добуток відображень ↔ добуток матриць: `toMatrix_comp`; приклад 9: `rotation_mul`;
* обернене до бієктивного лінійне: `inverse_linear`;
* задача 2: `rank_mul_le_left'`, `rank_mul_le_right'`, `rank_mul_invertible`.
-/

namespace Atlas.Al0502

open Module LinearMap Matrix

variable {K V U W : Type*} [Field K] [AddCommGroup V] [Module K V] [AddCommGroup U] [Module K U]
  [AddCommGroup W] [Module K W]

/-- Лінійне відображення однозначно визначається образами базисних векторів. -/
theorem ext_basis {ι : Type*} (b : Basis ι K V) {φ ψ : V →ₗ[K] U} (h : ∀ i, φ (b i) = ψ (b i)) :
    φ = ψ :=
  b.ext h

/-- … і образи базисних векторів можна задати довільно. -/
theorem exists_of_basis {ι : Type*} (b : Basis ι K V) (u : ι → U) :
    ∃ φ : V →ₗ[K] U, ∀ i, φ (b i) = u i :=
  ⟨b.constr K u, fun i => b.constr_basis K u i⟩

/-- `φ` ін'єктивне ⇔ `Ker φ = 0`. -/
theorem injective_iff_ker (φ : V →ₗ[K] U) : Function.Injective φ ↔ ker φ = ⊥ :=
  (ker_eq_bot).symm

/-- Теорема 2: `dim Im φ + dim Ker φ = dim V`. -/
theorem rank_nullity [FiniteDimensional K V] (φ : V →ₗ[K] U) :
    finrank K (range φ) + finrank K (ker φ) = finrank K V :=
  φ.finrank_range_add_finrank_ker

/-- Теорема 1: якщо `φ` має матрицю `A` у базисах `v₂` простору `V` і `v₁` простору `U`,
то `dim Im φ = rk A`. -/
theorem rank_toLin {m n : Type*} [Fintype m] [Fintype n] [DecidableEq n] (A : Matrix m n K)
    (v₁ : Basis m K U) (v₂ : Basis n K V) :
    finrank K (range (Matrix.toLin v₂ v₁ A)) = A.rank :=
  (A.rank_eq_finrank_range_toLin v₁ v₂).symm

/-- Матриця добутку відображень — добуток матриць. -/
theorem toMatrix_comp {ι₁ ι₂ ι₃ : Type*} [Fintype ι₁] [Fintype ι₂] [Fintype ι₃] [DecidableEq ι₁]
    [DecidableEq ι₂] (b₁ : Basis ι₁ K W) (b₂ : Basis ι₂ K V) (b₃ : Basis ι₃ K U)
    (φ : V →ₗ[K] U) (ψ : W →ₗ[K] V) :
    LinearMap.toMatrix b₁ b₃ (φ ∘ₗ ψ) = LinearMap.toMatrix b₂ b₃ φ * LinearMap.toMatrix b₁ b₂ ψ :=
  LinearMap.toMatrix_comp b₁ b₂ b₃ φ ψ

/-- Матриця повороту (4). -/
noncomputable def rot (α : ℝ) : Matrix (Fin 2) (Fin 2) ℝ :=
  !![Real.cos α, -Real.sin α; Real.sin α, Real.cos α]

/-- Приклад 9: добуток поворотів на `α` і `β` — поворот на `α + β`; звідси формули додавання. -/
theorem rotation_mul (α β : ℝ) : rot α * rot β = rot (α + β) := by
  ext i j
  fin_cases i <;> fin_cases j <;>
    simp [rot, Matrix.mul_apply, Fin.sum_univ_two, Real.cos_add, Real.sin_add] <;> ring

/-- Обернене до бієктивного лінійного відображення лінійне. -/
theorem inverse_linear (φ : V →ₗ[K] U) (hφ : Function.Bijective φ) :
    ∃ ψ : U →ₗ[K] V, (∀ v, ψ (φ v) = v) ∧ ∀ u, φ (ψ u) = u :=
  let e := LinearEquiv.ofBijective φ hφ
  ⟨e.symm.toLinearMap, fun v => e.symm_apply_apply v, fun u => e.apply_symm_apply u⟩

/-- Задача 2: `rk AB ≤ rk A`. -/
theorem rank_mul_le_left' {l m n : Type*} [Fintype m] [Fintype n] [DecidableEq n] [DecidableEq m]
    (A : Matrix l m K) (B : Matrix m n K) : (A * B).rank ≤ A.rank :=
  Matrix.rank_mul_le_left A B

/-- Задача 2: `rk AB ≤ rk B`. -/
theorem rank_mul_le_right' {l m n : Type*} [Fintype l] [Fintype m] [Fintype n] [DecidableEq n]
    [DecidableEq m] (A : Matrix l m K) (B : Matrix m n K) : (A * B).rank ≤ B.rank :=
  Matrix.rank_mul_le_right A B

/-- Задача 2: множення на невироджену матрицю не змінює ранг. -/
theorem rank_mul_invertible {m n : Type*} [Fintype m] [Fintype n] [DecidableEq m] [DecidableEq n]
    (A : Matrix m m K) (B : Matrix m n K) (hA : IsUnit A.det) : (A * B).rank = B.rank :=
  Matrix.rank_mul_eq_right_of_isUnit_det A B hA

end Atlas.Al0502
