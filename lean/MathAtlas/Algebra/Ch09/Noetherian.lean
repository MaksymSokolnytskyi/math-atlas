import Mathlib

/-!
# al.09.04 Нетерові кільця (Вінберг, гл. 9 §4, с. 403–407)

* означення 1: ланцюг ідеалів обривається (`chain_stabilizes`), ідеали скінченнопороджені (`ideal_fg`);
* пропозиція 1 (`quotient`), теорема 1 (`submodule_fg`);
* теорема 2 Гільберта і наслідок 1 (`hilbert_basis`, `hilbert_basis_many`), зауваження 2 (`finite_type`);
* пропозиція 2 (`maximal_iff_field`), теорема 3 (`radical_eq`);
* задачі нотатки: `circle_hyperbola`, `nodal_cubic`, `stokes_relation`.
-/

namespace Atlas.Al0904

variable {A : Type*} [CommRing A]

theorem chain_stabilizes [IsNoetherianRing A] (f : ℕ →o Ideal A) :
    ∃ n, ∀ m, n ≤ m → f n = f m :=
  monotone_stabilizes_iff_noetherian.mpr inferInstance f

theorem ideal_fg [IsNoetherianRing A] (I : Ideal A) : I.FG :=
  IsNoetherian.noetherian I

theorem quotient [IsNoetherianRing A] (I : Ideal A) : IsNoetherianRing (A ⧸ I) :=
  inferInstance

theorem submodule_fg [IsNoetherianRing A] {M : Type*} [AddCommGroup M] [Module A M]
    [Module.Finite A M] (N : Submodule A M) : N.FG :=
  IsNoetherian.noetherian N

theorem hilbert_basis [IsNoetherianRing A] : IsNoetherianRing (Polynomial A) :=
  inferInstance

theorem hilbert_basis_many [IsNoetherianRing A] (n : ℕ) :
    IsNoetherianRing (MvPolynomial (Fin n) A) :=
  inferInstance

theorem finite_type [Algebra.FiniteType ℤ A] : IsNoetherianRing A :=
  Algebra.FiniteType.isNoetherianRing ℤ A

theorem maximal_iff_field (I : Ideal A) : I.IsMaximal ↔ IsField (A ⧸ I) :=
  Ideal.Quotient.maximal_ideal_iff_isField_quotient I

theorem radical_eq : nilradical A = sInf {J : Ideal A | J.IsPrime} :=
  nilradical_eq_sInf A

/-- Задача 1: обидва многочлени базису Ґребнера лежать в ідеалі. -/
theorem circle_hyperbola {x y : A} (h₁ : x * y = 1) (h₂ : x ^ 2 + y ^ 2 = 4) :
    y ^ 4 - 4 * y ^ 2 + 1 = 0 ∧ x = 4 * y - y ^ 3 := by
  constructor
  · linear_combination y ^ 2 * h₂ - (x * y + 1) * h₁
  · linear_combination y * h₂ - x * h₁

/-- Задача 3. -/
theorem nodal_cubic (t : A) : (t ^ 3 - t) ^ 2 = (t ^ 2 - 1) ^ 3 + (t ^ 2 - 1) ^ 2 := by
  ring

/-- Задача 5: співвідношення між твірними кільця інваріантів. -/
theorem stokes_relation (q₁ p₁ q₂ p₂ : A) :
    (q₁ * q₂ + p₁ * p₂) ^ 2 + (q₁ * p₂ - q₂ * p₁) ^ 2 = (q₁ ^ 2 + p₁ ^ 2) * (q₂ ^ 2 + p₂ ^ 2) := by
  ring

end Atlas.Al0904
