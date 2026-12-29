import Mathlib

/-!
# Шабат, ч. 2, §16. Автоморфізми найпростіших областей

Зсуви, раунд мережі Фейстеля, пропущені значення прикладу Фату, порівняння вимірностей.
-/

namespace Atlas.Ca1116

/-- С. 541, (1): зсув на довільну функцію другої координати — бієкція. -/
theorem shear_bijective (φ : ℂ → ℂ) : Function.Bijective fun p : ℂ × ℂ => (p.1 + φ p.2, p.2) := by
  refine Function.bijective_iff_has_inverse.mpr ⟨fun p => (p.1 - φ p.2, p.2), ?_, ?_⟩ <;>
    intro p <;> simp

/-- Задача 1: раунд Фейстеля — бієкція за будь-якої функції `F`. -/
theorem feistel_bijective {n : ℕ} (F : BitVec n → BitVec n) :
    Function.Bijective fun p : BitVec n × BitVec n => (p.2, p.1 ^^^ F p.2) := by
  refine Function.bijective_iff_has_inverse.mpr ⟨fun p => (p.2 ^^^ F p.1, p.1), ?_, ?_⟩ <;>
    intro p <;> simp

/-- С. 543: точка `(1, 1)` нерухома для відображення (7), тому не є значенням. -/
theorem fixed_point : ((1 : ℂ) + 3 * 1 ^ 2) / 4 = 1 := by norm_num

/-- С. 543–544: крок, з якого випливає, що множина `E` пропущена. -/
theorem stays_large (a b : ℂ) (ha : 5 / 3 ≤ ‖a‖) (hb : ‖a‖ ≤ ‖b‖) :
    ‖b‖ ≤ ‖(a + 3 * b ^ 2) / 4‖ := by
  have h1 : 3 * ‖b‖ ^ 2 - ‖a‖ ≤ ‖a + 3 * b ^ 2‖ := by
    have h := norm_sub_norm_le (3 * b ^ 2) (-a)
    rw [norm_neg, sub_neg_eq_add, norm_mul, norm_pow, add_comm] at h
    simpa using h
  rw [norm_div]
  have h4 : ‖(4 : ℂ)‖ = 4 := by norm_num
  rw [h4, le_div_iff₀ (by norm_num)]
  nlinarith [norm_nonneg b]

/-- С. 551: вимірності груп кулі й полікруга збігаються лише при `n = 1`. -/
theorem dimensions (n : ℕ) (hn : 0 < n) : n ^ 2 + 2 * n = 3 * n ↔ n = 1 := by
  constructor
  · intro h
    nlinarith [Nat.pos_iff_ne_zero.mp hn, mul_self_nonneg (n - 1)]
  · rintro rfl
    norm_num

end Atlas.Ca1116
