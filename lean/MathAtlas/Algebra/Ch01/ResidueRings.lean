import Mathlib

/-!
Вінберг, «Курс алгебры», гл. 1 §5 — кільця лишків.
Нотатка: vault/algebra/01-structures/01.05-residue-rings/al.01.05 Residue rings.md

У mathlib `ZMod n` — це ℤₙ; конгруенції — `Int.ModEq` (`a ≡ b [ZMOD n]`); характеристика — клас
`CharP R p`.
-/

namespace Atlas.Al0105

/-- Відношення порівнянності узгоджене з додаванням (с. 30–31). -/
theorem congr_add {n a a' b b' : ℤ} (ha : a ≡ a' [ZMOD n]) (hb : b ≡ b' [ZMOD n]) :
    a + b ≡ a' + b' [ZMOD n] :=
  ha.add hb

/-- … і з множенням. -/
theorem congr_mul {n a a' b b' : ℤ} (ha : a ≡ a' [ZMOD n]) (hb : b ≡ b' [ZMOD n]) :
    a * b ≡ a' * b' [ZMOD n] :=
  ha.mul hb

/-- `[a]ₙ = 0` ⟺ `n ∣ a`: клас нуля — кратні `n`. -/
theorem class_zero_iff (a : ℤ) (n : ℕ) : (a : ZMod n) = 0 ↔ (n : ℤ) ∣ a :=
  ZMod.intCast_zmod_eq_zero_iff_dvd a n

/-- Теорема 1, частина 2): для простого `p` кільце `ℤₚ` — поле. -/
noncomputable example (p : ℕ) [Fact p.Prime] : Field (ZMod p) := inferInstance

/-- Теорема 1, частина 1): для складеного `n = kl` є дільники нуля, тож `ℤₙ` — не поле. -/
theorem zero_divisors_of_composite {k l : ℕ} : ((k : ZMod (k * l)) * (l : ZMod (k * l))) = 0 := by
  rw [← Nat.cast_mul, ZMod.natCast_self]

/-- Приклад: `ℤ₄` — не поле, бо `[2]·[2] = 0` при `[2] ≠ 0`. -/
theorem zmod4_not_domain : (2 : ZMod 4) * 2 = 0 ∧ (2 : ZMod 4) ≠ 0 := by decide

/-- Задача 1: `[k]ₙ` оборотний ⟺ `gcd(k, n) = 1`. -/
theorem unit_iff_coprime (k n : ℕ) : IsUnit (k : ZMod n) ↔ k.Coprime n :=
  ZMod.isUnit_iff_coprime k n

/-- Приклад 6: у `ℤ₅` елементи 2 і 3 взаємно обернені, 4 обернений сам собі. -/
theorem zmod5_inverses : (2 : ZMod 5) * 3 = 1 ∧ (4 : ZMod 5) * 4 = 1 := by decide

/-- Приклад 7: `2¹⁰⁰ ≡ 1 (mod 125)` і `2¹⁰⁰ ≡ 376 (mod 1000)`. -/
theorem two_pow_100 : (2 : ZMod 125) ^ 100 = 1 ∧ (2 : ZMod 1000) ^ 100 = 376 := by decide

/-- Характеристика `ℤₙ` дорівнює `n`. -/
theorem char_zmod (n : ℕ) : CharP (ZMod n) n := ZMod.charP n

/-- Характеристика скінченного кільця без дільників нуля — просте число (с. 33). -/
theorem char_prime (R : Type*) [Ring R] [NoZeroDivisors R] [Nontrivial R] [Finite R] (p : ℕ)
    [CharP R p] : p.Prime :=
  CharP.char_is_prime R p

/-- «Мрія першокурсника»: `(a + b)ᵖ = aᵖ + bᵖ` у характеристиці `p` (с. 33). -/
theorem freshman_dream {R : Type*} [CommRing R] (p : ℕ) [Fact p.Prime] [CharP R p] (a b : R) :
    (a + b) ^ p = a ^ p + b ^ p :=
  add_pow_char a b p

/-- Задача 2 (мала теорема Ферма): `aᵖ = a` у `ℤₚ`. -/
theorem fermat (p : ℕ) [Fact p.Prime] (a : ZMod p) : a ^ p = a :=
  ZMod.pow_card a

/-- Теорема Ейлера: для оборотних `a` у `ℤₙ` маємо `a^φ(n) = 1`. -/
theorem euler (n : ℕ) (a : (ZMod n)ˣ) : a ^ n.totient = 1 :=
  ZMod.pow_totient a

/-- Теорема Вільсона: `(p − 1)! ≡ −1 (mod p)`. -/
theorem wilson (p : ℕ) [Fact p.Prime] : ((p - 1).factorial : ZMod p) = -1 :=
  ZMod.wilsons_lemma p

/-- Приклад 8: корені `x² + x − 1` у `ℤ₁₁` — це 3 і 7. -/
theorem example8 : (3 : ZMod 11) ^ 2 + 3 - 1 = 0 ∧ (7 : ZMod 11) ^ 2 + 7 - 1 = 0 := by decide

/-- Китайська теорема про лишки: `ℤ_{mn} ≅ ℤₘ × ℤₙ` для взаємно простих `m, n`. -/
noncomputable def crt {m n : ℕ} (h : m.Coprime n) : ZMod (m * n) ≃+* ZMod m × ZMod n :=
  ZMod.chineseRemainder h

end Atlas.Al0105
