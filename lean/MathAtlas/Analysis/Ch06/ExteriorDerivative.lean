import Mathlib

/-!
# an.06.04 Кограниця, або зовнішній диференціал (Шварц, т. 2, гл. VI §4, с. 128–150)

* теорема 15, 4°: `d_d`; теорема 15, 2°: `d_add`; теорема 17: `d_pullback`;
* (VI, 4; 41) форма кута замкнена: `angle_closed`;
* задачі нотатки: `contact_volume`, `hydrogen_ground`, `van_der_waals`, `symmetric_gauge`.
-/

namespace Atlas.An0604

variable {E F G : Type*} [NormedAddCommGroup E] [NormedSpace ℝ E] [NormedAddCommGroup F]
  [NormedSpace ℝ F] [NormedAddCommGroup G] [NormedSpace ℝ G] {n : ℕ}

theorem d_d {w : E → E [⋀^Fin n]→L[ℝ] F} (h : ContDiff ℝ 2 w) : extDeriv (extDeriv w) = 0 :=
  extDeriv_extDeriv h (by simp)

theorem d_add {w₁ w₂ : E → E [⋀^Fin n]→L[ℝ] F} {x : E} (h₁ : DifferentiableAt ℝ w₁ x)
    (h₂ : DifferentiableAt ℝ w₂ x) :
    extDeriv (w₁ + w₂) x = extDeriv w₁ x + extDeriv w₂ x :=
  extDeriv_add h₁ h₂

theorem d_pullback {w : F → F [⋀^Fin n]→L[ℝ] G} {f : E → F} {x : E}
    (hw : DifferentiableAt ℝ w (f x)) (hf : ContDiffAt ℝ 2 f x) :
    extDeriv (fun x ↦ (w (f x)).compContinuousLinearMap (fderiv ℝ f x)) x =
      (extDeriv w (f x)).compContinuousLinearMap (fderiv ℝ f x) :=
  extDeriv_pullback hw hf (by simp)

/-- `∂/∂x (x/ρ) + ∂/∂y (y/ρ) = 0`, `ρ = x² + y²`. -/
theorem angle_closed (x y : ℝ) (h : x ^ 2 + y ^ 2 ≠ 0) :
    ((x ^ 2 + y ^ 2) - x * (2 * x)) / (x ^ 2 + y ^ 2) ^ 2 +
      ((x ^ 2 + y ^ 2) - y * (2 * y)) / (x ^ 2 + y ^ 2) ^ 2 = 0 := by
  field_simp
  ring

/-- `ω = sin θ dx − cos θ dy`: коефіцієнт `ω ∧ dω` при `dx ∧ dy ∧ dθ`. -/
theorem contact_volume (θ : ℝ) : -(Real.sin θ ^ 2) - Real.cos θ ^ 2 = -1 := by
  linear_combination -Real.sin_sq_add_cos_sq θ

/-- `ψ = e^{−r}`: `−½(ψ″ + 2ψ′/r) − ψ/r = −½ψ`. -/
theorem hydrogen_ground (r : ℝ) (hr : r ≠ 0) :
    -(Real.exp (-r) + 2 / r * -Real.exp (-r)) / 2 - Real.exp (-r) / r = -Real.exp (-r) / 2 := by
  field_simp
  ring

/-- `T ∂p/∂T − p = a/V²` для `p = RT/(V − b) − a/V²`. -/
theorem van_der_waals (R T V a b : ℝ) : T * (R / (V - b)) - (R * T / (V - b) - a / V ^ 2) = a / V ^ 2 := by
  ring

/-- `x dy − ½(x dy − y dx) = d(xy/2)` на векторі `(a, b)`. -/
theorem symmetric_gauge (x y a b : ℝ) : x * b - (x * b - y * a) / 2 = (y * a + x * b) / 2 := by
  ring

end Atlas.An0604
