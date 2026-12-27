import Mathlib

/-!
# al.10.02 Комутант (Вінберг, гл. 10 §2, с. 448–451)

* властивості: `trivial_iff`, `inverse`, `image_le`; теорема 1: `smallest`;
* речення 1: `three_cycles`; приклад 2: `alternating_perfect`; приклад 3: `shear`;
* розв'язність: `extension`, `s5_not_solvable`;
* задачі нотатки: `without_first`, `without_second`, `radical_returns`, `degeneracy`.
-/

open Matrix
open scoped commutatorElement

namespace Atlas.Al1002

variable {G H : Type*} [Group G] [Group H]

theorem trivial_iff (x y : G) : ⁅x, y⁆ = 1 ↔ x * y = y * x :=
  commutatorElement_eq_one_iff_mul_comm

theorem inverse (x y : G) : ⁅x, y⁆⁻¹ = ⁅y, x⁆ := commutatorElement_inv x y

/-- `φ(G′) ⊂ H′`. -/
theorem image_le (f : G →* H) : (commutator G).map f ≤ commutator H := by
  rw [commutator_def, commutator_def, Subgroup.map_commutator]
  exact Subgroup.commutator_mono le_top le_top

/-- Теорема 1: `G/N` абелева тоді й лише тоді, коли `G′ ⊂ N`. -/
theorem smallest (N : Subgroup G) [N.Normal] :
    (∀ a b : G ⧸ N, a * b = b * a) ↔ commutator G ≤ N := by
  rw [← Subgroup.Normal.quotient_commutative_iff_commutator_le]
  exact ⟨fun h => ⟨⟨h⟩⟩, fun h => h.is_comm.comm⟩

theorem three_cycles (n : ℕ) :
    Subgroup.closure {σ : Equiv.Perm (Fin n) | σ.IsThreeCycle} = alternatingGroup (Fin n) :=
  Equiv.Perm.closure_three_cycles_eq_alternating

theorem alternating_perfect (n : ℕ) (hn : 5 ≤ n) :
    commutator (alternatingGroup (Fin n)) = ⊤ :=
  commutator_alternatingGroup_eq_top (by simpa using hn)

/-- Приклад 3: зсув — комутатор розтягу і зсуву. -/
theorem shear (l c : ℝ) (hl : l ≠ 0) :
    !![l, 0; 0, l⁻¹] * !![1, c; 0, 1] * !![l⁻¹, 0; 0, l] * !![1, -c; 0, 1] =
      !![1, (l ^ 2 - 1) * c; 0, 1] := by
  ext i j
  fin_cases i <;> fin_cases j <;> simp [Matrix.mul_apply, Fin.sum_univ_two, hl]
  ring

/-- `N` і `G/N` розв'язні ⇒ `G` розв'язна. -/
theorem extension (N : Subgroup G) [N.Normal] [Group.IsSolvable N] [Group.IsSolvable (G ⧸ N)] :
    Group.IsSolvable G :=
  Group.isSolvable_of_subgroup_quotient N

theorem s5_not_solvable : ¬ Group.IsSolvable (Equiv.Perm (Fin 5)) :=
  Equiv.Perm.not_isSolvable_fin_5

/-- Картина на цвяхах: без першого чи без другого цвяха слово скорочується. -/
theorem without_first (y : G) : ⁅(1 : G), y⁆ = 1 := commutatorElement_one_left y

theorem without_second (x : G) : ⁅x, (1 : G)⁆ = 1 := commutatorElement_one_right x

/-- Радикал множиться на корінь з одиниці; після комутатора петель множники скорочуються. -/
theorem radical_returns (f : G →* ℂˣ) (x y : G) : f ⁅x, y⁆ = 1 := by
  rw [map_commutatorElement, commutatorElement_eq_one_iff_mul_comm, mul_comm]

/-- Комутатор трансляцій — число `c`: тоді `cᵈ = 1`, де `d` — розмірність. -/
theorem degeneracy {d : ℕ} (A B : Matrix (Fin d) (Fin d) ℂ) (c : ℂ) (hA : IsUnit A.det)
    (hB : IsUnit B.det) (h : A * B = c • (B * A)) : c ^ d = 1 := by
  have h1 := congrArg Matrix.det h
  rw [Matrix.det_mul, Matrix.det_smul, Matrix.det_mul, Fintype.card_fin, mul_comm B.det] at h1
  have h2 : A.det * B.det ≠ 0 := mul_ne_zero hA.ne_zero hB.ne_zero
  exact mul_right_cancel₀ h2 (by rw [← h1, one_mul])

end Atlas.Al1002
