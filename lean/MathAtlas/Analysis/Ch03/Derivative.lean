import Mathlib

/-!
# Шварц, гл. III §3: похідна відображення афінних просторів

Повна (фреше) похідна `HasFDerivAt f L a`, похідна вздовж вектора `HasLineDerivAt`, градієнт.
Афінні простори тут — нормовані векторні (точка = вектор від початку), як і в mathlib.
-/

open Filter Topology


namespace Atlas.An0303

variable {E F G : Type*} [NormedAddCommGroup E] [NormedSpace ℝ E] [NormedAddCommGroup F]
  [NormedSpace ℝ F] [NormedAddCommGroup G] [NormedSpace ℝ G]

set_option linter.unusedSectionVars false

/-- Теорема 8: похідна єдина. -/
theorem deriv_unique {f : E → F} {L L' : E →L[ℝ] F} {a : E} (h : HasFDerivAt f L a)
    (h' : HasFDerivAt f L' a) : L = L' :=
  h.unique h'

/-- Теорема 8: диференційовна в точці ⇒ неперервна в ній. -/
theorem continuous_of_fderiv {f : E → F} {L : E →L[ℝ] F} {a : E} (h : HasFDerivAt f L a) :
    ContinuousAt f a :=
  h.continuousAt

/-- Теорема 8, (III, 3; 14): похідна вздовж X дорівнює L·X. -/
theorem directional_eq {f : E → F} {L : E →L[ℝ] F} {a : E} (h : HasFDerivAt f L a) (X : E) :
    HasLineDerivAt ℝ f (L X) a X :=
  h.hasLineDerivAt X

/-- (III, 3; 12): D_{λX} f(a) = λ D_X f(a) — без жодних припущень про повну похідну. -/
theorem directional_smul {f : E → F} {a X : E} {d : F} (h : HasLineDerivAt ℝ f d a X) (c : ℝ) :
    HasLineDerivAt ℝ f (c • d) a (c • X) :=
  h.smul c

/-- Теорема 8₂: стала має нульову похідну. -/
theorem const_deriv (b : F) (a : E) : HasFDerivAt (fun _ : E => b) (0 : E →L[ℝ] F) a :=
  hasFDerivAt_const b a

/-- Теорема 8₂: похідна афінного x ↦ L x + b у кожній точці — L. -/
theorem affine_deriv (L : E →L[ℝ] F) (b : F) (a : E) : HasFDerivAt (fun x => L x + b) L a :=
  L.hasFDerivAt.add_const b

/-- Теорема 8₃, (III, 3; 25): похідна суми — сума похідних. -/
theorem sum_rule {f g : E → F} {L M : E →L[ℝ] F} {a : E} (hf : HasFDerivAt f L a)
    (hg : HasFDerivAt g M a) : HasFDerivAt (fun x => f x + g x) (L + M) a :=
  hf.add hg

/-- Теорема 8₄, (III, 3; 26): похідна відображення в добуток — пара похідних компонент. -/
theorem prod_components {f : E → F} {g : E → G} {L : E →L[ℝ] F} {M : E →L[ℝ] G} {a : E}
    (hf : HasFDerivAt f L a) (hg : HasFDerivAt g M a) :
    HasFDerivAt (fun x => (f x, g x)) (L.prod M) a :=
  hf.prodMk hg

/-- Теорема 9: якщо є повна похідна L в (a₁, a₂), то частинне відображення x₂ ↦ f(a₁, x₂) має
похідну L ∘ inr, і L (X₁, X₂) = L (X₁, 0) + L (0, X₂) — (III, 3; 29). -/
theorem partial_right {f : E × F → G} {L : E × F →L[ℝ] G} {a₁ : E} {a₂ : F}
    (h : HasFDerivAt f L (a₁, a₂)) :
    HasFDerivAt (fun x₂ => f (a₁, x₂)) (L.comp (ContinuousLinearMap.inr ℝ E F)) a₂ := by
  have hc : HasFDerivAt (fun x₂ : F => (a₁, x₂)) (ContinuousLinearMap.inr ℝ E F) a₂ :=
    (hasFDerivAt_const a₁ a₂).prodMk (hasFDerivAt_id a₂)
  exact h.comp a₂ hc

theorem partial_sum (L : E × F →L[ℝ] G) (X₁ : E) (X₂ : F) :
    L (X₁, X₂) = L (X₁, 0) + L (0, X₂) := by
  rw [← map_add]; simp

/-- Теорема 9₂, (III, 3; 35): неперервне білінійне B диференційовне, і
B'(a₁, a₂)(X₁, X₂) = B(X₁, a₂) + B(a₁, X₂). -/
theorem bilinear_deriv (B : E →L[ℝ] F →L[ℝ] G) (p : E × F) :
    ∃ L : E × F →L[ℝ] G, HasFDerivAt (fun q : E × F => B q.1 q.2) L p ∧
      ∀ q : E × F, L q = B q.1 p.2 + B p.1 q.2 := by
  refine ⟨B.isBoundedBilinearMap.deriv p, B.isBoundedBilinearMap.hasFDerivAt p, fun q => ?_⟩
  rw [IsBoundedBilinearMap.deriv_apply]
  simp [add_comm]

/-- (III, 3; 20–21): градієнт — вектор Рісса похідної, D_X f(x) = (grad f(x) | X). -/
theorem gradient_directional {H : Type*} [NormedAddCommGroup H] [InnerProductSpace ℝ H]
    [CompleteSpace H] {f : H → ℝ} {g x : H} (h : HasGradientAt f g x) (X : H) :
    HasLineDerivAt ℝ f (inner ℝ g X) x X := by
  have := (h.hasFDerivAt).hasLineDerivAt X
  simpa using this

/-- Зауваження 1°: ℂ-похідна є й ℝ-похідною (з тим самим відображенням). -/
theorem complex_to_real {f : ℂ → ℂ} {L : ℂ →L[ℂ] ℂ} {z : ℂ} (h : HasFDerivAt f L z) :
    HasFDerivAt f (L.restrictScalars ℝ) z :=
  h.restrictScalars ℝ

/-- Частинні похідні не дають неперервності (с. 224): xy/(x²+y²) розривна в нулі. -/
theorem corner_not_continuous :
    ¬ ContinuousAt (fun p : ℝ × ℝ => p.1 * p.2 / (p.1 ^ 2 + p.2 ^ 2)) (0, 0) := by
  intro h
  have hd : Tendsto (fun t : ℝ => ((t, t) : ℝ × ℝ)) (𝓝[≠] 0) (𝓝 (0, 0)) := by
    have : Continuous (fun t : ℝ => ((t, t) : ℝ × ℝ)) := by fun_prop
    simpa using (this.tendsto 0).mono_left nhdsWithin_le_nhds
  have h1 := h.tendsto.comp hd
  have h2 : Tendsto (fun p : ℝ × ℝ => p.1 * p.2 / (p.1 ^ 2 + p.2 ^ 2)) (𝓝 (0, 0)) (𝓝 0) := by
    simpa using h.tendsto
  have hev : (fun t : ℝ => t * t / (t ^ 2 + t ^ 2)) =ᶠ[𝓝[≠] 0] fun _ => (1 / 2 : ℝ) := by
    filter_upwards [self_mem_nhdsWithin] with t ht
    have : t ≠ 0 := ht
    field_simp
    ring
  have h3 : Tendsto (fun t : ℝ => t * t / (t ^ 2 + t ^ 2)) (𝓝[≠] 0) (𝓝 (1 / 2)) :=
    tendsto_const_nhds.congr' hev.symm
  have h4 : Tendsto (fun t : ℝ => t * t / (t ^ 2 + t ^ 2)) (𝓝[≠] 0) (𝓝 0) := by
    simpa [Function.comp_def] using h2.comp hd
  have := tendsto_nhds_unique h3 h4
  norm_num at this

end Atlas.An0303
