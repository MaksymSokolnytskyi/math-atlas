import Mathlib

/-!
# al.08.02 Тензорна алгебра векторного простору (Вінберг, гл. 8 §2, с. 346–353)

* приклад 2 — згортка оператора є його слідом (`contract_eq_trace`);
* приклад 4 — згортка розкладних операторів є їх добутком (`contract_mul`);
* пряма сума: для трьох підпросторів попарно нульових перетинів мало (`three_lines`);
* тензорна алгебра (33): універсальність (`lift_unique`, `lift_apply`), некомутативність при
  `dim V ≥ 2` (`not_comm`);
* (37): `p`-лінійне відображення пропускається через `T^p(V)` (`multilinear_factor`).
-/

namespace Atlas.Al0802

open TensorProduct

variable {K V W : Type*} [Field K] [AddCommGroup V] [Module K V] [AddCommGroup W] [Module K W]

/-- Приклад 2: згортка `α ⊗ x ↦ α(x)` — це слід відповідного оператора. -/
theorem contract_eq_trace [FiniteDimensional K V] (t : Module.Dual K V ⊗[K] V) :
    LinearMap.trace K V (dualTensorHom K V V t) = contractLeft K V t :=
  LinearMap.trace_eq_contract_apply K V t

/-- Приклад 4 на розкладних операторах: `(u ⊗ α)(v ⊗ β) = α(v) · u ⊗ β`. -/
theorem contract_mul (u v : V) (α β : Module.Dual K V) :
    dualTensorHom K V V (α ⊗ₜ u) ∘ₗ dualTensorHom K V V (β ⊗ₜ v) =
      α v • dualTensorHom K V V (β ⊗ₜ u) := by
  ext x
  simp [dualTensorHom_apply, smul_smul]

/-- Універсальність тензорної алгебри: існування. -/
theorem lift_apply {A : Type*} [Ring A] [Algebra K A] (f : V →ₗ[K] A) (v : V) :
    TensorAlgebra.lift K f (TensorAlgebra.ι K v) = f v :=
  TensorAlgebra.lift_ι_apply f v

/-- Універсальність тензорної алгебри: єдиність. -/
theorem lift_unique {A : Type*} [Ring A] [Algebra K A] (f : V →ₗ[K] A)
    (g : TensorAlgebra K V →ₐ[K] A) (h : ∀ v, g (TensorAlgebra.ι K v) = f v) :
    g = TensorAlgebra.lift K f :=
  (TensorAlgebra.lift_unique f g).mp (LinearMap.ext h)

/-- Алгебра `T(K²)` не комутативна: інакше комутували б будь-які дві матриці. -/
theorem not_comm : ∃ a b : TensorAlgebra ℚ (Fin 2 → ℚ), a * b ≠ b * a := by
  let f : (Fin 2 → ℚ) →ₗ[ℚ] Matrix (Fin 2) (Fin 2) ℚ :=
    { toFun := fun v => !![0, v 0; v 1, 0]
      map_add' := by intro x y; ext i j; fin_cases i <;> fin_cases j <;> simp
      map_smul' := by intro c x; ext i j; fin_cases i <;> fin_cases j <;> simp }
  refine ⟨TensorAlgebra.ι ℚ ![1, 0], TensorAlgebra.ι ℚ ![0, 1], fun h => ?_⟩
  have h1 := congrArg (TensorAlgebra.lift ℚ f) h
  simp only [map_mul, TensorAlgebra.lift_ι_apply] at h1
  have h2 := congrFun (congrFun h1 0) 0
  simp [f, Matrix.mul_apply, Fin.sum_univ_two] at h2

/-- (37): `p`-лінійне відображення — це лінійне відображення тензорного степеня. -/
theorem multilinear_factor {p : ℕ} (φ : MultilinearMap (RingHom.id K) (fun _ : Fin p => V) W) (x : Fin p → V) :
    PiTensorProduct.lift φ (PiTensorProduct.tprod K x) = φ x :=
  PiTensorProduct.lift.tprod x

/-- Три прямі на площині: попарні перетини нульові, а нуль розкладається нетривіально. -/
theorem three_lines : ∃ a b c : ℚ × ℚ, a ∈ Submodule.span ℚ {((1 : ℚ), (0 : ℚ))} ∧
    b ∈ Submodule.span ℚ {((0 : ℚ), (1 : ℚ))} ∧ c ∈ Submodule.span ℚ {((1 : ℚ), (1 : ℚ))} ∧
    a + b + c = 0 ∧ a ≠ 0 :=
  ⟨(1, 0), (0, 1), (-1, -1), Submodule.mem_span_singleton_self _,
    Submodule.mem_span_singleton_self _, Submodule.mem_span_singleton.mpr ⟨-1, by simp⟩,
    by simp, by simp⟩

end Atlas.Al0802
