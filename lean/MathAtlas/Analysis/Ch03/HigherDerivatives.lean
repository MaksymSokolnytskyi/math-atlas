import Mathlib

/-!
# Шварц, гл. III §6: похідні вищих порядків

Симетрія другої похідної (теорема 16), формула Лейбніца (теорема 18), гладкість добутку
й композиції (теореми 18–19), формула для другої похідної композиції (III, 6; 39).
-/

namespace Atlas.An0306

variable {E F : Type*} [NormedAddCommGroup E] [NormedSpace ℝ E] [NormedAddCommGroup F]
  [NormedSpace ℝ F]

set_option linter.unusedSectionVars false

/-- Теорема 16 (Шварц): якщо f' існує в околі x і диференційовна в x, то f''(x) симетрична. -/
theorem schwarz_symmetric {f : E → F} {f' : E → E →L[ℝ] F} {f'' : E →L[ℝ] E →L[ℝ] F} {x : E}
    (hf : ∀ᶠ y in nhds x, HasFDerivAt f (f' y) y) (hf' : HasFDerivAt f' f'' x) (v w : E) :
    f'' v w = f'' w v :=
  second_derivative_symmetric_of_eventually hf hf' v w

/-- Теорема 16₂ у формі mathlib: функція класу C² має симетричну другу похідну. -/
theorem symm_of_contDiff {f : E → F} {x : E} (hf : ContDiffAt ℝ 2 f x) :
    IsSymmSndFDerivAt ℝ f x :=
  hf.isSymmSndFDerivAt (by simp [minSmoothness, show IsRCLikeNormedField ℝ from inferInstance])

/-- Теорема 18 (Лейбніц, n = 1): (uv)^{(m)} = Σ C(m, k) u^{(k)} v^{(m−k)} (III, 6; 36₃). -/
theorem leibniz {u v : ℝ → ℝ} {x : ℝ} (m : ℕ) (hu : ContDiffAt ℝ m u x)
    (hv : ContDiffAt ℝ m v x) :
    iteratedDeriv m (u * v) x =
      ∑ k ∈ Finset.range (m + 1), (m.choose k : ℝ) * iteratedDeriv k u x *
        iteratedDeriv (m - k) v x :=
  iteratedDeriv_mul hu hv

/-- Лейбніц для многочленів (алгебраїчна версія тієї самої формули). -/
theorem leibniz_poly (p q : Polynomial ℝ) (m : ℕ) :
    Polynomial.derivative^[m] (p * q) =
      ∑ k ∈ Finset.range m.succ,
        m.choose k • (Polynomial.derivative^[m - k] p * Polynomial.derivative^[k] q) :=
  Polynomial.iterate_derivative_mul p q

/-- Теорема 18: добуток функцій класу Cᵐ — класу Cᵐ. -/
theorem product_smooth {m : ℕ∞} {u v : E → ℝ} (hu : ContDiff ℝ m u) (hv : ContDiff ℝ m v) :
    ContDiff ℝ m fun x => u x * v x :=
  hu.mul hv

/-- Теорема 18 для довільного неперервного білінійного B. -/
theorem bilinear_smooth {G H K : Type*} [NormedAddCommGroup G] [NormedSpace ℝ G]
    [NormedAddCommGroup H] [NormedSpace ℝ H] [NormedAddCommGroup K] [NormedSpace ℝ K]
    {m : ℕ∞} {b : G × H → K} (hb : IsBoundedBilinearMap ℝ b) {u : E → G} {v : E → H}
    (hu : ContDiff ℝ m u) (hv : ContDiff ℝ m v) : ContDiff ℝ m fun x => b (u x, v x) :=
  hb.contDiff.comp (hu.prodMk hv)

/-- Теорема 19: композиція функцій класу Cᵐ — класу Cᵐ. -/
theorem comp_smooth {G : Type*} [NormedAddCommGroup G] [NormedSpace ℝ G] {m : ℕ∞} {f : E → F}
    {g : F → G} (hf : ContDiff ℝ m f) (hg : ContDiff ℝ m g) : ContDiff ℝ m (g ∘ f) :=
  hg.comp hf

/-- (III, 6; 39) на прикладі: (sin ∘ exp)'' = −sin(eˣ)·e²ˣ + cos(eˣ)·eˣ. -/
theorem second_deriv_comp (x : ℝ) :
    deriv (deriv fun y => Real.sin (Real.exp y)) x =
      -Real.sin (Real.exp x) * Real.exp x ^ 2 + Real.cos (Real.exp x) * Real.exp x := by
  have h1 : deriv (fun y => Real.sin (Real.exp y)) = fun y => Real.cos (Real.exp y) * Real.exp y := by
    funext y; simp
  rw [h1]
  have : HasDerivAt (fun y => Real.cos (Real.exp y) * Real.exp y)
      (-Real.sin (Real.exp x) * Real.exp x * Real.exp x + Real.cos (Real.exp x) * Real.exp x) x := by
    have hc : HasDerivAt (fun y => Real.cos (Real.exp y)) (-Real.sin (Real.exp x) * Real.exp x) x :=
      (Real.hasDerivAt_cos _).comp x (Real.hasDerivAt_exp x)
    exact hc.mul (Real.hasDerivAt_exp x)
  rw [this.deriv]; ring

end Atlas.An0306
