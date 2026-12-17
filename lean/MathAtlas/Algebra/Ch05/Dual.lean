import Mathlib

/-!
# Вінберг, гл. 5 §3 — спряжений простір

* формула (5): форма визначається коефіцієнтами в базисі: `form_eq_sum_coeffs`;
* спряжений базис `εᵢ(eⱼ) = δᵢⱼ`: `dual_basis_kronecker`; формула (6): `expand_by_dual`;
* `dim V* = dim V`: `finrank_dual`;
* теорема 1 (`V ≅ V**` природно): `double_dual`, `double_dual_apply`;
* теорема 2 (`dim U⁰ = dim V − dim U`): `finrank_annihilator`;
* теорема 3 (`(U⁰)⁰ = U`): `annihilator_annihilator`;
* задача 2 (Лагранж): `lagrange_kronecker`.
-/

namespace Atlas.Al0503

open Module

variable {K V : Type*} [Field K] [AddCommGroup V] [Module K V]

/-- Формула (5): `α = Σ α(eᵢ) εᵢ` — лінійна функція визначається коефіцієнтами `α(eᵢ)`. -/
theorem form_eq_sum_coeffs {ι : Type*} [Fintype ι] (b : Basis ι K V) (α : Dual K V) :
    ∑ i, α (b i) • b.coord i = α :=
  b.sum_dual_apply_smul_coord α

/-- Спряжений базис: `εᵢ(eⱼ) = δᵢⱼ`. -/
theorem dual_basis_kronecker {ι : Type*} [DecidableEq ι] [Finite ι] (b : Basis ι K V) (i j : ι) :
    b.dualBasis i (b j) = if j = i then 1 else 0 :=
  b.dualBasis_apply_self i j

/-- Формула (6): `x = Σ εᵢ(x) eᵢ`. -/
theorem expand_by_dual {ι : Type*} [DecidableEq ι] [Fintype ι] (b : Basis ι K V) (x : V) :
    ∑ i, b.dualBasis i x • b i = x := by
  simp

/-- `dim V* = dim V` для скінченновимірного `V`. -/
theorem finrank_dual [FiniteDimensional K V] : finrank K (Dual K V) = finrank K V :=
  Subspace.dual_finrank_eq

/-- Теорема 1: природний ізоморфізм `V → V**`, `x ↦ (α ↦ α(x))`. -/
noncomputable def double_dual [FiniteDimensional K V] : V ≃ₗ[K] Dual K (Dual K V) :=
  Module.evalEquiv K V

theorem double_dual_apply [FiniteDimensional K V] (x : V) (α : Dual K V) :
    double_dual x α = α x :=
  rfl

/-- Теорема 2: `dim U + dim U⁰ = dim V`. -/
theorem finrank_annihilator [FiniteDimensional K V] (U : Subspace K V) :
    finrank K U + finrank K U.dualAnnihilator = finrank K V :=
  Subspace.finrank_add_finrank_dualAnnihilator_eq U

/-- Теорема 3: `(U⁰)⁰ = U` (другий анулятор береться в `V`). -/
theorem annihilator_annihilator (U : Subspace K V) :
    U.dualAnnihilator.dualCoannihilator = U :=
  Subspace.dualAnnihilator_dualCoannihilator_eq

/-- Задача 2: многочлени Лагранжа — спряжений базис до значень у вузлах: `Lⱼ(xᵢ) = δᵢⱼ`. -/
theorem lagrange_kronecker {ι : Type*} [DecidableEq ι] {s : Finset ι} {v : ι → K}
    (hvs : Set.InjOn v s) {i j : ι} (hi : i ∈ s) (hj : j ∈ s) :
    (Lagrange.basis s v j).eval (v i) = if i = j then 1 else 0 := by
  split_ifs with h
  · subst h; exact Lagrange.eval_basis_self hvs hi
  · exact Lagrange.eval_basis_of_ne (Ne.symm h) hi

end Atlas.Al0503
