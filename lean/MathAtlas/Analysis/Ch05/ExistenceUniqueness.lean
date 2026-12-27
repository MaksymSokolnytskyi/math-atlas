import Mathlib

/-!
# an.05.02 Теореми існування та єдиності (Шварц, т. 2, гл. V §2, с. 8–37)

* теорема 2: розв'язки з однаковим значенням у точці збігаються (`solution_unique`);
* (V, 2; 36): апріорна оцінка — нерівність Гронуолла (`a_priori`);
* зауваження 1: `y' = 3|y|^(2/3)` має два різні розв'язки з `y(0) = 0` (`not_unique`);
* (V, 2; 17)–(18): `1/(x − c)` — розв'язок `y' = −y²` (`blow_up_solution`);
* теорема 8₂: поле Ойї дотичне до сфери (`oja_tangent`).
-/

open Set
open scoped NNReal

namespace Atlas.An0502

variable {F : Type*} [NormedAddCommGroup F] [NormedSpace ℝ F]

/-- Теорема 2 для глобально ліпшицевого поля: розв'язки, рівні в точці `x₀`, збігаються. -/
theorem solution_unique {L : ℝ → F → F} {k : ℝ≥0} (hL : ∀ x, LipschitzWith k (L x))
    {f g : ℝ → F} {x₀ : ℝ} (hf : ∀ x, HasDerivAt f (L x (f x)) x)
    (hg : ∀ x, HasDerivAt g (L x (g x)) x) (h : f x₀ = g x₀) : f = g :=
  ODE_solution_unique_univ (s := fun _ => univ) (fun x => (hL x).lipschitzOnWith)
    (fun x => ⟨hf x, mem_univ _⟩) (fun x => ⟨hg x, mem_univ _⟩) h

/-- (V, 2; 36): якщо `‖f'‖ ≤ μ‖f‖ + ν`, то `‖f(x)‖ ≤ (‖y₀‖ + ν/μ)e^{μ(x−x₀)} − ν/μ`. -/
theorem a_priori {f f' : ℝ → F} {μ ν x₀ b : ℝ} (hμ : μ ≠ 0)
    (hf : ∀ x ∈ Icc x₀ b, HasDerivAt f (f' x) x)
    (bound : ∀ x ∈ Icc x₀ b, ‖f' x‖ ≤ μ * ‖f x‖ + ν) :
    ∀ x ∈ Icc x₀ b, ‖f x‖ ≤ (‖f x₀‖ + ν / μ) * Real.exp (μ * (x - x₀)) - ν / μ := by
  intro x hx
  have h := norm_le_gronwallBound_of_norm_deriv_right_le
    (fun t ht => (hf t ht).continuousAt.continuousWithinAt)
    (fun t ht => (hf t (Ico_subset_Icc_self ht)).hasDerivWithinAt) le_rfl
    (fun t ht => bound t (Ico_subset_Icc_self ht)) x hx
  rw [gronwallBound_of_K_ne_0 hμ] at h
  calc ‖f x‖ ≤ _ := h
    _ = _ := by ring

/-- `|x³|^(2/3) = x²`. -/
theorem rpow_cube (x : ℝ) : |x ^ 3| ^ (2 / 3 : ℝ) = x ^ 2 := by
  rw [abs_pow, ← Real.rpow_natCast, ← Real.rpow_mul (abs_nonneg x)]
  norm_num

/-- Зауваження 1: без умови Ліпшиця єдиності немає. -/
theorem not_unique : ∃ f g : ℝ → ℝ, f ≠ g ∧ f 0 = 0 ∧ g 0 = 0 ∧
    (∀ x, HasDerivAt f (3 * |f x| ^ (2 / 3 : ℝ)) x) ∧
      ∀ x, HasDerivAt g (3 * |g x| ^ (2 / 3 : ℝ)) x := by
  refine ⟨fun _ => 0, fun x => x ^ 3, fun h => ?_, rfl, by norm_num, fun x => ?_, fun x => ?_⟩
  · have := congrFun h 1
    norm_num at this
  · have h0 : (3 : ℝ) * |(0 : ℝ)| ^ (2 / 3 : ℝ) = 0 := by
      rw [abs_zero, Real.zero_rpow (by norm_num), mul_zero]
    rw [h0]
    exact hasDerivAt_const x 0
  · rw [rpow_cube]
    simpa using hasDerivAt_pow 3 x

/-- (V, 2; 18): `1/(x − c)` задовольняє `y' = −y²` скрізь, крім `x = c`. -/
theorem blow_up_solution (c x : ℝ) (h : x ≠ c) :
    HasDerivAt (fun t => (t - c)⁻¹) (-((x - c)⁻¹) ^ 2) x := by
  have h' : x - c ≠ 0 := sub_ne_zero.mpr h
  have h1 : HasDerivAt (fun t => t - c) 1 x := (hasDerivAt_id x).sub_const c
  have h2 : HasDerivAt (fun t => (t - c)⁻¹) (-1 / (x - c) ^ 2) x := h1.inv h'
  convert h2 using 1
  rw [inv_pow, neg_div, one_div]

/-- Поле `x ↦ 𝒜x − (𝒜x, x)x` у точках одиничної сфери ортогональне до радіуса. -/
theorem oja_tangent {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E]
    (A : E → E) (x : E) (hx : ‖x‖ = 1) : inner ℝ (A x - inner ℝ (A x) x • x) x = 0 := by
  rw [inner_sub_left, real_inner_smul_left, real_inner_self_eq_norm_sq, hx]
  ring

end Atlas.An0502
