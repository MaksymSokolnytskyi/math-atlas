import Mathlib

/-!
Вінберг, «Курс алгебры», гл. 1 §3 — кільця і поля.
Нотатка: vault/algebra/01-structures/01.03-rings-fields/al.01.03 Rings and fields.md

Кільце Вінберга не обов'язково асоціативне й не обов'язково має одиницю. У mathlib цьому відповідає
`NonUnitalNonAssocRing`: абелева група за додаванням і дистрибутивне множення — і більше нічого.
Наслідки 1)–3) доводимо саме там, крок у крок як у книзі.
-/

namespace Atlas.Al0103

section Consequences

variable {K : Type*} [NonUnitalNonAssocRing K]

/-- Наслідок 1) (с. 18): `a0 = 0` — з `b + b = b`. -/
theorem mul_zero_of_distrib (a : K) : a * 0 = 0 := by
  have h : a * 0 + a * 0 = a * 0 + 0 := by rw [← mul_add, add_zero, add_zero]
  exact add_left_cancel h

theorem zero_mul_of_distrib (a : K) : 0 * a = 0 := by
  have h : 0 * a + 0 * a = 0 * a + 0 := by rw [← add_mul, add_zero, add_zero]
  exact add_left_cancel h

/-- Наслідок 2): `a(−b) = −ab`, бо `ab + a(−b) = a(b + (−b)) = a0 = 0`. -/
theorem mul_neg_of_distrib (a b : K) : a * -b = -(a * b) := by
  apply eq_neg_of_add_eq_zero_right
  rw [← mul_add, add_neg_cancel, mul_zero_of_distrib]

theorem neg_mul_of_distrib (a b : K) : -a * b = -(a * b) := by
  apply eq_neg_of_add_eq_zero_right
  rw [← add_mul, add_neg_cancel, zero_mul_of_distrib]

/-- Наслідок 3): `a(b − c) = ab − ac`. -/
theorem mul_sub_of_distrib (a b c : K) : a * (b - c) = a * b - a * c := by
  rw [sub_eq_add_neg, mul_add, mul_neg_of_distrib, ← sub_eq_add_neg]

/-- Вправа: `(−a)(−b) = ab`. -/
theorem neg_mul_neg_of_distrib (a b : K) : -a * -b = a * b := by
  rw [neg_mul_of_distrib, mul_neg_of_distrib, neg_neg]

end Consequences

/-- Одиниця єдина (с. 19): `1 = 1 · 1' = 1'`. -/
theorem one_unique {K : Type*} [Mul K] (e e' : K) (he : ∀ a, e * a = a ∧ a * e = a)
    (he' : ∀ a, e' * a = a ∧ a * e' = a) : e = e' := by
  rw [← (he' e).2, (he e').1]

/-- Зауваження 1 (с. 19): якщо `1 = 0`, кільце складається з нуля. -/
theorem eq_zero_of_one_eq_zero {K : Type*} [NonAssocRing K] (h : (1 : K) = 0) (a : K) : a = 0 := by
  rw [← mul_one a, h, mul_zero]

/-- Обернений в асоціативному кільці з одиницею єдиний (с. 20). -/
theorem inverse_unique {K : Type*} [Monoid K] {a b c : K} (hb : b * a = 1) (hc : a * c = 1) :
    b = c :=
  left_inv_eq_right_inv hb hc

/-- У полі немає дільників нуля (с. 20): множимо `ab = 0` на `a⁻¹`. -/
theorem field_no_zero_divisors {F : Type*} [Field F] {a b : F} (h : a * b = 0) :
    a = 0 ∨ b = 0 := by
  by_cases ha : a = 0
  · exact Or.inl ha
  · right
    calc b = a⁻¹ * (a * b) := by rw [← mul_assoc, inv_mul_cancel₀ ha, one_mul]
      _ = 0 := by rw [h, mul_zero]

/-- Скорочення в кільці без дільників нуля (с. 20): `ac = bc`, `c ≠ 0` ⇒ `a = b`. -/
theorem cancel {K : Type*} [Ring K] [NoZeroDivisors K] {a b c : K} (hc : c ≠ 0)
    (h : a * c = b * c) : a = b := by
  have : (a - b) * c = 0 := by rw [sub_mul, h, sub_self]
  rcases mul_eq_zero.mp this with h1 | h1
  · exact sub_eq_zero.mp h1
  · exact absurd h1 hc

/-- ℤ не поле: 2 не має оберненого. -/
theorem two_not_unit_int : ¬∃ b : ℤ, 2 * b = 1 := by
  rintro ⟨b, hb⟩
  omega

/-- Задача 2 Вінберга: поле з двох елементів існує. -/
example : IsField (ZMod 2) := (ZMod.instField 2).toIsField

/-- Приклад 5: у кільці функцій на двоточковій множині є дільники нуля. -/
theorem functions_zero_divisors :
    ∃ f g : Fin 2 → ℤ, f ≠ 0 ∧ g ≠ 0 ∧ f * g = 0 :=
  ⟨![1, 0], ![0, 1], by decide, by decide, by decide⟩

/-- ℤ/12: 2 · 6 = 0 — дільники нуля, тож не поле. -/
theorem zmod12_zero_divisors : (2 : ZMod 12) * 6 = 0 ∧ (2 : ZMod 12) ≠ 0 ∧ (6 : ZMod 12) ≠ 0 := by
  decide

/-- Задача 1 нотатки: у ℤ/12 рівно 4 оборотні. -/
theorem zmod12_units : Fintype.card (ZMod 12)ˣ = 4 := by
  rw [ZMod.card_units_eq_totient]
  decide

section Boolean

variable {R : Type*} [Ring R] (h : ∀ x : R, x * x = x)
include h

/-- Задача 2 нотатки: у кільці з `x² = x` маємо `a + a = 0`. -/
theorem bool_add_self (a : R) : a + a = 0 := by
  have h1 := h (a + a)
  simp only [add_mul, mul_add, h a] at h1
  have : a + a + (a + a) = a + a + 0 := by rw [add_zero]; exact h1
  exact add_left_cancel this

/-- …і воно комутативне: `ab + ba = 0`, а `−x = x`. -/
theorem bool_comm (a b : R) : a * b = b * a := by
  have h1 := h (a + b)
  simp only [add_mul, mul_add, h a, h b] at h1
  have h2 : a * b + b * a = 0 := by
    have : a + b + (a * b + b * a) = a + b + 0 :=
      calc a + b + (a * b + b * a) = a + b * a + (a * b + b) := by abel
        _ = a + b := h1
        _ = a + b + 0 := (add_zero _).symm
    exact add_left_cancel this
  have h3 : b * a + b * a = 0 := bool_add_self h (b * a)
  calc a * b = a * b + (b * a + b * a) := by rw [h3, add_zero]
    _ = a * b + b * a + b * a := by abel
    _ = b * a := by rw [h2, zero_add]

end Boolean

/-- Задача 5 Вінберга: ℚ не має підполів, відмінних від себе. -/
theorem rat_subfield_eq_top (L : Subfield ℚ) : L = ⊤ := by
  ext q
  simp only [Subfield.mem_top, iff_true]
  rw [← Rat.num_div_den q]
  exact L.div_mem (intCast_mem L q.num) (natCast_mem L q.den)

/-- Задача 5 нотатки: `3 + 2√2` оборотний у ℤ[√2], обернений — `3 − 2√2`. -/
theorem zsqrt2_unit : (⟨3, 2⟩ : ℤ√2) * ⟨3, -2⟩ = 1 := by
  ext <;> rfl

/-- …і `1 + √2` теж: `(1 + √2)(−1 + √2) = 1`. -/
theorem zsqrt2_fundamental : (⟨1, 1⟩ : ℤ√2) * ⟨-1, 1⟩ = 1 := by
  ext <;> rfl

/-- Задача 6 нотатки: у `M₂(𝔽₂)` є ненульова нільпотентна матриця й дільники нуля. -/
theorem mat2_nilpotent : (!![0, 1; 0, 0] : Matrix (Fin 2) (Fin 2) (ZMod 2)) ^ 2 = 0 := by
  decide

theorem mat2_noncomm :
    (!![1, 1; 0, 1] : Matrix (Fin 2) (Fin 2) (ZMod 2)) * !![1, 0; 1, 1] ≠
      !![1, 0; 1, 1] * !![1, 1; 0, 1] := by
  decide

/-- Застосування: дуальні числа — `ε² = 0`, але `ε ≠ 0`. -/
theorem dual_eps_sq : (DualNumber.eps : DualNumber ℝ) * DualNumber.eps = 0 ∧
    (DualNumber.eps : DualNumber ℝ) ≠ 0 :=
  ⟨DualNumber.eps_mul_eps, fun h => by simpa using congrArg TrivSqZeroExt.snd h⟩

end Atlas.Al0103
