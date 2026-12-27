import Mathlib

/-!
# al.11.01 Інваріантні підпростори (Вінберг, §11.1, с. 478–491)

Представлення множини `X` у `V` — це модуль над вільною алгеброю з твірними `X`; інваріантні
підпростори — підмодулі, незвідні представлення — прості модулі.

* теорема 1, лема Шура, теорема 3, пропозиція 3, теорема 5 (Бернсайд);
* задача 1: матриця, що комутує з поворотами куба, скалярна.
-/

namespace Atlas.Al1101

section general

variable {A V U : Type*} [Ring A] [AddCommGroup V] [AddCommGroup U] [Module A V] [Module A U]

/-- Теорема 1: морфізм незвідних представлень — ізоморфізм або нуль. -/
theorem iso_or_zero [IsSimpleModule A V] [IsSimpleModule A U] (f : V →ₗ[A] U) :
    Function.Bijective f ∨ f = 0 :=
  f.bijective_or_eq_zero

/-- Теорема 3: цілком звідне ⇔ сума мінімальних інваріантних підпросторів. -/
theorem semisimple_iff :
    sSup {m : Submodule A V | IsSimpleModule A m} = ⊤ ↔ IsSemisimpleModule A V :=
  sSup_simples_eq_top_iff_isSemisimpleModule

/-- Пропозиція 3: підпредставлення й факторпредставлення цілком звідного — цілком звідні. -/
theorem sub_and_quotient [IsSemisimpleModule A V] (W : Submodule A V) :
    IsSemisimpleModule A W ∧ IsSemisimpleModule A (V ⧸ W) :=
  ⟨inferInstance, inferInstance⟩

end general

section closed

variable (K : Type*) {A V : Type*} [Field K] [IsAlgClosed K] [Ring A] [Algebra K A]
  [AddCommGroup V] [Module K V] [Module A V] [IsScalarTower K A V] [FiniteDimensional K V]
  [IsSimpleModule A V]

/-- Теорема 2 (лема Шура). -/
theorem schur (f : V →ₗ[A] V) : ∃ c : K, ∀ v, f v = c • v := by
  obtain ⟨c, hc⟩ := (IsSimpleModule.algebraMap_end_bijective_of_isAlgClosed K (A := A) (V := V)).2 f
  exact ⟨c, fun v => by rw [← hc]; rfl⟩

/-- Теорема 5 (Бернсайд). -/
theorem burnside : Function.Surjective (Algebra.lsmul K K V : A →ₐ[K] Module.End K V) :=
  IsSimpleModule.lsmul_surjective_of_isAlgClosed K

end closed

/-- Задача 1: матриця, що комутує з півобертом навколо осі й циклічним поворотом, скалярна. -/
theorem cubic_scalar (M : Matrix (Fin 3) (Fin 3) ℝ)
    (h1 : M * !![1, 0, 0; 0, -1, 0; 0, 0, -1] = !![1, 0, 0; 0, -1, 0; 0, 0, -1] * M)
    (h2 : M * !![0, 0, 1; 1, 0, 0; 0, 1, 0] = !![0, 0, 1; 1, 0, 0; 0, 1, 0] * M) :
    M = M 0 0 • (1 : Matrix (Fin 3) (Fin 3) ℝ) := by
  have a := fun i j => congrFun (congrFun h1 i) j
  have b := fun i j => congrFun (congrFun h2 i) j
  simp only [Matrix.mul_apply, Fin.sum_univ_three] at a b
  have a01 := a 0 1; have a02 := a 0 2; have a10 := a 1 0; have a20 := a 2 0
  have b00 := b 0 0; have b01 := b 0 1; have b02 := b 0 2
  have b10 := b 1 0; have b11 := b 1 1; have b12 := b 1 2
  have b20 := b 2 0; have b21 := b 2 1; have b22 := b 2 2
  simp at a01 a02 a10 a20 b00 b01 b02 b10 b11 b12 b20 b21 b22
  ext i j
  fin_cases i <;> fin_cases j <;> simp <;> linarith

end Atlas.Al1101
