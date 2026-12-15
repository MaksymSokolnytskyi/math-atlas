import Mathlib

/-!
Шварц, т. 1, гл. I §5 — потужності, зліченні множини.
Нотатка: vault/analysis/01-set-theory/01.05-cardinality/an.01.05 Cardinality. Countable sets.md

Теорема Бернштейна, теорема Кантора, ℕ × ℕ ≃ ℕ, зліченність ℚ і алгебраїчних чисел,
незліченність ℝ, арифметика кардиналів (I, 5; 1), γ^ν = γ, існування трансцендентних.
-/

namespace Atlas.An0105

open Cardinal Function

universe u

/-- Теорема 3, 2° (Кантор–Бернштейн): дві ін'єкції дають бієкцію. Без аксіоми вибору. -/
theorem bernstein {α β : Type*} {f : α → β} {g : β → α} (hf : Injective f) (hg : Injective g) :
    ∃ h : α → β, Bijective h :=
  Embedding.schroeder_bernstein hf hg

/-- Теорема 3, 1°: будь-які дві множини порівнянні (тут потрібна аксіома вибору). -/
theorem comparable (α β : Type*) : Nonempty (α ↪ β) ∨ Nonempty (β ↪ α) :=
  Embedding.total α β

/-- Сюр'єкція E → F дає card F ≤ card E (с. 28, через вибір прообразів). -/
theorem card_le_of_surjective {α β : Type u} {f : α → β} (hf : Surjective f) : #β ≤ #α :=
  mk_le_of_surjective hf

/-- Теорема 6 (Кантор), діагональ: жодне E → 𝔓(E) не сюр'єктивне. Доводимо руками. -/
theorem cantor_diag {α : Type*} (f : α → Set α) : ¬ Surjective f := by
  intro hf
  obtain ⟨y, hy⟩ := hf {x | x ∉ f x}
  have h : y ∈ f y ↔ y ∉ f y := by
    constructor
    · intro h1; rw [hy] at h1; exact h1
    · intro h1; rw [hy]; exact h1
  -- без виключеного третього: з A ↔ ¬A суперечність виводиться інтуїціоністськи
  have hn : y ∉ f y := fun hy' => (h.mp hy') hy'
  exact hn (h.mpr hn)

/-- Теорема 6 у кардиналах і зауваження 2: card 𝔓(E) = 2^card E > card E. -/
theorem card_powerset_gt (α : Type*) : #α < #(Set α) := by
  rw [mk_set]; exact cantor _

/-- (I, 5; 1): α^β · α^γ = α^(β+γ), α^γ β^γ = (αβ)^γ, (α^β)^γ = α^(βγ). -/
theorem power_laws (a b c : Cardinal) :
    a ^ b * a ^ c = a ^ (b + c) ∧ a ^ c * b ^ c = (a * b) ^ c ∧ (a ^ b) ^ c = a ^ (b * c) :=
  ⟨(power_add ..).symm, (mul_power ..).symm, power_mul .. ▸ by rw [mul_comm]⟩

/-- Третя рівність (I, 5; 1) як бієкція: каррінг E^{F×G} ≃ (E^F)^G. -/
def curryEquiv (E F G : Type*) : (F × G → E) ≃ (G → F → E) :=
  (Equiv.curry F G E).trans (Equiv.arrowCongr (Equiv.refl F) (Equiv.refl _) |>.trans
    (Equiv.piComm fun (_ : F) (_ : G) => E)) 

/-- Теорема 5 (без доведення у Шварца): для нескінченних α, β маємо αβ = α + β = max. -/
theorem mul_add_eq_max {a b : Cardinal} (ha : ℵ₀ ≤ a) (hb : ℵ₀ ≤ b) :
    a * b = max a b ∧ a + b = max a b :=
  ⟨mul_eq_max ha hb, add_eq_max ha⟩

/-- Теорема 7: ν = ℵ₀ — найменше нескінченне кардинальне число. -/
theorem aleph0_least {α : Type*} [Infinite α] : ℵ₀ ≤ #α := aleph0_le_mk α

/-- с. 32: ℕ × ℕ ≃ ℕ (у mathlib — інша, «квадратна» нумерація `Nat.pair`). -/
def natPair : ℕ × ℕ ≃ ℕ := Nat.pairEquiv

/-- Наслідок 1°: зліченне об'єднання зліченних множин зліченне. -/
theorem countable_iUnion {α : Type*} {A : ℕ → Set α} (h : ∀ i, (A i).Countable) :
    (⋃ i, A i).Countable := Set.countable_iUnion h

/-- Наслідок 2°: ℤ і ℚ зліченні. -/
theorem int_rat_countable : #ℤ = ℵ₀ ∧ #ℚ = ℵ₀ := ⟨mk_int, mk_eq_aleph0 ℚ⟩

/-- Наслідок 3°: алгебраїчних (над ℚ) дійсних чисел зліченно. -/
theorem algebraic_countable : {x : ℝ | IsAlgebraic ℚ x}.Countable := Algebraic.countable ℚ ℝ

/-- Теорема 9: ℝ незліченна. -/
theorem real_uncountable : ¬ (Set.univ : Set ℝ).Countable := Cardinal.not_countable_real

/-- Трансцендентні числа існують — бо алгебраїчних зліченно, а ℝ — ні. -/
theorem exists_transcendental : ∃ x : ℝ, Transcendental ℚ x := by
  by_contra h
  push Not at h
  apply real_uncountable
  refine algebraic_countable.mono fun x _ => ?_
  have := h x
  simpa [Transcendental] using this

/-- γ = 2^ν = card ℝ; теорема 10: γ^ν = γ і γ·γ = γ. -/
theorem continuum_facts : #ℝ = 𝔠 ∧ 𝔠 = 2 ^ ℵ₀ ∧ 𝔠 ^ ℵ₀ = 𝔠 ∧ 𝔠 * 𝔠 = 𝔠 :=
  ⟨mk_real, rfl, continuum_power_aleph0, continuum_mul_self⟩

/-- Наслідок 1° до теореми 10: ℂ має потужність континууму. -/
theorem complex_continuum : #ℂ = 𝔠 := Cardinal.mk_complex

/-- Наслідок 5°: усіх функцій ℝ → ℝ строго більше, ніж континуум. -/
theorem functions_gt : 𝔠 < #(ℝ → ℝ) := by
  rw [mk_arrow, mk_real]
  simp only [lift_id]
  calc 𝔠 < 2 ^ 𝔠 := cantor _
    _ ≤ 𝔠 ^ 𝔠 := power_le_power_right (by simpa using nat_lt_continuum 2 |>.le)

end Atlas.An0105
