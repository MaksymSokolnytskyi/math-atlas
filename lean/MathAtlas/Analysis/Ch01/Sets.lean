import Mathlib

/-!
Шварц, т. 1, гл. I §1 — множини, елементарні операції.
Нотатка: vault/analysis/01-set-theory/01.01-sets/an.01.01 Sets. Elementary operations.md

Множини тут — `Set α`, тобто частини фіксованого «простору» `α`. Це рівно домовленість Шварца:
доповнення й перетин порожньої сім'ї беруться всередині об'ємлючої множини.
-/

namespace Atlas.An0101

variable {α ι : Type*}

/-- Доповнення — інволюція. -/
theorem compl_compl' (A : Set α) : Aᶜᶜ = A := by
  ext x
  -- x ∈ ∁∁A ↔ ¬¬(x ∈ A) ↔ x ∈ A — подвійне заперечення
  simp

/-- Доповнення обертає включення. -/
theorem compl_anti {A B : Set α} (h : A ⊆ B) : Bᶜ ⊆ Aᶜ := by
  intro x hxB hxA
  -- якби x ∈ A, то x ∈ B за h — суперечність з x ∉ B
  exact hxB (h hxA)

/-- Закон де Моргана (I, 1; 1), перша формула, для довільної сім'ї. -/
theorem de_morgan_inter (A : ι → Set α) : (⋂ i, A i)ᶜ = ⋃ i, (A i)ᶜ := by
  ext x
  -- ¬ (∀ i, x ∈ A i) ↔ ∃ i, x ∉ A i: заперечення ∀ — це ∃ із запереченням
  simp only [Set.mem_compl_iff, Set.mem_iInter, Set.mem_iUnion, not_forall]

/-- Закон де Моргана, друга формула. -/
theorem de_morgan_union (A : ι → Set α) : (⋃ i, A i)ᶜ = ⋂ i, (A i)ᶜ := by
  ext x
  simp only [Set.mem_compl_iff, Set.mem_iUnion, Set.mem_iInter, not_exists]

/-- Порожня сім'я: перетин — уся множина, об'єднання — порожнє. -/
theorem iInter_empty_family (A : Empty → Set α) : (⋂ i, A i) = Set.univ := by
  ext x
  simp

theorem iUnion_empty_family (A : Empty → Set α) : (⋃ i, A i) = ∅ := by
  ext x
  simp

/-- Частина ⟷ індикатор: `Set α ≃ (α → Bool)` (третє доведення |𝔓(E)| = 2ⁿ). -/
noncomputable def indicatorEquiv : Set α ≃ (α → Bool) where
  toFun A x := by classical exact decide (x ∈ A)
  invFun φ := {x | φ x = true}
  left_inv A := by
    ext x
    simp
  right_inv φ := by
    funext x
    simp

/-- Кількість частин: |𝔓(E)| = 2ⁿ — через бієкцію з функціями `E → Bool`. -/
theorem card_powerset [Fintype α] :
    Fintype.card (Set α) = 2 ^ Fintype.card α := by
  classical
  rw [Fintype.card_congr indicatorEquiv, Fintype.card_fun, Fintype.card_bool]

end Atlas.An0101
