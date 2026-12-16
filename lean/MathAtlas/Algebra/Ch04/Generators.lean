import Mathlib

/-!
# Вінберг, гл. 4 §4 — системи твірних

* (11) ⟨S⟩ — найменша підгрупа, що містить S: `closure_le'`, `subset_closure'`;
* теорема 1: `perm_generated_by_swaps`; задача 1: `adjacent_swaps_generate`;
* теорема 2: `matrix_transvec_diag_transvec` (довільна матриця = трансвекції · діагональна ·
  трансвекції), `glMatrix_induction`;
* задача 2: `R_eq_S_mul_T`, `sl2z_generated_ST`, `sl2z_generated_RS`;
* задача 3: `two_reflections_translation` (два відбиття від паралельних прямих — перенесення).
-/

namespace Atlas.Al0404

open Equiv Matrix

variable {G : Type*} [Group G]

/-- (11): ⟨S⟩ ⊆ H ⟺ S ⊆ H — ⟨S⟩ найменша підгрупа, що містить S. -/
theorem closure_le' (S : Set G) (H : Subgroup G) : Subgroup.closure S ≤ H ↔ S ⊆ H :=
  Subgroup.closure_le H

theorem subset_closure' (S : Set G) : S ⊆ Subgroup.closure S :=
  Subgroup.subset_closure

/-- Теорема 1: Sₙ породжується транспозиціями. -/
theorem perm_generated_by_swaps (α : Type*) [DecidableEq α] [Finite α] :
    Subgroup.closure {σ : Perm α | σ.IsSwap} = ⊤ :=
  Perm.closure_isSwap

/-- Задача 1 (перша частина): уже суміжні транспозиції (i i+1) породжують Sₙ — навіть як моноїд,
тобто без обернених. -/
theorem adjacent_swaps_generate (n : ℕ) :
    Submonoid.closure (Set.range fun i : Fin n ↦ swap i.castSucc i.succ) = ⊤ :=
  Perm.mclosure_swap_castSucc_succ n

/-- Теорема 2 (у формі mathlib): будь-яка матриця над полем — добуток трансвекцій E + cEᵢⱼ,
діагональної матриці й знову трансвекцій. Для невиродженої діагональна має ненульові елементи,
тобто є добутком матриць Qᵢ(c) — разом це елементарні матриці. -/
theorem matrix_transvec_diag_transvec {n 𝕜 : Type*} [Field 𝕜] [Fintype n] [DecidableEq n]
    [LinearOrder n] (M : Matrix n n 𝕜) :
    ∃ (L L' : List (TransvectionStruct n 𝕜)) (D : n → 𝕜),
      M = (L.map TransvectionStruct.toMatrix).prod * diagonal D *
        (L'.map TransvectionStruct.toMatrix).prod :=
  Pivot.exists_list_transvec_mul_diagonal_mul_list_transvec M

/-- Теорема 2 як принцип індукції: властивість, що виконується для оборотних діагональних,
для трансвекцій і зберігається добутками, виконується для всіх невироджених матриць. -/
theorem glMatrix_induction {n 𝕜 : Type*} [Field 𝕜] [Fintype n] [DecidableEq n]
    (P : Matrix n n 𝕜 → Prop) (M : Matrix n n 𝕜) (hM : det M ≠ 0)
    (hdiag : ∀ D : n → 𝕜, det (diagonal D) ≠ 0 → P (diagonal D))
    (htransvec : ∀ t : TransvectionStruct n 𝕜, P t.toMatrix)
    (hmul : ∀ A B, det A ≠ 0 → det B ≠ 0 → P A → P B → P (A * B)) : P M :=
  diagonal_transvection_induction_of_det_ne_zero P M hM hdiag htransvec hmul

open ModularGroup MatrixGroups

/-- Задача 2: R = ST, де S = [[0, −1], [1, 0]], T = [[1, 1], [0, 1]]. -/
def R : SL(2, ℤ) := ⟨!![0, -1; 1, 1], by simp [det_fin_two_of]⟩

theorem R_eq_S_mul_T : R = S * T := by
  ext i j
  fin_cases i <;> fin_cases j <;> simp [R, S, T, Matrix.mul_apply, Fin.sum_univ_two]

/-- SL₂(ℤ) = ⟨S, T⟩ (mathlib). -/
theorem sl2z_generated_ST : Subgroup.closure ({S, T} : Set SL(2, ℤ)) = ⊤ :=
  SpecialLinearGroup.SL2Z_generators

/-- Задача 2 Вінберга: SL₂(ℤ) = ⟨R, S⟩, бо T = S⁻¹R. -/
theorem sl2z_generated_RS : Subgroup.closure ({R, S} : Set SL(2, ℤ)) = ⊤ := by
  rw [eq_top_iff, ← sl2z_generated_ST, Subgroup.closure_le]
  have hS : S ∈ Subgroup.closure ({R, S} : Set SL(2, ℤ)) :=
    Subgroup.subset_closure (by simp)
  have hR : R ∈ Subgroup.closure ({R, S} : Set SL(2, ℤ)) :=
    Subgroup.subset_closure (by simp)
  have hT : T = S⁻¹ * R := by rw [R_eq_S_mul_T, inv_mul_cancel_left]
  rintro x (rfl | hx)
  · exact hS
  · rw [Set.mem_singleton_iff.mp hx, hT]
    exact Subgroup.mul_mem _ (Subgroup.inv_mem _ hS) hR

/-- Задача 3 (крок): відбиття від прямої x = c на першій координаті — x ↦ 2c − x;
два відбиття від x = 0 і x = d дають перенесення на 2d. -/
def refl (c x : ℝ) : ℝ := 2 * c - x

theorem two_reflections_translation (d x : ℝ) : refl d (refl 0 x) = x + 2 * d := by
  simp only [refl]; ring

end Atlas.Al0404
