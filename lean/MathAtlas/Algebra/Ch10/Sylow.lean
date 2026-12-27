import Mathlib

/-!
# al.10.04 Теореми Силова (Вінберг, гл. 10 §4, с. 458–461)

* лічба за модулем `p`: `fixed_points`; `p`-групи: `centre`, `solvable`, `square_order`;
* теореми 2–4: `existence`, `contained`, `conjugate`, `count`, `count_divides`;
* приклад 2: `order_45`; задачі нотатки: `brackets`, `two_squares`.
-/

namespace Atlas.Al1004

variable {G : Type*} [Group G] {p : ℕ} [Fact p.Prime]

theorem fixed_points (hG : IsPGroup p G) (X : Type*) [MulAction G X] [Finite X] :
    Nat.card X ≡ Nat.card (MulAction.fixedPoints G X) [MOD p] :=
  hG.card_modEq_card_fixedPoints X

theorem centre [Finite G] [Nontrivial G] (hG : IsPGroup p G) : Nontrivial (Subgroup.center G) :=
  hG.center_nontrivial

theorem solvable [Finite G] (hG : IsPGroup p G) : Group.IsSolvable G := by
  have := hG.isNilpotent
  infer_instance

theorem square_order (h : Nat.card G = p ^ 2) (a b : G) : a * b = b * a :=
  (IsPGroup.isMulCommutative_of_card_eq_prime_sq h).is_comm.comm a b

theorem existence [Finite G] {n : ℕ} (h : p ^ n ∣ Nat.card G) :
    ∃ H : Subgroup G, Nat.card H = p ^ n :=
  Sylow.exists_subgroup_card_pow_prime p h

theorem contained {H : Subgroup G} (hH : IsPGroup p H) : ∃ S : Sylow p G, H ≤ S :=
  hH.exists_le_sylow

theorem conjugate [Finite G] (S T : Sylow p G) : ∃ g : G, g • S = T :=
  MulAction.exists_smul_eq G S T

theorem count [Finite G] : Nat.card (Sylow p G) ≡ 1 [MOD p] := card_sylow_modEq_one p G

theorem count_divides [Finite G] (S : Sylow p G) : Nat.card (Sylow p G) ∣ (S : Subgroup G).index :=
  S.card_dvd_index

/-- Порядок 45: обидві кількості дорівнюють одиниці. -/
theorem order_45 (a b : ℕ) (ha : a ∣ 5) (ha' : a ≡ 1 [MOD 3]) (hb : b ∣ 9) (hb' : b ≡ 1 [MOD 5]) :
    a = 1 ∧ b = 1 := by
  have h1 : a ≤ 5 := Nat.le_of_dvd (by norm_num) ha
  have h2 : b ≤ 9 := Nat.le_of_dvd (by norm_num) hb
  unfold Nat.ModEq at ha' hb'
  constructor
  · interval_cases a <;> omega
  · interval_cases b <;> omega

theorem brackets : Nat.factorial 8 / 2 ^ 7 = 315 := by decide

theorem two_squares (h : p % 4 ≠ 3) : ∃ a b : ℕ, a ^ 2 + b ^ 2 = p := Nat.Prime.sq_add_sq h

end Atlas.Al1004
