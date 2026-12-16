import Mathlib

/-!
Вінберг, «Курс алгебры», гл. 2 §2 — базис і розмірність векторного простору.
Нотатка: vault/algebra/02-linear-algebra/02.02-basis-dimension/al.02.02 Basis and dimension of a vector space.md

Лінійна незалежність системи `b : ι → V` — `LinearIndependent K b`; базис — `Module.Basis ι K V`;
розмірність — `Module.finrank K V`.
-/

set_option linter.unusedSectionVars false

namespace Atlas.Al0202

open Module

variable {K V W : Type*} [Field K] [AddCommGroup V] [Module K V] [AddCommGroup W] [Module K W]

/-- Приклад 2: два вектори лінійно залежні ⇔ пропорційні (тут — у формі «незалежність пари»). -/
theorem pair_independent_iff {x y : V} :
    LinearIndependent K ![x, y] ↔ ∀ s t : K, s • x + t • y = 0 → s = 0 ∧ t = 0 :=
  LinearIndependent.pair_iff

/-- Пропозиція 1 (основна лема про лінійну залежність) у формі: у просторі розмірності `n`
будь-які `m > n` векторів лінійно залежні. -/
theorem main_lemma [FiniteDimensional K V] {m : ℕ} (b : Fin m → V) (h : finrank K V < m) :
    ¬ LinearIndependent K b := fun hb => by
  have := hb.fintype_card_le_finrank
  simp at this
  omega

/-- Теорема 2: усі базиси скінченновимірного простору мають однакову кількість векторів. -/
theorem bases_same_card {ι ι' : Type*} [Fintype ι] [Fintype ι'] (b : Basis ι K V)
    (b' : Basis ι' K V) : Fintype.card ι = Fintype.card ι' := by
  rw [← finrank_eq_card_basis b, ← finrank_eq_card_basis b']

/-- Приклад 5: `dim Kⁿ = n`. -/
theorem dim_Kn (n : ℕ) : finrank K (Fin n → K) = n := by
  simp

/-- Теорема 4: `dim U ≤ dim V`, і строго, якщо `U ≠ V`. -/
theorem dim_subspace_le [FiniteDimensional K V] (U : Submodule K V) : finrank K U ≤ finrank K V :=
  U.finrank_le

theorem dim_subspace_lt [FiniteDimensional K V] {U : Submodule K V} (h : U ≠ ⊤) :
    finrank K U < finrank K V :=
  Submodule.finrank_lt h

/-- Теорема 5: скінченновимірні простори ізоморфні ⇔ мають однакову розмірність. -/
theorem iso_iff_dim [FiniteDimensional K V] [FiniteDimensional K W] :
    Nonempty (V ≃ₗ[K] W) ↔ finrank K V = finrank K W :=
  ⟨fun ⟨f⟩ => f.finrank_eq, FiniteDimensional.nonempty_linearEquiv_of_finrank_eq⟩

/-- Задача 1: у `n`-вимірному просторі над полем з `q` елементів рівно `qⁿ` векторів. -/
theorem card_space [Fintype K] [Fintype V] : Fintype.card V = Fintype.card K ^ finrank K V :=
  card_eq_pow_finrank

/-- Задача 1, приклад: `𝔽₂³` має 8 векторів. -/
example : Fintype.card (Fin 3 → ZMod 2) = 8 := by
  simp

end Atlas.Al0202
