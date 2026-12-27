import Mathlib

/-!
# al.10.07 Основна теорема теорії Галуа (Вінберг, гл. 10 §7, с. 471–478)

* формули (16), (17), теорема 1; нормальні підгрупи; теорема 2 (необхідність);
* приклад 5: `8x³ − 6x − 1` для трисекції `60°` не має раціональних коренів — див. al.09.05;
* задачі: згин паперу; норма з поля 256 у поле 16.
-/

open Module Polynomial IntermediateField

namespace Atlas.Al1007

variable {K L : Type*} [Field K] [Field L] [Algebra K L] [FiniteDimensional K L]

/-- Формула (16): `|G_P| = dim_P L`. -/
theorem card_fixing [IsGalois K L] (P : IntermediateField K L) :
    Nat.card P.fixingSubgroup = finrank P L :=
  IsGalois.card_fixingSubgroup_eq_finrank P

/-- Формула (17): `dim L над L^H = |H|`. -/
theorem finrank_fixed (H : Subgroup (L ≃ₐ[K] L)) :
    finrank (fixedField H) L = Nat.card H :=
  finrank_fixedField_eq_card H

/-- Теорема 1: дві відповідності взаємно обернені. -/
theorem correspondence [IsGalois K L] :
    (∀ P : IntermediateField K L, fixedField P.fixingSubgroup = P) ∧
      ∀ H : Subgroup (L ≃ₐ[K] L), (fixedField H).fixingSubgroup = H :=
  ⟨fun P => IsGalois.fixedField_fixingSubgroup P, fun H => fixingSubgroup_fixedField H⟩

/-- Теорема 1: нормальній підгрупі відповідає розширення Галуа. -/
theorem normal_galois [IsGalois K L] (H : Subgroup (L ≃ₐ[K] L)) [H.Normal] :
    IsGalois K (fixedField H) :=
  inferInstance

/-- Теорема 2, необхідність: корінь у радикалах — група розв'язна. -/
theorem radicals_solvable {F E : Type*} [Field F] [CharZero F] [Field E] [Algebra F E] {x : E}
    (hx : x ∈ solvableByRad F E) {q : F[X]} (hq : Irreducible q) (h0 : aeval x q = 0) :
    Group.IsSolvable q.Gal :=
  isSolvable_gal_of_irreducible hx hq h0

/-- Задача 3: згин `y = tx − t²` кладе точку `(−2, −2)` на пряму `x = 0` рівно тоді,
коли `t³ + t² − 2t − 1 = 0` (рівняння для `2 cos(2π/7)`). -/
theorem fold (t : ℝ) :
    -2 - 2 * (t * (-2) - (-2) - t ^ 2) / (t ^ 2 + 1) * t = 0 ↔
      t ^ 3 + t ^ 2 - 2 * t - 1 = 0 := by
  have h : t ^ 2 + 1 ≠ 0 := by positivity
  constructor
  · intro e
    field_simp at e
    linarith
  · intro e
    field_simp
    linarith

/-- Задача 4: норма `a·a¹⁶` лежить у підполі з 16 елементів, якщо `a²⁵⁶ = a`. -/
theorem norm_mem {F : Type*} [Field F] (a : F) (h : a ^ 256 = a) :
    (a * a ^ 16) ^ 16 = a * a ^ 16 := by
  calc (a * a ^ 16) ^ 16 = a ^ 16 * a ^ 256 := by ring
    _ = a * a ^ 16 := by rw [h]; ring

end Atlas.Al1007
