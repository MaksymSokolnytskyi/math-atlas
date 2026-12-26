import Mathlib

/-!
# al.08.01 Тензорний добуток векторних просторів (Вінберг, гл. 8 §1, с. 338–346)

* пропозиція 1 / означення 1: добутки базисів — базис — `basis_tmul`; розмірність (3) — `dim_tensor`;
* пропозиція 2 (універсальність (9)) — `prop2`;
* `V* ⊗ W ≃ Hom(V, W)` (5)–(6) — `hom_apply`, `hom_bijective`;
* комутативність (15), асоціативність (16) — `comm_apply`, `assoc_apply`;
* дія `𝒜 ⊗ ℬ` (26), слід (28), визначник (29) — `map_apply`, `trace_map`, `det_kron`;
* задача 1 (єдиність множників розкладного елемента) — `problem1`.
-/

namespace Atlas.Al0801

open TensorProduct Module
open scoped Kronecker

variable {K V W U : Type*} [Field K] [AddCommGroup V] [Module K V] [AddCommGroup W] [Module K W]
  [AddCommGroup U] [Module K U]

/-- Означення 1: `eᵢ ⊗ fⱼ` утворюють базис `V ⊗ W`. -/
theorem basis_tmul {ι κ : Type*} (e : Basis ι K V) (f : Basis κ K W) (i : ι) (j : κ) :
    (e.tensorProduct f) (i, j) = e i ⊗ₜ[K] f j :=
  Basis.tensorProduct_apply e f i j

/-- (3): `dim (V ⊗ W) = dim V · dim W`. -/
theorem dim_tensor : finrank K (V ⊗[K] W) = finrank K V * finrank K W :=
  Module.finrank_tensorProduct

/-- Пропозиція 2: білінійне `φ` єдиним чином пропускається через `⊗`. -/
theorem prop2 (φ : V →ₗ[K] W →ₗ[K] U) :
    ∃! ψ : V ⊗[K] W →ₗ[K] U, ∀ x y, ψ (x ⊗ₜ y) = φ x y :=
  ⟨TensorProduct.lift φ, fun x y => TensorProduct.lift.tmul x y, fun ψ h =>
    TensorProduct.ext' fun x y => by rw [h, TensorProduct.lift.tmul]⟩

/-- (5): `(α ⊗ y)(x) = α(x) y`. -/
theorem hom_apply (α : Dual K V) (y : W) (x : V) :
    dualTensorHom K V W (α ⊗ₜ y) x = α x • y :=
  dualTensorHom_apply α x y

/-- (6): для скінченновимірного `V` відображення `V* ⊗ W → Hom(V, W)` — ізоморфізм. -/
theorem hom_bijective [FiniteDimensional K V] : Function.Bijective (dualTensorHom K V W) :=
  dualTensorHom_bijective

/-- (15). -/
theorem comm_apply (x : V) (y : W) : TensorProduct.comm K V W (x ⊗ₜ y) = y ⊗ₜ x :=
  TensorProduct.comm_tmul K V W x y

/-- (16). -/
theorem assoc_apply (x : U) (y : V) (z : W) :
    TensorProduct.assoc K U V W ((x ⊗ₜ y) ⊗ₜ z) = x ⊗ₜ (y ⊗ₜ z) :=
  TensorProduct.assoc_tmul x y z

/-- (26). -/
theorem map_apply (A : V →ₗ[K] V) (B : W →ₗ[K] W) (x : V) (y : W) :
    TensorProduct.map A B (x ⊗ₜ y) = A x ⊗ₜ B y :=
  TensorProduct.map_tmul A B x y

/-- (28). -/
theorem trace_map [FiniteDimensional K V] [FiniteDimensional K W] (A : V →ₗ[K] V)
    (B : W →ₗ[K] W) :
    LinearMap.trace K (V ⊗[K] W) (TensorProduct.map A B) =
      LinearMap.trace K V A * LinearMap.trace K W B :=
  LinearMap.trace_tensorProduct' A B

/-- Задача 3 (29): `det (A ⊗ B) = (det A)^m (det B)^n`. -/
theorem det_kron {m n : Type*} [Fintype m] [DecidableEq m] [Fintype n] [DecidableEq n]
    (A : Matrix n n K) (B : Matrix m m K) :
    (A ⊗ₖ B).det = A.det ^ Fintype.card m * B.det ^ Fintype.card n :=
  Matrix.det_kronecker A B

/-- Задача 1: якщо `x ⊗ y = x' ⊗ y'`, `x ≠ 0`, `y ≠ 0`, то `x' = c x`, `y' = c⁻¹ y`, `c ≠ 0`. -/
theorem problem1 {x x' : V} {y y' : W} (hx : x ≠ 0) (hy : y ≠ 0)
    (h : x ⊗ₜ[K] y = x' ⊗ₜ[K] y') : ∃ c : K, c ≠ 0 ∧ x' = c • x ∧ y' = c⁻¹ • y := by
  obtain ⟨f, hf⟩ := Module.Projective.exists_dual_eq_one K hx
  obtain ⟨g, hg⟩ := Module.Projective.exists_dual_eq_one K hy
  -- `f ⊗ g`, `f ⊗ id`, `id ⊗ g` застосовуємо до обох частин
  have h1 : f x' * g y' = 1 := by
    have := congrArg (TensorProduct.lift ((LinearMap.mul K K).compl₁₂ f g)) h
    simpa [hf, hg] using this.symm
  have h2 : y = f x' • y' := by
    have := congrArg (TensorProduct.lift ((LinearMap.lsmul K W).comp f)) h
    simpa [hf] using this
  have h3 : x = g y' • x' := by
    have := congrArg (TensorProduct.lift ((LinearMap.lsmul K V).comp g).flip) h
    simpa [hg] using this
  have hc : f x' ≠ 0 := left_ne_zero_of_mul_eq_one h1
  refine ⟨f x', hc, ?_, ?_⟩
  · rw [h3, smul_smul, h1, one_smul]
  · conv_rhs => rw [h2]
    rw [smul_smul, inv_mul_cancel₀ hc, one_smul]

end Atlas.Al0801
