import Mathlib

/-!
# Вінберг, гл. 5 §5 — евклідів простір

* пропозиція 1 (Коші — Буняковський) і випадок рівності: `cauchy_bunyakovsky`, `cb_eq_iff`;
* теорема 1 (`det G ≥ 0`, `= 0` ⇔ залежність): `gram_det_nonneg`, `gram_det_ne_zero_iff`;
* означення 4 (ортогональна матриця): `orthogonal_iff`;
* розклад (27) і проєкція: `isCompl_orthogonal`; процес ортогоналізації (30): `gramSchmidt_orth`,
  `gramSchmidt_span`;
* теорема 2 (найближча точка): `projection_minimal`, `nearest_iff_orth`;
* теорема 6 (ізоморфізм просторів однакової розмірності): `iso`, `iso_inner`.
-/

namespace Atlas.Al0505

open Module InnerProductSpace
open scoped RealInnerProductSpace

variable {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E]

/-- Пропозиція 1, (22): `|(x, y)| ≤ |x||y|`. -/
theorem cauchy_bunyakovsky (x y : E) : |⟪x, y⟫| ≤ ‖x‖ * ‖y‖ :=
  abs_real_inner_le_norm x y

/-- Пропозиція 1: рівність ⇔ вектори пропорційні (тут — `|cos| = 1`). -/
theorem cb_eq_iff (x y : E) :
    |⟪x, y⟫ / (‖x‖ * ‖y‖)| = 1 ↔ x ≠ 0 ∧ ∃ r : ℝ, r ≠ 0 ∧ y = r • x :=
  abs_real_inner_div_norm_mul_norm_eq_one_iff x y

/-- Теорема 1: `det G(a₁, …, a_k) ≥ 0`. -/
theorem gram_det_nonneg {n : Type*} [Fintype n] [DecidableEq n] (v : n → E) :
    0 ≤ (Matrix.gram ℝ v).det :=
  (Matrix.posSemidef_gram ℝ v).det_nonneg

/-- Теорема 1: `det G ≠ 0` ⇔ вектори лінійно незалежні. -/
theorem gram_det_ne_zero_iff {n : Type*} [Fintype n] [DecidableEq n] {v : n → E} :
    (Matrix.gram ℝ v).det ≠ 0 ↔ LinearIndependent ℝ v :=
  Matrix.det_gram_ne_zero_iff_linearIndependent

/-- Означення 4, (26): `C ∈ O(n)` ⇔ `C Cᵀ = E`. -/
theorem orthogonal_iff {n : Type*} [Fintype n] [DecidableEq n] {C : Matrix n n ℝ} :
    C ∈ Matrix.orthogonalGroup n ℝ ↔ C * C.transpose = 1 :=
  Matrix.mem_orthogonalGroup_iff n ℝ

/-- (27): `V = U ⊕ U^⊥` для скінченновимірного `U`. -/
theorem isCompl_orthogonal (U : Submodule ℝ E) [FiniteDimensional ℝ U] : IsCompl U Uᗮ :=
  Submodule.isCompl_orthogonal U

/-- (30): вектори процесу ортогоналізації попарно ортогональні. -/
theorem gramSchmidt_orth {ι : Type*} [LinearOrder ι] [LocallyFiniteOrderBot ι]
    [WellFoundedLT ι] (f : ι → E) {a b : ι} (h : a ≠ b) :
    ⟪gramSchmidt ℝ f a, gramSchmidt ℝ f b⟫ = 0 :=
  gramSchmidt_orthogonal ℝ f h

/-- (30): процес не змінює лінійної оболонки. -/
theorem gramSchmidt_span {ι : Type*} [LinearOrder ι] [LocallyFiniteOrderBot ι]
    [WellFoundedLT ι] (f : ι → E) :
    Submodule.span ℝ (Set.range (gramSchmidt ℝ f)) = Submodule.span ℝ (Set.range f) :=
  span_gramSchmidt ℝ f

/-- Теорема 2: `|x − pr_U x| = inf_{y ∈ U} |x − y|`. -/
theorem projection_minimal (U : Submodule ℝ E) [FiniteDimensional ℝ U] (x : E) :
    ‖x - U.starProjection x‖ = ⨅ y : U, ‖x - y‖ :=
  Submodule.starProjection_minimal x

/-- Теорема 2: `y ∈ U` — найближча до `x` ⇔ `x − y ⊥ U`. -/
theorem nearest_iff_orth (U : Submodule ℝ E) {x y : E} (hy : y ∈ U) :
    ‖x - y‖ = ⨅ w : U, ‖x - w‖ ↔ ∀ w ∈ U, ⟪x - y, w⟫ = 0 :=
  U.norm_eq_iInf_iff_real_inner_eq_zero hy

variable {F : Type*} [NormedAddCommGroup F] [InnerProductSpace ℝ F]
  [FiniteDimensional ℝ E] [FiniteDimensional ℝ F]

/-- Теорема 6: евклідові простори однакової розмірності ізоморфні (ортонормований базис ↦
ортонормований базис). -/
noncomputable def iso (h : finrank ℝ E = finrank ℝ F) : E ≃ₗᵢ[ℝ] F :=
  (stdOrthonormalBasis ℝ E).equiv (stdOrthonormalBasis ℝ F) (finCongr h)

theorem iso_inner (h : finrank ℝ E = finrank ℝ F) (a b : E) :
    ⟪iso h a, iso h b⟫ = ⟪a, b⟫ :=
  (iso h).inner_map_map a b

end Atlas.Al0505
