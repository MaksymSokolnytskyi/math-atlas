import Mathlib

/-!
# al.10.03 Дії (Вінберг, гл. 10 §3, с. 451–458)

* теорема Келі: `cayley`; приклад 5: `cycle_type`;
* теорема 1: `orbit_card`, `stabilizer_conj`; приклад 8: `smallest_index`;
* розфарбування куба: `cube_colourings`; задачі нотатки: `multisets`, `tied_weights`.
-/

open MulAction

namespace Atlas.Al1003

variable {G X : Type*} [Group G]

/-- Дія лівими зсувами ефективна. -/
theorem cayley : Function.Injective (MulAction.toPermHom G G) := by
  intro a b h
  simpa using congrArg (fun p : Equiv.Perm G => p 1) h

theorem cycle_type {n : ℕ} (s t : Equiv.Perm (Fin n)) : IsConj s t ↔ s.cycleType = t.cycleType :=
  Equiv.Perm.isConj_iff_cycleType_eq

variable [MulAction G X]

/-- `|Gx|·|G_x| = |G|`. -/
theorem orbit_card (x : X) [Fintype G] [Fintype (orbit G x)] [Fintype (stabilizer G x)] :
    Fintype.card (orbit G x) * Fintype.card (stabilizer G x) = Fintype.card G :=
  card_orbit_mul_card_stabilizer_eq_card_group G x

/-- Формула (10): `G_{gx} = g G_x g⁻¹`. -/
theorem stabilizer_conj (g h : G) (x : X) : h ∈ stabilizer G (g • x) ↔ g⁻¹ * h * g ∈ stabilizer G x := by
  simp only [mem_stabilizer_iff, mul_smul]
  rw [inv_smul_eq_iff]

theorem smallest_index [Finite G] (H : Subgroup G) (h : H.index = (Nat.card G).minFac) : H.Normal :=
  Subgroup.normal_of_index_eq_minFac_card h

theorem cube_colourings :
    ((2 : ℕ) ^ 6 + 3 * 2 ^ 4 + 12 * 2 ^ 3 + 8 * 2 ^ 2) / 24 = 10 ∧
      ((3 : ℕ) ^ 6 + 3 * 3 ^ 4 + 12 * 3 ^ 3 + 8 * 3 ^ 2) / 24 = 57 := by
  norm_num

/-- Станів `n` бозонів на `k` рівнях: `C(k + n − 1, n)`. -/
theorem multisets (n k : ℕ) : Fintype.card (Sym (Fin k) n) = (k + n - 1).choose n := by
  rw [Sym.card_sym_eq_choose, Fintype.card_fin]

/-- Шар комутує з дією тоді й лише тоді, коли ваги сталі на орбітах пар. -/
theorem tied_weights [Fintype X] [DecidableEq X] (W : Matrix X X ℝ) :
    (∀ (g : G) (f : X → ℝ) (x : X), W.mulVec (fun y => f (g⁻¹ • y)) x = W.mulVec f (g⁻¹ • x)) ↔
      ∀ (g : G) (x y : X), W (g • x) (g • y) = W x y := by
  constructor
  · intro h g x y
    have := h g (Pi.single y 1) (g • x)
    simp only [Matrix.mulVec, dotProduct, inv_smul_smul] at this
    rw [Finset.sum_eq_single (g • y), Finset.sum_eq_single y] at this
    · simpa using this
    · intro b _ hb
      simp [hb]
    · simp
    · intro b _ hb
      have : g⁻¹ • b ≠ y := fun e => hb (by rw [← e, smul_inv_smul])
      simp [this]
    · simp
  · intro h g f x
    simp only [Matrix.mulVec, dotProduct]
    refine Fintype.sum_equiv (MulAction.toPerm g⁻¹) _ _ fun y => ?_
    simp only [MulAction.toPerm_apply]
    rw [h g⁻¹ x y]

end Atlas.Al1003
