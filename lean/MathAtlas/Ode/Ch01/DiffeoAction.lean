import Mathlib

/-!
# de.01.05 Дія дифеоморфізмів на векторні поля (Арнольд, §5, с. 68–78)

* образ вектора не залежить від руху; розв'язки переходять у розв'язки;
* збірка Уїтні, полярні координати, випрямлення `ẋ = x²`;
* образ потоку — потік.
-/

namespace Atlas.De0105

section
variable {E F : Type*} [NormedAddCommGroup E] [NormedSpace ℝ E]
  [NormedAddCommGroup F] [NormedSpace ℝ F]

/-- П. 1, задача 1: два рухи з однаковою точкою й швидкістю мають образи з однаковою швидкістю. -/
theorem image_well_defined {f : E → F} {f' : E →L[ℝ] F} {φ ψ : ℝ → E} {v : E}
    (hf : HasFDerivAt f f' (φ 0)) (h0 : ψ 0 = φ 0)
    (hφ : HasDerivAt φ v 0) (hψ : HasDerivAt ψ v 0) :
    HasDerivAt (f ∘ φ) (f' v) 0 ∧ HasDerivAt (f ∘ ψ) (f' v) 0 := by
  refine ⟨hf.comp_hasDerivAt 0 hφ, ?_⟩
  rw [← h0] at hf
  exact hf.comp_hasDerivAt 0 hψ

/-- П. 3, теорема: якщо `φ` розв'язує `ẋ = v(x)`, то `g ∘ φ` розв'язує `ẏ = w(y)`, `w = g_* v`. -/
theorem solution_image {g : E → F} {g' : E → E →L[ℝ] F} {v : E → E} {w : F → F} {φ : ℝ → E}
    {t : ℝ} (hg : HasFDerivAt g (g' (φ t)) (φ t)) (hw : ∀ x, w (g x) = g' x (v x))
    (hφ : HasDerivAt φ (v (φ t)) t) : HasDerivAt (g ∘ φ) (w (g (φ t))) t := by
  rw [hw]
  exact hg.comp_hasDerivAt t hφ

end

/-- П. 1, задача 6: образ критичної параболи — півкубічна парабола. -/
theorem whitney_cusp (x : ℝ) :
    ((x ^ 3 + x * (-3 * x ^ 2)) / 2) ^ 2 + (-3 * x ^ 2 / 3) ^ 3 = 0 := by ring

/-- П. 3, задача 2: `d(r²)/dt = 2r²(1 − r²)`. -/
theorem cycle_radius (x y : ℝ) :
    2 * x * (y + x * (1 - (x ^ 2 + y ^ 2))) + 2 * y * (-x + y * (1 - (x ^ 2 + y ^ 2)))
      = 2 * (x ^ 2 + y ^ 2) * (1 - (x ^ 2 + y ^ 2)) := by ring

/-- П. 3, задача 2: `r²·θ̇ = −r²`. -/
theorem cycle_angle (x y : ℝ) :
    x * (-x + y * (1 - (x ^ 2 + y ^ 2))) - y * (y + x * (1 - (x ^ 2 + y ^ 2)))
      = -(x ^ 2 + y ^ 2) := by ring

/-- П. 4, задача 5: `t + 1/x` стале вздовж розв'язків `ẋ = x²`. -/
theorem leaf_number {φ : ℝ → ℝ} {t : ℝ} (h : HasDerivAt φ (φ t ^ 2) t) (h0 : φ t ≠ 0) :
    HasDerivAt (fun s => s + (φ s)⁻¹) 0 t := by
  have h1 := (hasDerivAt_id' t).add (h.inv h0)
  convert h1 using 1
  field_simp
  ring

/-- П. 4, задача 5: корінь `s` квадратного рівняння — точка перетину розв'язку з прямою `x = −t`. -/
theorem leaf_crossing {t x s : ℝ} (hx : x ≠ 0) (hs : s ≠ 0)
    (e : x * s ^ 2 + (1 + t * x) * s - x = 0) : 1 / s - s = t + 1 / x := by
  have h : 1 / s - s - (t + 1 / x) = -(x * s ^ 2 + (1 + t * x) * s - x) / (s * x) := by
    field_simp
    ring
  rw [e, neg_zero, zero_div] at h
  linarith

/-- П. 5, задача 1: `hᵗ = f gᵗ f⁻¹` має групову властивість. -/
theorem conj_flow {M N : Type*} (f : M ≃ N) (g : ℝ → M → M)
    (hg : ∀ s t x, g (s + t) x = g s (g t x)) (s t : ℝ) (y : N) :
    f (g (s + t) (f.symm y)) = f (g s (f.symm (f (g t (f.symm y))))) := by
  rw [f.symm_apply_apply, hg]

/-- Задача 3: уздовж потоку Ньютона `ṗ = −p`, тож `p(t)·eᵗ` стале. -/
theorem newton_decay {p : ℝ → ℝ} {t : ℝ} (h : HasDerivAt p (-(p t)) t) :
    HasDerivAt (fun s => p s * Real.exp s) 0 t := by
  have h1 := h.mul (Real.hasDerivAt_exp t)
  convert h1 using 1
  ring

end Atlas.De0105
