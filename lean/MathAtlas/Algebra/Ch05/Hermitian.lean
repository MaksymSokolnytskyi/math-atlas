/-
Вінберг, «Курс алгебры», гл. 5 §6 (с. 230–233): ермітові простори.

Конвенція mathlib збігається з вінберговою: `⟪x, y⟫` антилінійний за першим аргументом і лінійний
за другим, тож формула проєкції `pr_U x = Σ (eᵢ, x)/(eᵢ, eᵢ) eᵢ` переходить у mathlib дослівно.
-/
import Mathlib

open Matrix InnerProductSpace
open scoped ComplexConjugate

namespace Atlas.Al0506

variable {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℂ E]

local notation "⟪" x ", " y "⟫" => @inner ℂ E _ x y

/-- Означення 1: антилінійність за першим аргументом, `α(λx, y) = λ̄ α(x, y)`. -/
theorem sesq_left (c : ℂ) (x y : E) : ⟪c • x, y⟫ = conj c * ⟪x, y⟫ :=
  inner_smul_left x y c

/-- Ермітовість скалярного добутку: `(y, x) = conj (x, y)`. -/
theorem hermitian (x y : E) : ⟪y, x⟫ = conj ⟪x, y⟫ :=
  (inner_conj_symm (𝕜 := ℂ) y x).symm

/-- Поляризація (с. 231): скалярний добуток відновлюється з норми. -/
theorem polarization (x y : E) :
    ⟪x, y⟫ = ((‖x + y‖ : ℂ) ^ 2 - (‖x - y‖ : ℂ) ^ 2 +
      ((‖x - Complex.I • y‖ : ℂ) ^ 2 - (‖x + Complex.I • y‖ : ℂ) ^ 2) * Complex.I) / 4 :=
  inner_eq_sum_norm_sq_div_four x y

/-- Нерівність Коші — Буняковського в ермітовому просторі. -/
theorem cauchy_bunyakovsky (x y : E) : ‖⟪x, y⟫‖ ≤ ‖x‖ * ‖y‖ :=
  norm_inner_le_norm x y

omit [InnerProductSpace ℂ E] in
/-- Нерівність трикутника. -/
theorem triangle (x y : E) : ‖x + y‖ ≤ ‖x‖ + ‖y‖ :=
  norm_add_le x y

/-- `det A* = conj (det A)` — звідси визначник ермітової матриці дійсний. -/
theorem det_star {n : Type*} [Fintype n] [DecidableEq n] (A : Matrix n n ℂ) :
    (Aᴴ).det = star A.det :=
  det_conjTranspose A

/-- Визначник ермітової матриці дійсний. -/
theorem det_hermitian_real {n : Type*} [Fintype n] [DecidableEq n] {A : Matrix n n ℂ}
    (h : A.IsHermitian) : conj A.det = A.det := by
  have := det_conjTranspose A
  rw [h.eq] at this
  exact this.symm

/-- Унітарність двома способами (задача 1): `C*C = E ⇔ CC* = E`. -/
theorem unitary_iff {n : Type*} [Fintype n] [DecidableEq n] (C : Matrix n n ℂ) :
    star C * C = 1 ↔ C * star C = 1 :=
  mul_eq_one_comm

/-- `|det C| = 1` для унітарної матриці. -/
theorem det_unitary {n : Type*} [Fintype n] [DecidableEq n] {C : Matrix n n ℂ}
    (h : C ∈ Matrix.unitaryGroup n ℂ) : ‖C.det‖ = 1 :=
  CStarRing.norm_of_mem_unitary (Matrix.det_of_mem_unitary h)

/-- `V = U ⊕ U⊥`. -/
theorem isCompl_orthogonal (U : Submodule ℂ E) [U.HasOrthogonalProjection] : IsCompl U Uᗮ :=
  Submodule.isCompl_orthogonal U

/-- Проєкція на пряму: `pr x = (e, x)/(e, e) · e` — саме в такому порядку аргументів. -/
theorem projection_line [CompleteSpace E] (e x : E) :
    (ℂ ∙ e).starProjection x = (⟪e, x⟫ / ((‖e‖ ^ 2 : ℝ) : ℂ)) • e :=
  Submodule.starProjection_singleton ℂ x

end Atlas.Al0506
