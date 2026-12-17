import Mathlib

/-!
# Вінберг, гл. 4 §5 — розбиття на суміжні класи

* (13): `left_congr_iff` (g₁H = g₂H ⟺ g₁⁻¹g₂ ∈ H);
* теорема 1 (Лагранж): `lagrange`; наслідки 2–4: `order_dvd_card`, `prime_card_cyclic`,
  `pow_card_eq_one''`; приклад 6: `fermat`, `euler`;
* теорема 2: `orbit_equiv_cosets`; (15): `orbit_stabilizer`; задача 1: `stabilizer_conj`;
* нормальні підгрупи: `index_two_normal`; фактогрупа: `quotient_mk_mul`; задача 4: `quotient_cyclic`;
* лема Бернсайда (задача 1 нотатки): `burnside`.
-/

namespace Atlas.Al0405

open MulAction

variable {G : Type*} [Group G]

/-- (13): g₁ ≡ g₂ (mod H) ⟺ g₁⁻¹ g₂ ∈ H ⟺ g₁H = g₂H. -/
theorem left_congr_iff (H : Subgroup G) (g₁ g₂ : G) :
    (g₁ : G ⧸ H) = g₂ ↔ g₁⁻¹ * g₂ ∈ H :=
  QuotientGroup.eq

/-- Теорема 1 (Лагранж): |G| = |G : H| · |H|. -/
theorem lagrange (H : Subgroup G) : Nat.card G = H.index * Nat.card H := by
  rw [mul_comm]; exact H.card_mul_index.symm

/-- Наслідок 2: порядок елемента ділить порядок групи. -/
theorem order_dvd_card [Fintype G] (g : G) : orderOf g ∣ Fintype.card G := orderOf_dvd_card

/-- Наслідок 3: група простого порядку циклічна. -/
theorem prime_card_cyclic {p : ℕ} [Fact p.Prime] (h : Nat.card G = p) : IsCyclic G :=
  isCyclic_of_prime_card h

/-- Наслідок 4: g^|G| = e. -/
theorem pow_card_eq_one'' [Fintype G] (g : G) : g ^ Fintype.card G = 1 := pow_card_eq_one

/-- Приклад 6: мала теорема Ферма в ℤₚ. -/
theorem fermat {p : ℕ} [Fact p.Prime] {a : ZMod p} (ha : a ≠ 0) : a ^ (p - 1) = 1 :=
  ZMod.pow_card_sub_one_eq_one ha

/-- Приклад 6: теорема Ейлера — a^φ(n) = 1 у групі (ℤₙ)*. -/
theorem euler {n : ℕ} (x : (ZMod n)ˣ) : x ^ Nat.totient n = 1 := ZMod.pow_totient x

section Action

variable {X : Type*} [MulAction G X]

/-- Теорема 2: орбіта Gx у бієкції з G/Gₓ. -/
noncomputable def orbit_equiv_cosets (x : X) : orbit G x ≃ G ⧸ stabilizer G x :=
  orbitEquivQuotientStabilizer G x

/-- (15): |G| = |Gx| · |Gₓ|. -/
theorem orbit_stabilizer [Fintype G] (x : X) [Fintype (orbit G x)] [Fintype (stabilizer G x)] :
    Fintype.card (orbit G x) * Fintype.card (stabilizer G x) = Fintype.card G :=
  card_orbit_mul_card_stabilizer_eq_card_group G x

/-- Задача 1: G_{gx} = g Gₓ g⁻¹. -/
theorem stabilizer_conj (g : G) (x : X) :
    stabilizer G (g • x) = (stabilizer G x).map (MulAut.conj g).toMonoidHom :=
  stabilizer_smul_eq_stabilizer_map_conj g x

/-- Лема Бернсайда: Σ_g |Fix g| = (кількість орбіт) · |G|. -/
theorem burnside [Fintype G] [∀ g : G, Fintype (fixedBy X g)] [Fintype (Quotient (orbitRel G X))] :
    (∑ g : G, Fintype.card (fixedBy X g)) = Fintype.card (Quotient (orbitRel G X)) * Fintype.card G :=
  sum_card_fixedBy_eq_card_orbits_mul_card_group G X

end Action

/-- Підгрупа індексу 2 нормальна (вправа 3). -/
theorem index_two_normal (H : Subgroup G) (h : H.index = 2) : H.Normal :=
  Subgroup.normal_of_index_eq_two h

/-- Фактогрупа: (g₁H)(g₂H) = g₁g₂H. -/
theorem quotient_mk_mul (N : Subgroup G) [N.Normal] (a b : G) :
    ((a * b : G) : G ⧸ N) = (a : G ⧸ N) * b :=
  QuotientGroup.mk_mul N a b

/-- Задача 4: факторгрупа циклічної групи циклічна. -/
theorem quotient_cyclic [IsCyclic G] (N : Subgroup G) [N.Normal] : IsCyclic (G ⧸ N) :=
  isCyclic_of_surjective (QuotientGroup.mk' N) (QuotientGroup.mk'_surjective N)

end Atlas.Al0405
