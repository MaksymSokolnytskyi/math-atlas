import Mathlib

/-!
# al.10.06 Розширення Галуа (Вінберг, гл. 10 §6, с. 465–471)

* речення 1, теорема 1, теорема 2; речення 2 і 3 (сепарабельність);
* приклад 3: степінь кругового поля;
* задачі: розклад третьої ітерації `x² − 2`; квадрати дискримінантів; локатор двох помилок.
-/

open Polynomial

namespace Atlas.Al1006

/-- Речення 1: автоморфізмів не більше, ніж вимір. -/
theorem aut_le (K L : Type*) [Field K] [Field L] [Algebra K L] [FiniteDimensional K L] :
    Nat.card (L ≃ₐ[K] L) ≤ Module.finrank K L := by
  classical
  rw [Nat.card_eq_fintype_card]
  exact AlgEquiv.card_le

/-- Теорема 1 (Артін): вимір над полем нерухомих елементів дорівнює порядку групи. -/
theorem artin (G L : Type*) [Group G] [Field L] [MulSemiringAction G L] [Fintype G]
    [FaithfulSMul G L] : Module.finrank (FixedPoints.subfield G L) L = Fintype.card G :=
  FixedPoints.finrank_eq_card G L

/-- Речення 2: сепарабельність — взаємна простота з похідною. -/
theorem separable_iff {K : Type*} [Field K] (f : K[X]) :
    f.Separable ↔ IsCoprime f (derivative f) :=
  Iff.rfl

/-- Речення 3 і випадок характеристики 0: над досконалим полем незвідне сепарабельне. -/
theorem perfect {K : Type*} [Field K] [PerfectField K] {f : K[X]} (h : Irreducible f) :
    f.Separable :=
  PerfectField.separable_of_irreducible h

/-- Теорема 2: поле розкладу сепарабельного многочлена — розширення Галуа. -/
theorem splitting_galois {K : Type*} [Field K] (f : K[X]) (h : f.Separable) :
    IsGalois K f.SplittingField :=
  IsGalois.of_separable_splitting_field h

/-- Приклад 3: круговий многочлен незвідний над `ℚ`, його степінь `φ(n)`. -/
theorem cyclotomic_degree (n : ℕ) (hn : 0 < n) :
    Irreducible (cyclotomic n ℚ) ∧ (cyclotomic n ℚ).natDegree = n.totient :=
  ⟨cyclotomic.irreducible_rat hn, natDegree_cyclotomic n ℚ⟩

/-- Задача 2: точки періоду 3 відображення `x ↦ x² − 2` — корені двох кубічних рівнянь. -/
theorem period_three (x : ℝ) :
    (((x ^ 2 - 2) ^ 2 - 2) ^ 2 - 2) - x =
      (x - 2) * (x + 1) * (x ^ 3 + x ^ 2 - 2 * x - 1) * (x ^ 3 - 3 * x + 1) := by
  ring

/-- Задача 3: дискримінанти `x⁵ + ax + b` для `(20, 16)` і `(−5, 12)` — квадрати. -/
theorem discriminants :
    256 * (20 : ℤ) ^ 5 + 3125 * 16 ^ 4 = 32000 ^ 2 ∧
      256 * (-5 : ℤ) ^ 5 + 3125 * 12 ^ 4 = 8000 ^ 2 := by
  norm_num

/-- Задача 4: добуток локаторів через два синдроми в характеристиці 2. -/
theorem locator {F : Type*} [Field F] [CharP F 2] (x y : F) :
    x ^ 3 + y ^ 3 = (x + y) ^ 3 + x * y * (x + y) := by
  have h : (2 : F) = 0 := CharTwo.two_eq_zero
  linear_combination (-2 * x * y * (x + y)) * h

end Atlas.Al1006
