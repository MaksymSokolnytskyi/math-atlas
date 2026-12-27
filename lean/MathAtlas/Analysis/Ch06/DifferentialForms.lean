import Mathlib

/-!
# an.06.03 Диференціальні форми в афінному просторі (Шварц, т. 2, гл. VI §3, с. 110–128)

* прообраз (VI, 3; 30) `pull`; теорема 14: `pull_add`, `pull_comp`, `pull_differential`;
* (VI, 3; 29) і полярні координати: `spherical_det`, `polar_det`;
* задачі нотатки: `area_form_polar`, `moving_charge_dx`, `action_angle`.
-/

namespace Atlas.An0603

variable {E₁ E₂ E₃ F : Type*} [NormedAddCommGroup E₁] [NormedSpace ℝ E₁]
  [NormedAddCommGroup E₂] [NormedSpace ℝ E₂] [NormedAddCommGroup E₃] [NormedSpace ℝ E₃]
  [NormedAddCommGroup F] [NormedSpace ℝ F] {p : ℕ}

/-- `(H*ω)(x)(X₁, …) = ω(H x)(H′(x) X₁, …)`. -/
noncomputable def pull (h : E₁ → E₂) (w : E₂ → E₂ [⋀^Fin p]→L[ℝ] F) (x : E₁) :
    E₁ [⋀^Fin p]→L[ℝ] F :=
  (w (h x)).compContinuousLinearMap (fderiv ℝ h x)

theorem pull_apply (h : E₁ → E₂) (w : E₂ → E₂ [⋀^Fin p]→L[ℝ] F) (x : E₁) (v : Fin p → E₁) :
    pull h w x v = w (h x) (fun i => fderiv ℝ h x (v i)) :=
  rfl

theorem pull_add (h : E₁ → E₂) (w₁ w₂ : E₂ → E₂ [⋀^Fin p]→L[ℝ] F) :
    pull h (w₁ + w₂) = pull h w₁ + pull h w₂ :=
  rfl

theorem pull_comp {h : E₁ → E₂} {k : E₂ → E₃} (w : E₃ → E₃ [⋀^Fin p]→L[ℝ] F) {x : E₁}
    (hk : DifferentiableAt ℝ k (h x)) (hh : DifferentiableAt ℝ h x) :
    pull (k ∘ h) w x = pull h (pull k w) x := by
  ext v
  simp only [pull_apply, fderiv_comp x hk hh, Function.comp_apply, ContinuousLinearMap.comp_apply]

/-- `H*(df) = d(f ∘ H)`; 1-форма — відображення в `E →L[ℝ] F`. -/
theorem pull_differential {h : E₁ → E₂} {f : E₂ → F} {x : E₁}
    (hf : DifferentiableAt ℝ f (h x)) (hh : DifferentiableAt ℝ h x) :
    (fderiv ℝ f (h x)).comp (fderiv ℝ h x) = fderiv ℝ (f ∘ h) x :=
  (fderiv_comp x hf hh).symm

theorem polar_det (r φ : ℝ) :
    Matrix.det !![Real.cos φ, -r * Real.sin φ; Real.sin φ, r * Real.cos φ] = r := by
  rw [Matrix.det_fin_two_of]
  linear_combination r * Real.sin_sq_add_cos_sq φ

theorem spherical_det (r θ φ : ℝ) :
    Matrix.det !![Real.sin θ * Real.cos φ, r * Real.cos θ * Real.cos φ, -r * Real.sin θ * Real.sin φ;
      Real.sin θ * Real.sin φ, r * Real.cos θ * Real.sin φ, r * Real.sin θ * Real.cos φ;
      Real.cos θ, -r * Real.sin θ, 0] = r ^ 2 * Real.sin θ := by
  simp only [Matrix.det_fin_three, Matrix.of_apply, Matrix.cons_val]
  linear_combination
    r ^ 2 * Real.sin θ * (Real.sin θ ^ 2 + Real.cos θ ^ 2) * Real.sin_sq_add_cos_sq φ +
      r ^ 2 * Real.sin θ * Real.sin_sq_add_cos_sq θ

/-- Задача 1: `x dy − y dx = r² dφ` на векторі `(a, b)` у координатах `(r, φ)`. -/
theorem area_form_polar (r φ a b : ℝ) :
    r * Real.cos φ * (Real.sin φ * a + r * Real.cos φ * b) -
      r * Real.sin φ * (Real.cos φ * a - r * Real.sin φ * b) = r ^ 2 * b := by
  linear_combination r ^ 2 * b * Real.sin_sq_add_cos_sq φ

/-- Задача 3: `dx′ ∧ dt′ = dx ∧ dt` на парі векторів `(a, s)`, `(b, t)`. -/
theorem moving_charge_dx (g v a s b t : ℝ) (hg : g ^ 2 * (1 - v ^ 2) = 1) :
    g * (a - v * s) * (g * (t - v * b)) - g * (b - v * t) * (g * (s - v * a)) = a * t - b * s := by
  linear_combination (a * t - b * s) * hg

/-- Задача 6, `ω₀ = 1`, `ρ = √(2I)`: якобіан `(φ, I) ↦ (q, p)` дорівнює одиниці. -/
theorem action_angle (ρ φ : ℝ) (h : ρ ≠ 0) :
    ρ * Real.cos φ * (Real.cos φ / ρ) - Real.sin φ / ρ * (-ρ * Real.sin φ) = 1 := by
  field_simp
  linear_combination Real.sin_sq_add_cos_sq φ

end Atlas.An0603
