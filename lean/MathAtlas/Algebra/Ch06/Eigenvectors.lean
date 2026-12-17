/-
Вінберг, гл. 6 §2: власні вектори і характеристичний многочлен — теорема 1 (власні значення =
корені), слід і визначник у коефіцієнтах, незалежність від базису, наслідок (над ℂ власний вектор
існує), теорема 3 (незалежність власних векторів), пропозиція 2 для блочних матриць, задача 2
(проектор ⇔ 𝒫² = 𝒫) і приклад 3 (власні вектори повороту над ℂ).
-/
import Mathlib

namespace Atlas.Al0602

open Matrix Polynomial Module

variable {K V : Type*} [Field K] [AddCommGroup V] [Module K V] [FiniteDimensional K V]

/-- Теорема 1: власні значення — це точно корені характеристичного многочлена. -/
theorem thm1 (f : End K V) (μ : K) : f.HasEigenvalue μ ↔ f.charpoly.IsRoot μ :=
  Module.End.hasEigenvalue_iff_isRoot_charpoly f μ

/-- Характеристичний многочлен оператора дорівнює характеристичному многочлену його матриці
в будь-якому базисі — тому він не залежить від базису. -/
theorem charpoly_basis {ι : Type*} [Fintype ι] [DecidableEq ι] (b : Basis ι K V) (f : End K V) :
    (LinearMap.toMatrix b b f).charpoly = f.charpoly :=
  LinearMap.charpoly_toMatrix f b

/-- Коефіцієнт при `t^{n−1}` — це `−tr A`. -/
theorem trace_coeff {n : Type*} [Fintype n] [DecidableEq n] [Nonempty n] (A : Matrix n n K) :
    A.trace = -A.charpoly.coeff (Fintype.card n - 1) :=
  Matrix.trace_eq_neg_charpoly_coeff A

/-- Вільний член: `f(0) = (−1)ⁿ det A`. -/
theorem det_coeff {n : Type*} [Fintype n] [DecidableEq n] (A : Matrix n n K) :
    A.det = (-1) ^ Fintype.card n * A.charpoly.coeff 0 :=
  Matrix.det_eq_sign_charpoly_coeff A

/-- Наслідок теореми 1: оператор у комплексному (ненульовому) просторі має власне значення. -/
theorem exists_eigenvalue_complex {W : Type*} [AddCommGroup W] [Module ℂ W] [FiniteDimensional ℂ W]
    [Nontrivial W] (f : End ℂ W) : ∃ c : ℂ, f.HasEigenvalue c :=
  Module.End.exists_eigenvalue f

omit [FiniteDimensional K V] in
/-- Теорема 3: власні вектори з різними власними значеннями лінійно незалежні. -/
theorem thm3 (f : End K V) (μs : Set K) (xs : μs → V)
    (h : ∀ μ : μs, f.HasEigenvector μ (xs μ)) : LinearIndependent K xs :=
  Module.End.eigenvectors_linearIndependent f μs xs h

/-- Пропозиція 2, (16): для блочно-трикутної матриці `f_A = f_B · f_C`. -/
theorem prop2 {m n : Type*} [Fintype m] [Fintype n] [DecidableEq m] [DecidableEq n]
    (B : Matrix m m K) (D : Matrix m n K) (C : Matrix n n K) :
    (fromBlocks B D 0 C).charpoly = B.charpoly * C.charpoly :=
  Matrix.charpoly_fromBlocks_zero₂₁ B D C

omit [FiniteDimensional K V] in
/-- Задача 2: оператор — проектор (на деякий підпростір) тоді й лише тоді, коли `𝒫² = 𝒫`. -/
theorem task2 (f : V →ₗ[K] V) : (∃ p : Submodule K V, LinearMap.IsProj p f) ↔ IsIdempotentElem f :=
  LinearMap.isProj_iff_isIdempotentElem f

/-- Приклад 3: `e₁ + i e₂` — власний вектор `Π(α)` з власним значенням `cos α − i sin α`. -/
theorem example3 (α : ℝ) :
    !![(Real.cos α : ℂ), -Real.sin α; Real.sin α, Real.cos α] *ᵥ ![1, Complex.I] =
      ((Real.cos α : ℂ) - Real.sin α * Complex.I) • ![1, Complex.I] := by
  ext i
  fin_cases i <;> simp [Matrix.mulVec, dotProduct, Fin.sum_univ_two] <;> ring_nf;
    simp [Complex.I_sq]

end Atlas.Al0602
