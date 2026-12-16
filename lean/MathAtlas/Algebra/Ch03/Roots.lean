import Mathlib

/-!
Вінберг, «Курс алгебры», гл. 3 §2 — загальні властивості коренів многочленів.
Нотатка: vault/algebra/03-polynomials/03.02-roots/
-/

namespace Atlas.Al0302

open Polynomial

variable {K : Type*} [Field K]

/-- Теорема 1: `c` — корінь ⇔ `x − c ∣ f`. -/
theorem root_iff_dvd (f : K[X]) (c : K) : f.IsRoot c ↔ X - C c ∣ f :=
  dvd_iff_isRoot.symm

/-- Теореми 2–3: коренів з урахуванням кратностей не більше за степінь. -/
theorem card_roots_le (f : K[X]) : f.roots.card ≤ f.natDegree :=
  card_roots' f

/-- Теорема 3, випадок рівності: рівно тоді, коли `f` розкладається на лінійні множники. -/
theorem card_roots_eq_iff (f : K[X]) : f.roots.card = f.natDegree ↔ f.Splits :=
  splits_iff_card_roots.symm

/-- Кратність через подільність: `(x − c)ⁿ ∣ f` ⇔ `n ≤ кратності`. -/
theorem multiplicity_iff {f : K[X]} (hf : f ≠ 0) (c : K) (n : ℕ) :
    n ≤ rootMultiplicity c f ↔ (X - C c) ^ n ∣ f :=
  le_rootMultiplicity_iff hf

/-- Формули Вієта: коефіцієнт `Π (x − cᵢ)` при `xᵏ` — `(−1)^{n−k} σ_{n−k}`. -/
theorem vieta (s : Multiset K) {k : ℕ} (hk : k ≤ Multiset.card s) :
    (s.map fun t => X - C t).prod.coeff k = (-1) ^ (Multiset.card s - k) * s.esymm (Multiset.card s - k) :=
  Multiset.prod_X_sub_C_coeff s hk

/-- Приклад 2. -/
theorem example2 :
    ((X - C (1 : ℚ)) ^ 2 * (X - C 2) * (X - C 3) : ℚ[X]) =
      X ^ 4 - C 7 * X ^ 3 + C 17 * X ^ 2 - C 17 * X + C 6 := by
  simp only [map_ofNat, map_one]
  ring

/-- Приклад 1: `cos (2π/5) = (√5 − 1)/4`. -/
theorem example1 : Real.cos (2 * Real.pi / 5) = (Real.sqrt 5 - 1) / 4 := by
  have h : 2 * Real.pi / 5 = 2 * (Real.pi / 5) := by ring
  rw [h, Real.cos_two_mul, Real.cos_pi_div_five]
  have h5 : Real.sqrt 5 ^ 2 = 5 := Real.sq_sqrt (by norm_num)
  nlinarith [h5]

/-- Пропозиція 1: правило Лейбніца і `D xⁿ = n xⁿ⁻¹`. -/
theorem leibniz (f g : K[X]) : derivative (f * g) = derivative f * g + f * derivative g :=
  derivative_mul

theorem deriv_pow (n : ℕ) : derivative (X ^ n : K[X]) = C (n : K) * X ^ (n - 1) :=
  derivative_X_pow n

/-- Наслідок теореми 4 (char 0): k-кратний корінь — щонайменше (k−1)-кратний корінь похідної. -/
theorem multiplicity_derivative [CharZero K] (f : K[X]) (c : K) :
    rootMultiplicity c f - 1 ≤ rootMultiplicity c (derivative f) :=
  rootMultiplicity_sub_one_le_derivative_rootMultiplicity f c

/-- Зауваження 3: у характеристиці `p` похідна `xᵖ` нульова. -/
theorem deriv_frobenius (p : ℕ) [Fact p.Prime] : derivative (X ^ p : (ZMod p)[X]) = 0 := by
  rw [derivative_X_pow, ZMod.natCast_self, map_zero, zero_mul]

/-- Задача 1 (теорема Вільсона). -/
theorem wilson (p : ℕ) [Fact p.Prime] : ((p - 1).factorial : ZMod p) = -1 :=
  ZMod.wilsons_lemma p

end Atlas.Al0302
