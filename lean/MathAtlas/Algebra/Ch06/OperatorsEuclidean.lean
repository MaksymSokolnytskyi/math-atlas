/-
Вінберг, гл. 6 §3: лінійні оператори в евклідовому (ермітовому) просторі — спряжений оператор (20),
пропозиція 1 (ортогональне доповнення до інваріантного підпростору інваріантне), теорема 1
(ортонормований базис з власних векторів симетричного оператора), наслідок 1 (власні підпростори
ортогональні), власні значення ермітового оператора дійсні, ортогональний ⇔ зберігає довжини
(тотожність поляризації), дискримінант (a − c)² + 4b², приклад 4 (група O₂).
-/
import Mathlib

namespace Atlas.Al0603

open Module.End LinearMap

variable {𝕜 E : Type*} [RCLike 𝕜] [NormedAddCommGroup E] [InnerProductSpace 𝕜 E]
  [FiniteDimensional 𝕜 E]

local notation "⟪" x ", " y "⟫" => @inner 𝕜 _ _ x y

/-- (20): спряжений оператор, `(𝒜* x, y) = (x, 𝒜 y)`. -/
theorem adjoint_def (A : E →ₗ[𝕜] E) (x y : E) : ⟪adjoint A x, y⟫ = ⟪x, A y⟫ :=
  LinearMap.adjoint_inner_left A y x

omit [FiniteDimensional 𝕜 E] in
/-- Пропозиція 1 (симетричний випадок): ортогональне доповнення до інваріантного підпростору
інваріантне. -/
theorem prop1 {T : Module.End 𝕜 E} (hT : T.IsSymmetric) {U : Submodule 𝕜 E}
    (hU : U ∈ T.invtSubmodule) : Uᗮ ∈ T.invtSubmodule :=
  hT.orthogonalComplement_mem_invtSubmodule hU

/-- Теорема 1: для симетричного оператора існує ортонормований базис з власних векторів. -/
theorem thm1 {T : Module.End 𝕜 E} (hT : T.IsSymmetric) {n : ℕ} (hn : Module.finrank 𝕜 E = n)
    (i : Fin n) :
    T (hT.eigenvectorBasis hn i) = (hT.eigenvalues hn i : 𝕜) • hT.eigenvectorBasis hn i :=
  hT.apply_eigenvectorBasis hn i

omit [FiniteDimensional 𝕜 E] in
/-- Наслідок 1: власні підпростори симетричного оператора попарно ортогональні. -/
theorem cor1 {T : Module.End 𝕜 E} (hT : T.IsSymmetric) :
    OrthogonalFamily 𝕜 (fun μ => eigenspace T μ) fun μ => (eigenspace T μ).subtypeₗᵢ :=
  hT.orthogonalFamily_eigenspaces

omit [FiniteDimensional 𝕜 E] in
/-- с. 256: власні значення ермітового (самоспряженого) оператора дійсні. -/
theorem hermitian_real {T : Module.End 𝕜 E} (hT : T.IsSymmetric) {μ : 𝕜} (hμ : T.HasEigenvalue μ) :
    starRingEnd 𝕜 μ = μ :=
  hT.conj_eigenvalue_eq_self hμ

/-- (21): оператор зберігає скалярний добуток ⇔ зберігає довжини (через поляризацію). -/
theorem orthogonal_iff_isometry {F : Type*} [NormedAddCommGroup F] [InnerProductSpace ℝ F]
    (A : F →ₗ[ℝ] F) : (∀ x y, inner ℝ (A x) (A y) = inner ℝ x y) ↔ ∀ x, ‖A x‖ = ‖x‖ := by
  constructor
  · intro h x
    have := h x x
    rw [real_inner_self_eq_norm_sq, real_inner_self_eq_norm_sq] at this
    exact (pow_left_inj₀ (norm_nonneg _) (norm_nonneg _) two_ne_zero).mp this
  · intro h x y
    rw [real_inner_eq_norm_add_mul_self_sub_norm_mul_self_sub_norm_mul_self_div_two,
      real_inner_eq_norm_add_mul_self_sub_norm_mul_self_sub_norm_mul_self_div_two, ← map_add,
      h, h, h]

/-- Доведення теореми 1 у розмірності 2: дискримінант `t² − (a + c)t + (ac − b²)` невід'ємний. -/
theorem discriminant_nonneg (a b c : ℝ) : 0 ≤ (a + c) ^ 2 - 4 * (a * c - b ^ 2) := by
  have : (a + c) ^ 2 - 4 * (a * c - b ^ 2) = (a - c) ^ 2 + 4 * b ^ 2 := by ring
  rw [this]; positivity

/-- Поворот на кут `α` і відбиття відносно прямої під кутом `β` (приклад 4). -/
noncomputable def rot (α : ℝ) : Matrix (Fin 2) (Fin 2) ℝ :=
  !![Real.cos α, -Real.sin α; Real.sin α, Real.cos α]

noncomputable def refl (β : ℝ) : Matrix (Fin 2) (Fin 2) ℝ :=
  !![Real.cos (2 * β), Real.sin (2 * β); Real.sin (2 * β), -Real.cos (2 * β)]

/-- Приклад 4: `s_α s_β = s_{α+β}`. -/
theorem rot_mul_rot (α β : ℝ) : rot α * rot β = rot (α + β) := by
  ext i j; fin_cases i <;> fin_cases j <;>
    simp [rot, Matrix.mul_apply, Fin.sum_univ_two, Real.cos_add, Real.sin_add] <;> ring

/-- Приклад 4: `r_α r_β = s_{2(α−β)}` — добуток двох відбиттів є поворотом на подвоєний кут. -/
theorem refl_mul_refl (α β : ℝ) : refl α * refl β = rot (2 * (α - β)) := by
  have e : 2 * (α - β) = 2 * α - 2 * β := by ring
  ext i j; fin_cases i <;> fin_cases j <;>
    simp [refl, rot, e, Matrix.mul_apply, Fin.sum_univ_two, Real.cos_sub, Real.sin_sub] <;> ring

/-- Приклад 4: `s_α r_β = r_{β+α/2}`. -/
theorem rot_mul_refl (α β : ℝ) : rot α * refl β = refl (β + α / 2) := by
  have e : 2 * (β + α / 2) = α + 2 * β := by ring
  ext i j; fin_cases i <;> fin_cases j <;>
    simp [refl, rot, e, Matrix.mul_apply, Fin.sum_univ_two, Real.cos_add, Real.sin_add] <;> ring

end Atlas.Al0603
