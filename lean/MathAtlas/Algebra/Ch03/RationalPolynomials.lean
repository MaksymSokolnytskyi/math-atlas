import Mathlib

/-!
Вінберг, «Курс алгебры», гл. 3 §6 — многочлени з раціональними коефіцієнтами.
Нотатка: vault/algebra/03-polynomials/03.06-rational-polynomials/
-/

namespace Atlas.Al0306

open Polynomial

/-- Теорема 1: чисельник раціонального кореня ділить вільний член. -/
theorem num_dvd {f : ℤ[X]} {r : ℚ} (h : aeval r f = 0) :
    IsFractionRing.num ℤ r ∣ f.coeff 0 :=
  num_dvd_of_is_root h

/-- Теорема 1: знаменник раціонального кореня ділить старший коефіцієнт. -/
theorem den_dvd {f : ℤ[X]} {r : ℚ} (h : aeval r f = 0) :
    (IsFractionRing.den ℤ r : ℤ) ∣ f.leadingCoeff :=
  den_dvd_of_is_root h

/-- Наслідок: раціональний корінь нормованого цілочислового многочлена — цілий. -/
theorem monic_root_integer {f : ℤ[X]} (hf : f.Monic) {r : ℚ} (h : aeval r f = 0) :
    IsLocalization.IsInteger ℤ r :=
  isInteger_of_is_root_of_monic hf h

/-- Приклад 1: 3 і −1/2 — корені `2x⁴ − 7x³ + 4x² − 2x − 3`. -/
theorem example1 :
    (2 * 3 ^ 4 - 7 * 3 ^ 3 + 4 * 3 ^ 2 - 2 * 3 - 3 : ℚ) = 0 ∧
      (2 * (-1 / 2) ^ 4 - 7 * (-1 / 2) ^ 3 + 4 * (-1 / 2) ^ 2 - 2 * (-1 / 2) - 3 : ℚ) = 0 := by
  norm_num

/-- Теорема 2 (лема Гаусса): примітивний многочлен незвідний над ℤ ⇔ незвідний над ℚ. -/
theorem gauss_lemma {f : ℤ[X]} (hf : f.IsPrimitive) :
    Irreducible f ↔ Irreducible (f.map (algebraMap ℤ ℚ)) :=
  hf.irreducible_iff_irreducible_map_fraction_map

/-- Редукція за модулем p — гомоморфізм кілець: `[fg]ₚ = [f]ₚ[g]ₚ`. -/
theorem reduction_mul (p : ℕ) (f g : ℤ[X]) :
    (f * g).map (Int.castRingHom (ZMod p)) =
      f.map (Int.castRingHom (ZMod p)) * g.map (Int.castRingHom (ZMod p)) :=
  Polynomial.map_mul _

/-- Приклад 2: многочлен ділення кола на p частин незвідний над ℚ. -/
theorem cyclotomic_irreducible (p : ℕ) [Fact p.Prime] :
    Irreducible (∑ i ∈ Finset.range p, (X : ℚ[X]) ^ i) := by
  rw [← cyclotomic_prime ℚ p]
  exact cyclotomic.irreducible_rat (Fact.out : p.Prime).pos

/-- Задача 1: критерій Ейзенштейна. -/
theorem eisenstein {f : ℤ[X]} {P : Ideal ℤ} (hf : f.IsEisensteinAt P) (hP : P.IsPrime)
    (hprim : f.IsPrimitive) (hdeg : 0 < f.natDegree) : Irreducible f :=
  hf.irreducible hP hprim hdeg

end Atlas.Al0306
