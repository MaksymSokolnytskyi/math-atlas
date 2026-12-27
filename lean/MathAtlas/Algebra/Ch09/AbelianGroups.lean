import Mathlib

/-!
# al.09.01 Скінченнопороджені абелеві групи (Вінберг, гл. 9 §1, с. 372–386)

* теорема 2: ціла матриця має цілу обернену ⇔ її визначник ±1 (`basis_iff_det`);
* пропозиція 2 — китайська теорема про остачі (`crt`), контрприклад `not_crt`;
* теорема 6, існування (`structure_theorem`); теорема 7 (`units_cyclic`);
* приклад 1: `2 cos α ∈ ℤ` лишає п'ять значень (`crystal_values`).
-/

namespace Atlas.Al0901

/-- Теорема 2: `(e)C` — базис ⇔ `det C = ±1`. -/
theorem basis_iff_det {n : ℕ} (C : Matrix (Fin n) (Fin n) ℤ) :
    IsUnit C ↔ C.det = 1 ∨ C.det = -1 := by
  rw [Matrix.isUnit_iff_isUnit_det, Int.isUnit_iff]

/-- Пропозиція 2: `ℤ_{mn} ≅ ℤ_m ⊕ ℤ_n` для взаємно простих `m, n`. -/
theorem crt {m n : ℕ} (h : Nat.Coprime m n) : Nonempty (ZMod (m * n) ≃+ ZMod m × ZMod n) :=
  ⟨(ZMod.chineseRemainder h).toAddEquiv⟩

/-- Без взаємної простоти — ні: у `ℤ₂ ⊕ ℤ₂` кожен елемент подвоєний дає нуль, а в `ℤ₄` — ні. -/
theorem not_crt : IsEmpty (ZMod 4 ≃+ ZMod 2 × ZMod 2) := by
  refine ⟨fun e => ?_⟩
  have h2 : ∀ x : ZMod 2 × ZMod 2, x + x = 0 := by decide
  have h : (1 : ZMod 4) + 1 = 0 := e.injective (by rw [map_add, map_zero]; exact h2 _)
  exact absurd h (by decide)

/-- Теорема 6 (існування): скінченнопороджена абелева група — сума `ℤⁿ` і примарних циклічних. -/
theorem structure_theorem (A : Type) [AddCommGroup A] [IsAddFG A] :
    ∃ (n : ℕ) (ι : Type) (_ : Fintype ι) (p : ι → ℕ) (_ : ∀ i, (p i).Prime) (e : ι → ℕ),
      Nonempty (A ≃+ (Fin n →₀ ℤ) × DirectSum ι fun i => ZMod (p i ^ e i)) :=
  AddCommGroup.equiv_free_prod_directSum_zmod A

/-- Теорема 7: скінченна підгрупа мультиплікативної групи поля циклічна. -/
theorem units_cyclic {K : Type*} [Field K] (G : Subgroup Kˣ) [Finite G] : IsCyclic G :=
  inferInstance

/-- Приклад 1: якщо `2c` ціле і `|c| ≤ 1` (`c = cos α`), то `2c ∈ {−2, −1, 0, 1, 2}`. -/
theorem crystal_values {c : ℝ} {k : ℤ} (h : 2 * c = k) (hc : |c| ≤ 1) :
    k = -2 ∨ k = -1 ∨ k = 0 ∨ k = 1 ∨ k = 2 := by
  obtain ⟨h1, h2⟩ := abs_le.mp hc
  have a : (-2 : ℝ) ≤ k := by linarith
  have b : (k : ℝ) ≤ 2 := by linarith
  have a' : -2 ≤ k := by exact_mod_cast a
  have b' : k ≤ 2 := by exact_mod_cast b
  omega

end Atlas.Al0901
