import Mathlib

/-!
Вінберг, «Курс алгебры», гл. 1 §7 — алгебри.
Нотатка: vault/algebra/01-structures/01.07-algebras/al.01.07 Algebras.md

Асоціативна алгебра з одиницею над полем у mathlib — `Algebra K A` з `[Ring A]`; аксіома 3)
означення — `smul_mul_assoc` і `mul_smul_comm`. Векторний добуток — `crossProduct` (`⨯₃`),
кватерніони — `Quaternion ℝ`.
-/

namespace Atlas.Al0107

open Matrix

/-- Аксіома 3) означення алгебри: `(λa)b = a(λb) = λ(ab)`. -/
theorem smul_mul_eq {K A : Type*} [Field K] [Ring A] [Algebra K A] (c : K) (a b : A) :
    (c • a) * b = c • (a * b) ∧ a * (c • b) = c • (a * b) :=
  ⟨smul_mul_assoc c a b, mul_smul_comm c a b⟩

/-- Приклад 1: поле `ℂ` — алгебра над `ℝ`. -/
noncomputable example : Algebra ℝ ℂ := inferInstance

/-- Приклад 5: векторний добуток антикомутативний. -/
theorem cross_anticomm' {R : Type*} [CommRing R] (v w : Fin 3 → R) : -(v ⨯₃ w) = w ⨯₃ v :=
  cross_anticomm v w

/-- … `a × a = 0` … -/
theorem cross_self' {R : Type*} [CommRing R] (v : Fin 3 → R) : v ⨯₃ v = 0 := cross_self v

/-- … і задовольняє тотожність Якобі. -/
theorem jacobi {R : Type*} [CommRing R] (u v w : Fin 3 → R) :
    u ⨯₃ (v ⨯₃ w) + v ⨯₃ (w ⨯₃ u) + w ⨯₃ (u ⨯₃ v) = 0 :=
  jacobi_cross u v w

/-- Таблиця прикладу 5: `i × j = k`. -/
theorem cross_ij : (![1, 0, 0] : Fin 3 → ℤ) ⨯₃ ![0, 1, 0] = ![0, 0, 1] := by decide

/-- Векторний добуток не асоціативний: `(i × i) × j = 0`, а `i × (i × j) = −j`. -/
theorem cross_not_assoc : ¬ ∀ u v w : Fin 3 → ℤ, (u ⨯₃ v) ⨯₃ w = u ⨯₃ (v ⨯₃ w) := by
  intro h
  have := h ![1, 0, 0] ![1, 0, 0] ![0, 1, 0]
  revert this
  decide

/-- Кватерніони над `ℝ`. -/
abbrev H := Quaternion ℝ

/-- Приклад 6: `ij = k` … -/
theorem quat_ij : (⟨0, 1, 0, 0⟩ : H) * ⟨0, 0, 1, 0⟩ = ⟨0, 0, 0, 1⟩ := by ext <;> simp

/-- … а `ji = −k`: алгебра `ℍ` не комутативна. -/
theorem quat_ji : (⟨0, 0, 1, 0⟩ : H) * ⟨0, 1, 0, 0⟩ = ⟨0, 0, 0, -1⟩ := by ext <;> simp

/-- `i² = −1`. -/
theorem quat_ii : (⟨0, 1, 0, 0⟩ : H) * ⟨0, 1, 0, 0⟩ = -1 := by ext <;> simp

/-- «Некомутативне поле»: кожен ненульовий кватерніон оборотний (тіло). -/
noncomputable example : DivisionRing H := inferInstance

/-- Норма мультиплікативна: `|pq|² = |p|²|q|²` (тотожність Ейлера про чотири квадрати). -/
theorem quat_normSq_mul (p q : H) :
    Quaternion.normSq (p * q) = Quaternion.normSq p * Quaternion.normSq q :=
  map_mul _ p q

/-- Задача 2: існує поле з 4 елементів (`GaloisField 2 2`). -/
theorem gf4_card : Nat.card (GaloisField 2 2) = 4 := by
  have : Fact (Nat.Prime 2) := ⟨Nat.prime_two⟩
  simpa using GaloisField.card 2 2 (by norm_num)

end Atlas.Al0107
