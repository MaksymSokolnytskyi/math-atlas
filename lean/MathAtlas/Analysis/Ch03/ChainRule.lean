import Mathlib

/-!
# Шварц, гл. III §4: теорема про складену функцію

Теорема 11 — `HasFDerivAt.comp`; наслідок 4 (похідна оберненої), похідна добутку й частки,
приклади arctg u, ln u, d'Аламбер для струни, якобіан полярних координат.
-/

open Real

namespace Atlas.An0304

variable {E F G : Type*} [NormedAddCommGroup E] [NormedSpace ℝ E] [NormedAddCommGroup F]
  [NormedSpace ℝ F] [NormedAddCommGroup G] [NormedSpace ℝ G]

set_option linter.unusedSectionVars false

/-- Теорема 11, (III, 4; 1): (g ∘ f)'(a) = g'(f(a)) ∘ f'(a). -/
theorem chain {f : E → F} {g : F → G} {f' : E →L[ℝ] F} {g' : F →L[ℝ] G} {a : E}
    (hf : HasFDerivAt f f' a) (hg : HasFDerivAt g g' (f a)) :
    HasFDerivAt (g ∘ f) (g'.comp f') a :=
  hg.comp a hf

/-- Наслідок 1, (III, 4; 10): диференціювання переставне з неперервним лінійним відображенням. -/
theorem linear_after {f : E → F} {f' : E →L[ℝ] F} {a : E} (hf : HasFDerivAt f f' a)
    (L : F →L[ℝ] G) : HasFDerivAt (fun x => L (f x)) (L.comp f') a :=
  L.hasFDerivAt.comp a hf

/-- Наслідок 4, (III, 4; 17): якщо f і обернена g диференційовні, то g'(f a) ∘ f'(a) = id. -/
theorem inverse_left {f : E → F} {g : F → E} {f' : E →L[ℝ] F} {g' : F →L[ℝ] E} {a : E}
    (hf : HasFDerivAt f f' a) (hg : HasFDerivAt g g' (f a)) (hgf : ∀ x, g (f x) = x) :
    g'.comp f' = ContinuousLinearMap.id ℝ E := by
  have h1 : HasFDerivAt (g ∘ f) (g'.comp f') a := hg.comp a hf
  have hid : (g ∘ f) = id := funext hgf
  rw [hid] at h1
  exact h1.unique (hasFDerivAt_id a)

/-- (III, 4; 19): (arctg u)' = u'/(1 + u²). -/
theorem arctan_comp {u : ℝ → ℝ} {u' x : ℝ} (h : HasDerivAt u u' x) :
    HasDerivAt (fun t => arctan (u t)) (1 / (1 + u x ^ 2) * u') x :=
  h.arctan

/-- (III, 4; 21): (ln u)' = u'/u при u ≠ 0. -/
theorem log_comp {u : ℝ → ℝ} {u' x : ℝ} (h : HasDerivAt u u' x) (hx : u x ≠ 0) :
    HasDerivAt (fun t => Real.log (u t)) (u' / u x) x :=
  h.log hx

/-- Приклад 2: (uv)' = u'v + uv' — окремий випадок теореми 12. -/
theorem product {u v : ℝ → ℝ} {u' v' x : ℝ} (hu : HasDerivAt u u' x) (hv : HasDerivAt v v' x) :
    HasDerivAt (fun t => u t * v t) (u' * v x + u x * v') x :=
  hu.mul hv

/-- Теорема 12, (III, 4; 22): похідна B(u₁, u₂) для неперервного білінійного B. -/
theorem bilinear_comp (B : F →L[ℝ] G →L[ℝ] E) {u₁ : ℝ → F} {u₂ : ℝ → G} {d₁ : F} {d₂ : G} {t : ℝ}
    (h₁ : HasDerivAt u₁ d₁ t) (h₂ : HasDerivAt u₂ d₂ t) :
    HasDerivAt (fun s => B (u₁ s) (u₂ s)) (B d₁ (u₂ t) + B (u₁ t) d₂) t := by
  have := B.hasFDerivAt_of_bilinear h₁.hasFDerivAt h₂.hasFDerivAt
  have h := this.hasDerivAt
  convert h using 1
  simp [add_comm]

/-- Приклад 3, (III, 4; 36): (u/v)' = (u'v − uv')/v². -/
theorem quotient {u v : ℝ → ℝ} {u' v' x : ℝ} (hu : HasDerivAt u u' x) (hv : HasDerivAt v v' x)
    (hx : v x ≠ 0) :
    HasDerivAt (fun t => u t / v t) ((u' * v x - u x * v') / v x ^ 2) x :=
  hu.div hv hx

/-- (III, 4; 43) у малому: t ↦ f(x + vt) має похідну v·f'(x + vt) (теорема 11 для ℝ → ℝ → ℝ). -/
theorem travelling_wave {f : ℝ → ℝ} {x v t : ℝ} {d : ℝ} (hf : HasDerivAt f d (x + v * t)) :
    HasDerivAt (fun s => f (x + v * s)) (v * d) t := by
  have hlin : HasDerivAt (fun s => x + v * s) v t := by
    simpa using ((hasDerivAt_id t).const_mul v).const_add x
  rw [mul_comm]
  exact hf.comp t hlin

/-- (III, 4; 53): якобіан полярних координат дорівнює r. -/
theorem polar_jacobian (r φ : ℝ) : !![cos φ, -r * sin φ; sin φ, r * cos φ].det = r := by
  rw [Matrix.det_fin_two_of]
  have := sin_sq_add_cos_sq φ
  linear_combination r * this

end Atlas.An0304
