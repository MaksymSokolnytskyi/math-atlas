/-
Вінберг, гл. 6 §1: матриця лінійного оператора, формула (5) A′ = C⁻¹AC, добуток операторів ↔
добуток матриць, визначник оператора не залежить від базису, оборотність ⇔ Ker = 0 (скінченна
розмірність), приклад 1 і приклад 6 (ліве множення в ℂ).
-/
import Mathlib

namespace Atlas.Al0601

open Matrix

variable {K V ι : Type*} [Field K] [AddCommGroup V] [Module K V] [Fintype ι] [DecidableEq ι]

/-- (4): `Y = AX` — координати образу дорівнюють матриці, помноженій на координати. -/
theorem coords_image (b : Module.Basis ι K V) (f : V →ₗ[K] V) (x : V) :
    LinearMap.toMatrix b b f *ᵥ b.repr x = b.repr (f x) :=
  LinearMap.toMatrix_mulVec_repr b b f x

/-- (5): у новому базисі `b'` матриця дорівнює `C⁻¹AC`, де `C = b.toMatrix b'` — матриця переходу
(у mathlib `b'.toMatrix b` — обернена до неї). -/
theorem change_of_basis (b b' : Module.Basis ι K V) (f : V →ₗ[K] V) :
    b'.toMatrix b * LinearMap.toMatrix b b f * b.toMatrix b' = LinearMap.toMatrix b' b' f :=
  basis_toMatrix_mul_linearMap_toMatrix_mul_basis_toMatrix b' b b' b f

/-- Матриця переходу і обернена до неї: `C⁻¹ = b'.toMatrix b`. -/
theorem transition_inverse (b b' : Module.Basis ι K V) :
    b'.toMatrix b * b.toMatrix b' = 1 :=
  Module.Basis.toMatrix_mul_toMatrix_flip b' b

/-- С. 240: матриця добутку операторів — добуток матриць у тому самому базисі. -/
theorem matrix_mul (b : Module.Basis ι K V) (f g : V →ₗ[K] V) :
    LinearMap.toMatrix b b (f * g) = LinearMap.toMatrix b b f * LinearMap.toMatrix b b g :=
  LinearMap.toMatrix_mul b f g

/-- С. 240: визначник матриці оператора не залежить від базису — це `det 𝒜`. -/
theorem det_independent (b b' : Module.Basis ι K V) (f : V →ₗ[K] V) :
    (LinearMap.toMatrix b b f).det = (LinearMap.toMatrix b' b' f).det := by
  rw [LinearMap.det_toMatrix, LinearMap.det_toMatrix]

/-- С. 240: у скінченновимірному просторі `Ker 𝒜 = 0 ⇔ Im 𝒜 = V`. -/
theorem injective_iff_surjective [FiniteDimensional K V] (f : V →ₗ[K] V) :
    Function.Injective f ↔ Function.Surjective f :=
  LinearMap.injective_iff_surjective

/-- Означення 3: обмеження оператора на інваріантний підпростір — оператор у підпросторі. -/
theorem restrict_apply (f : V →ₗ[K] V) (U : Submodule K V) (hU : ∀ u ∈ U, f u ∈ U) (u : U) :
    (f.restrict hU u : V) = f u :=
  rfl

/-- Приклад 1: поворот на π/2 у базисі `e′₁ = 2e₂, e′₂ = e₁ − e₂` має матрицю `[[−1, 1], [−2, 1]]`. -/
theorem example1 :
    !![(1 : ℚ) / 2, 1 / 2; 1, 0] * !![0, -1; 1, 0] * !![0, 1; 2, -1] = !![-1, 1; -2, 1] := by
  simp only [mul_fin_two]
  norm_num

/-- …і `C⁻¹` справді обернена до `C`. -/
theorem example1_inverse : !![(1 : ℚ) / 2, 1 / 2; 1, 0] * !![0, 1; 2, -1] = 1 := by
  rw [mul_fin_two, one_fin_two]
  norm_num

/-- Приклад 6: ліве множення на `a + bi` у базисі `{1, i}`: стовпці `(a, b)` і `(−b, a)`. -/
theorem example6 (a b : ℝ) :
    (⟨a, b⟩ : ℂ) * 1 = ⟨a, b⟩ ∧ (⟨a, b⟩ : ℂ) * Complex.I = ⟨-b, a⟩ := by
  constructor
  · simp
  · apply Complex.ext <;> simp

end Atlas.Al0601
