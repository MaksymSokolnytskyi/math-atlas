import Mathlib

/-!
Вінберг, «Курс алгебры», гл. 3 §5 — теорія подільності в евклідових кільцях.
Нотатка: vault/algebra/03-polynomials/03.05-euclidean-rings/
-/

namespace Atlas.Al0305

/-- Теорема 1: НСД існує й лінійно виражається: `d = a u + b v` (алгоритм Евкліда). -/
theorem bezout {R : Type*} [EuclideanDomain R] [DecidableEq R] (a b : R) :
    EuclideanDomain.gcd a b = a * EuclideanDomain.gcdA a b + b * EuclideanDomain.gcdB a b :=
  EuclideanDomain.gcd_eq_gcd_ab a b

/-- Лема 1: простий (= незвідний) елемент, що ділить добуток, ділить один із множників. -/
theorem lemma1 {R : Type*} [EuclideanDomain R] {p a b : R} (hp : Irreducible p)
    (h : p ∣ a * b) : p ∣ a ∨ p ∣ b :=
  (UniqueFactorizationMonoid.irreducible_iff_prime.mp hp).dvd_or_dvd h

/-- Теорема 2: розклад на прості множники єдиний з точністю до порядку й асоційованості. -/
theorem unique_factorization {R : Type*} [EuclideanDomain R] {f g : Multiset R}
    (hf : ∀ x ∈ f, Irreducible x) (hg : ∀ x ∈ g, Irreducible x) (h : Associated f.prod g.prod) :
    Multiset.Rel Associated f g :=
  UniqueFactorizationMonoid.factors_unique hf hg h

/-- Приклад 1: гауссові цілі — евклідове кільце, отже кільце з однозначним розкладом. -/
theorem gaussian_ufd : UniqueFactorizationMonoid GaussianInt :=
  inferInstance

/-- Задача 2 б): `c ∣ ab`, `(b, c) = 1` ⇒ `c ∣ a`. -/
theorem problem2b {R : Type*} [CommRing R] {a b c : R} (hbc : IsCoprime c b) (h : c ∣ b * a) :
    c ∣ a :=
  hbc.dvd_of_dvd_mul_left h

/-- Задача 3: `(a, b)·[a, b] ∼ ab`. -/
theorem problem3 {R : Type*} [EuclideanDomain R] [GCDMonoid R] (a b : R) :
    Associated (gcd a b * lcm a b) (a * b) :=
  gcd_mul_lcm a b

/-- Задача 4: 5 = (2 + i)(2 − i) і 2 = −i(1 + i)² у ℤ[i]. -/
theorem five_splits : (5 : GaussianInt) = ⟨2, 1⟩ * ⟨2, -1⟩ := by decide

theorem two_ramifies : (2 : GaussianInt) = ⟨0, -1⟩ * ⟨1, 1⟩ ^ 2 := by decide

/-- Задача 4: 3 лишається простим у ℤ[i] (бо 3 ≡ 3 mod 4). -/
theorem three_inert : Prime (3 : GaussianInt) := by
  have : Fact (Nat.Prime 3) := ⟨by norm_num⟩
  exact_mod_cast (GaussianInt.prime_iff_mod_four_eq_three_of_nat_prime 3).mpr (by norm_num)

/-- Простих чисел нескінченно багато (міркування Евкліда). -/
theorem infinite_primes (n : ℕ) : ∃ p, n ≤ p ∧ p.Prime :=
  Nat.exists_infinite_primes n

end Atlas.Al0305
