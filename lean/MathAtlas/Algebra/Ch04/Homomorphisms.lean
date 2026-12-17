import Mathlib

/-!
# Вінберг, гл. 4 §6 — гомоморфізми

* властивості 1)–5): `map_one'`, `map_inv'`, `ker_normal`, `injective_iff_ker`;
* теорема 1 (про гомоморфізм): `first_iso`; наслідок: `card_eq_range_mul_ker`;
* знак: `sign_mul`, `sign_swap`, `sign_cycle` (задача 1), `card_alternating` (приклад 12);
* приклад 5: `det_mul'`; задача 3: `card_gl2`;
* канонічний гомоморфізм: `ker_mk`.
-/

namespace Atlas.Al0406

open Equiv

variable {G H : Type*} [Group G] [Group H]

/-- 1) f(e) = e. -/
theorem map_one' (f : G →* H) : f 1 = 1 := f.map_one

/-- 2) f(a⁻¹) = f(a)⁻¹. -/
theorem map_inv' (f : G →* H) (a : G) : f a⁻¹ = (f a)⁻¹ := map_inv f a

/-- 4) ядро — нормальна підгрупа. -/
theorem ker_normal (f : G →* H) : f.ker.Normal := inferInstance

/-- 5) f ін'єктивний ⟺ Ker f = {e}. -/
theorem injective_iff_ker (f : G →* H) : Function.Injective f ↔ f.ker = ⊥ :=
  (f.ker_eq_bot_iff).symm

/-- Теорема 1: G/Ker f ≅ Im f. -/
noncomputable def first_iso (f : G →* H) : G ⧸ f.ker ≃* f.range :=
  QuotientGroup.quotientKerEquivRange f

/-- Наслідок: |G| = |Im f| · |Ker f|. -/
theorem card_eq_range_mul_ker (f : G →* H) : Nat.card G = Nat.card f.range * Nat.card f.ker := by
  rw [← Subgroup.index_ker f, mul_comm]; exact f.ker.card_mul_index.symm

/-- Приклад 6: sgn — гомоморфізм. -/
theorem sign_mul {α : Type*} [DecidableEq α] [Fintype α] (σ τ : Perm α) :
    Perm.sign (σ * τ) = Perm.sign σ * Perm.sign τ := Perm.sign_mul σ τ

theorem sign_swap {α : Type*} [DecidableEq α] [Fintype α] {x y : α} (h : x ≠ y) :
    Perm.sign (swap x y) = -1 := Perm.sign_swap h

/-- Задача 1: знак циклу довжини p дорівнює (−1)^{p−1} = −(−1)^p. -/
theorem sign_cycle {α : Type*} [DecidableEq α] [Fintype α] {σ : Perm α} (h : σ.IsCycle) :
    Perm.sign σ = -(-1) ^ σ.support.card := h.sign

/-- Приклад 12: |Aₙ| = n!/2. -/
theorem card_alternating {α : Type*} [DecidableEq α] [Fintype α] [Nontrivial α] :
    2 * Fintype.card (alternatingGroup α) = Fintype.card (Perm α) :=
  two_mul_card_alternatingGroup

/-- Приклад 5: det — гомоморфізм. -/
theorem det_mul' {n : Type*} [Fintype n] [DecidableEq n] {K : Type*} [CommRing K]
    (A B : Matrix n n K) : (A * B).det = A.det * B.det := Matrix.det_mul A B

/-- Задача 3: |GL₂(𝔽_q)| = (q² − 1)(q² − q). -/
theorem card_gl2 {F : Type*} [Field F] [Fintype F] :
    Nat.card (GL (Fin 2) F) = (Fintype.card F ^ 2 - 1) * (Fintype.card F ^ 2 - Fintype.card F) := by
  rw [Matrix.card_GL_field]
  simp [Fin.prod_univ_two]

/-- Канонічний гомоморфізм G → G/N має ядро N. -/
theorem ker_mk (N : Subgroup G) [N.Normal] : (QuotientGroup.mk' N).ker = N :=
  QuotientGroup.ker_mk' N

end Atlas.Al0406
