import Mathlib

/-!
# Вінберг, гл. 4 §3 — циклічні групи

* формула (7): `zpow_add'`;
* пропозиція 1: `pow_eq_one_iff_dvd`, `pow_eq_pow_iff`; наслідок (8): `card_zpowers`;
* приклад 2: `sigma_order` (σ = (2637)(158) має порядок 12);
* задача 2: `arctan_34_power_ne` ((4 + 3i)ⁿ ≠ 5ⁿ у ℤ[i]);
* приклад 5: `example5_cube`, `example5_order`;
* пропозиція 2 (9): `order_pow`;
* теорема 1: `cyclic_iso_zmod`; теорема 2: `subgroup_cyclic`; вправа: `sum_totient`.
-/

namespace Atlas.Al0403

variable {G : Type*} [Group G]

/-- Формула (7): gᵏ gˡ = gᵏ⁺ˡ для всіх цілих k, l. -/
theorem zpow_add' (g : G) (k l : ℤ) : g ^ k * g ^ l = g ^ (k + l) :=
  (zpow_add g k l).symm

/-- Пропозиція 1, п. 1: gᵐ = e ⟺ ord g ∣ m. -/
theorem pow_eq_one_iff_dvd (g : G) (m : ℕ) : g ^ m = 1 ↔ orderOf g ∣ m :=
  orderOf_dvd_iff_pow_eq_one.symm

/-- Пропозиція 1, п. 2: gᵏ = gˡ ⟺ k ≡ l (mod ord g). -/
theorem pow_eq_pow_iff (g : G) (k l : ℕ) : g ^ k = g ^ l ↔ k ≡ l [MOD orderOf g] :=
  pow_eq_pow_iff_modEq

/-- Наслідок (8): |⟨g⟩| = ord g. -/
theorem card_zpowers (g : G) : Nat.card (Subgroup.zpowers g) = orderOf g :=
  Nat.card_zpowers g

/-- Приклад 2: σ = (1 5 8)(2 6 3 7) (нумерація з нуля: (0 4 7)(1 5 2 6)) має порядок 12. -/
def sigma : Equiv.Perm (Fin 8) :=
  List.formPerm [0, 4, 7] * List.formPerm [1, 5, 2, 6]

set_option maxRecDepth 20000 in
theorem sigma_order : orderOf sigma = 12 := by
  rw [orderOf_eq_iff (by norm_num)]
  refine ⟨by decide, ?_⟩
  intro m hm hm0
  interval_cases m <;> decide

/-- Пропозиція 2, формула (9): ord gᵏ = n / (n, k). -/
theorem order_pow [Finite G] (g : G) (k : ℕ) :
    orderOf (g ^ k) = orderOf g / Nat.gcd (orderOf g) k :=
  orderOf_pow g

/-- Приклад 5: A = [[0, −1], [1, 1]], A³ = −E. -/
theorem example5_cube :
    (!![0, -1; 1, 1] : Matrix (Fin 2) (Fin 2) ℤ) ^ 3 = -1 := by
  ext i j
  fin_cases i <;> fin_cases j <;> simp [pow_succ, Matrix.mul_apply, Fin.sum_univ_two]

/-- Приклад 5: ord A = 6 (у моноїді цілих матриць). -/
theorem example5_order : orderOf (!![0, -1; 1, 1] : Matrix (Fin 2) (Fin 2) ℤ) = 6 := by
  have h3 := example5_cube
  rw [orderOf_eq_iff (by norm_num)]
  refine ⟨by rw [show 6 = 3 * 2 from rfl, pow_mul, h3]; simp, ?_⟩
  intro m hm hm0
  interval_cases m
  · intro h
    have := congrFun (congrFun h 0) 0
    simp at this
  · intro h
    have := congrFun (congrFun h 0) 0
    simp [sq, Matrix.mul_apply, Fin.sum_univ_two] at this
  · rw [h3]
    intro h
    have := congrFun (congrFun h 0) 0
    simp at this
  · intro h
    rw [show 4 = 3 + 1 from rfl, pow_succ, h3] at h
    have := congrFun (congrFun h 0) 0
    simp at this
  · intro h
    rw [show 5 = 3 + 2 from rfl, pow_add, h3] at h
    have := congrFun (congrFun h 0) 1
    simp [sq, Matrix.mul_apply, Fin.sum_univ_two] at this

/-- Гомоморфізм ℤ[i] → 𝔽₅, i ↦ 3 (бо 3² = −1 у 𝔽₅). -/
def toF5 : GaussianInt →+* ZMod 5 :=
  Zsqrtd.lift ⟨3, by decide⟩

/-- Задача 2: (4 + 3i)ⁿ ≠ 5ⁿ, тож c = (4 + 3i)/5 має нескінченний порядок і
arctg(3/4) несумірний з π. -/
theorem arctan_34_power_ne (n : ℕ) (hn : 0 < n) :
    (⟨4, 3⟩ : GaussianInt) ^ n ≠ 5 ^ n := by
  intro h
  have := congrArg toF5 h
  simp only [map_pow] at this
  have h1 : toF5 ⟨4, 3⟩ = 3 := by
    simp [toF5, Zsqrtd.lift]
    decide
  have h2 : toF5 5 = 0 := by
    simp [toF5]
    decide
  rw [h1, h2, zero_pow hn.ne'] at this
  have h3 : (3 : ZMod 5) ≠ 0 := by decide
  have hp : Fact (Nat.Prime 5) := ⟨by norm_num⟩
  exact absurd this (pow_ne_zero n h3)

/-- Теорема 1: скінченна циклічна група порядку n ізоморфна ℤₙ. -/
theorem cyclic_iso_zmod [IsCyclic G] [Finite G] :
    Nonempty (G ≃* Multiplicative (ZMod (Nat.card G))) := by
  have : NeZero (Nat.card G) := ⟨Nat.card_pos.ne'⟩
  exact ⟨mulEquivOfCyclicCardEq (by simp)⟩

/-- Теорема 2, п. 1: підгрупа циклічної групи циклічна. -/
theorem subgroup_cyclic [IsCyclic G] (H : Subgroup G) : IsCyclic H :=
  inferInstance

/-- Наслідок теореми 2 (вправа 5): ∑_{d | n} φ(d) = n. -/
theorem sum_totient (n : ℕ) : ∑ d ∈ n.divisors, d.totient = n :=
  Nat.sum_totient n

end Atlas.Al0403
