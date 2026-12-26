import Mathlib

/-!
# al.08.03 Симетрична алгебра (Вінберг, гл. 8 §3, с. 353–360)

* `S(V)` комутативна, а лінійне відображення `V → A` у комутативну алгебру єдиним чином
  продовжується до гомоморфізму (`lift_apply`, `lift_unique`);
* `S(V) ≅ K[u₁, …, uₙ]` (`equivPolynomials`);
* (48)–(49): поляризація при `p = 2` і `p = 3` (`polarization_two`, `polarization_three`);
* зауваження 1: у характеристиці 2 поляризації немає (`no_polarization_char_two`);
* (53): слід симетричного квадрата для матриць 2×2 (`trace_sym_square`);
* (51): перманент матриці з одиниць (`permanent_ones`).
-/

namespace Atlas.Al0803

variable {K V : Type*} [Field K] [AddCommGroup V] [Module K V]

/-- Симетрична алгебра комутативна. -/
theorem vee_comm (a b : SymmetricAlgebra K V) : a * b = b * a :=
  mul_comm a b

/-- Універсальність `S(V)`: продовження існує. -/
theorem lift_apply {A : Type*} [CommRing A] [Algebra K A] (f : V →ₗ[K] A) (v : V) :
    SymmetricAlgebra.lift f (SymmetricAlgebra.ι K V v) = f v :=
  SymmetricAlgebra.lift_ι_apply f v

/-- Універсальність `S(V)`: продовження єдине. -/
theorem lift_unique {A : Type*} [CommRing A] [Algebra K A] (F G : SymmetricAlgebra K V →ₐ[K] A)
    (h : ∀ v, F (SymmetricAlgebra.ι K V v) = G (SymmetricAlgebra.ι K V v)) : F = G :=
  SymmetricAlgebra.algHom_ext (LinearMap.ext h)

/-- Базис `V` ототожнює `S(V)` з алгеброю многочленів (с. 356). -/
noncomputable def equivPolynomials {n : ℕ} (b : Module.Basis (Fin n) K V) :
    SymmetricAlgebra K V ≃ₐ[K] MvPolynomial (Fin n) K :=
  SymmetricAlgebra.equivMvPolynomial b

/-- Поляризація при `p = 2`: `2α(x, y) = f(x + y) − f(x) − f(y)`. -/
theorem polarization_two (α : V →ₗ[K] V →ₗ[K] K) (h : ∀ x y, α x y = α y x) (x y : V) :
    2 * α x y = α (x + y) (x + y) - α x x - α y y := by
  simp only [map_add, LinearMap.add_apply]
  rw [h y x]
  ring

/-- Поляризація при `p = 3`: сума за підмножинами `{x, y, z}` зі знаками. -/
theorem polarization_three (α : V →ₗ[K] V →ₗ[K] V →ₗ[K] K)
    (h₁ : ∀ x y z, α x y z = α y x z) (h₂ : ∀ x y z, α x y z = α x z y) (x y z : V) :
    6 * α x y z =
      α (x + y + z) (x + y + z) (x + y + z) - α (x + y) (x + y) (x + y)
        - α (x + z) (x + z) (x + z) - α (y + z) (y + z) (y + z)
        + α x x x + α y y y + α z z z := by
  simp only [map_add, LinearMap.add_apply]
  linear_combination 3 * h₂ x y z + 2 * h₁ x y z + h₂ y x z + 2 * h₁ x z y + h₂ z x y

/-- Зауваження 1: над `𝔽₂` функція `x₁x₂` не має вигляду `α(x, x)` із симетричною `α`. -/
theorem no_polarization_char_two :
    ¬ ∃ a b c : ZMod 2, ∀ x y : ZMod 2, a * x * x + b * x * y + b * y * x + c * y * y = x * y := by
  decide

/-- (53) для матриці `(a b; c d)`: слід `S²𝒜` у базисі `e₁∨e₁, e₁∨e₂, e₂∨e₂`. -/
theorem trace_sym_square (a b c d : K) (h2 : (2 : K) ≠ 0) :
    a ^ 2 + (a * d + b * c) + d ^ 2 =
      ((!![a, b; c, d]).trace ^ 2 + (!![a, b; c, d] * !![a, b; c, d]).trace) / 2 := by
  rw [eq_div_iff h2]
  simp only [Matrix.trace_fin_two, Matrix.mul_fin_two, Matrix.of_apply, Matrix.cons_val',
    Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val_fin_one]
  ring

/-- Перманент матриці з одиниць дорівнює `n!`. -/
theorem permanent_ones (n : ℕ) :
    (Matrix.of fun _ _ : Fin n => (1 : ℤ)).permanent = n.factorial := by
  simp [Matrix.permanent, Fintype.card_perm]

end Atlas.Al0803
