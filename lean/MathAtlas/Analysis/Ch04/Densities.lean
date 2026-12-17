/-
Шварц, «Анализ», гл. IV §5 (с. 590–609): множення міри на функцію, щільності,
теореми Лебега — Нікодима (52–54), розклад Лебега, абсолютна неперервність.

У mathlib міра з щільністю — `μ.withDensity f` для `f : α → ℝ≥0∞` (Шварц: `pμ`, `p ≥ 0`).
«Міра з базою μ» — `ν ≪ μ` (Радон — Нікодим), щільність — `ν.rnDeriv μ`.
-/
import Mathlib

open MeasureTheory Measure
open scoped ENNReal

namespace Atlas.An0405

variable {α : Type*} [MeasurableSpace α]

/-- (IV, 5; 6): `pμ(A) = ∫_A p dμ` для вимірної `A`. -/
theorem density_apply (μ : Measure α) (p : α → ℝ≥0∞) {A : Set α} (hA : MeasurableSet A) :
    μ.withDensity p A = ∫⁻ x in A, p x ∂μ :=
  withDensity_apply p hA

/-- Теорема 51, (IV, 5; 8): `∫ f d(pμ) = ∫ (pf) dμ` для невід'ємних функцій. -/
theorem thm51 (μ : Measure α) {p f : α → ℝ≥0∞} (hp : Measurable p) (hf : Measurable f) :
    ∫⁻ x, f x ∂μ.withDensity p = ∫⁻ x, (p * f) x ∂μ :=
  lintegral_withDensity_eq_lintegral_mul μ hp hf

/-- Асоціативність (IV, 5; 5) і наслідок теореми 51: `p(qμ) = (pq)μ`. -/
theorem assoc (μ : Measure α) {p q : α → ℝ≥0∞} (hp : Measurable p) (hq : Measurable q) :
    (μ.withDensity q).withDensity p = μ.withDensity (q * p) :=
  (withDensity_mul μ hq hp).symm

/-- 1°, «легка» половина: міра з базою μ обертається в нуль на μ-нульових множинах. -/
theorem base_abs_cont (μ : Measure α) (p : α → ℝ≥0∞) : μ.withDensity p ≪ μ :=
  withDensity_absolutelyContinuous μ p

/-- 1°, теорема Лебега — Нікодима: якщо μ-нульові множини ν-нульові, то `ν = pμ`. -/
theorem lebesgue_nikodym (ν μ : Measure α) [ν.HaveLebesgueDecomposition μ] (h : ν ≪ μ) :
    μ.withDensity (ν.rnDeriv μ) = ν :=
  withDensity_rnDeriv_eq ν μ h

/-- 1°, єдиність щільності з точністю до μ-нульових множин (`p₁μ = p₂μ ⇒ p₁ = p₂` м. с.). -/
theorem density_unique (μ : Measure α) [SigmaFinite μ] {p q : α → ℝ≥0∞}
    (hp : AEMeasurable p μ) (hq : AEMeasurable q μ) :
    μ.withDensity p = μ.withDensity q ↔ p =ᵐ[μ] q :=
  withDensity_eq_iff_of_sigmaFinite hp hq

/-- 4°: `p ≤ q` μ-майже всюди ⇒ `pμ ≤ qμ`. -/
theorem density_mono (μ : Measure α) {p q : α → ℝ≥0∞} (h : p ≤ᵐ[μ] q) :
    μ.withDensity p ≤ μ.withDensity q :=
  withDensity_mono h

/-- Наслідок 1 (розклад Лебега): `ν = ν₁ + ν₂`, `ν₁` має базу μ, `ν₂` μ-сингулярна. -/
theorem lebesgue_decomposition (ν μ : Measure α) [ν.HaveLebesgueDecomposition μ] :
    μ.withDensity (ν.rnDeriv μ) + ν.singularPart μ = ν ∧ ν.singularPart μ ⟂ₘ μ :=
  ⟨rnDeriv_add_singularPart ν μ, mutuallySingular_singularPart ν μ⟩

/-- Наслідок 1, єдиність сингулярної частини. -/
theorem singular_unique {ν μ s : Measure α} {f : α → ℝ≥0∞} (hf : Measurable f) (hs : s ⟂ₘ μ)
    (h : ν = s + μ.withDensity f) : s = ν.singularPart μ :=
  eq_singularPart hf hs h

/-- Наслідок 3 (ε–δ): для інтегровної щільності `∀ ε > 0 ∃ δ > 0: μ(A) < δ ⇒ ν(A) < ε`. -/
theorem eps_delta (μ : Measure α) {p : α → ℝ≥0∞} (h : ∫⁻ x, p x ∂μ ≠ ∞) {ε : ℝ≥0∞}
    (hε : ε ≠ 0) : ∃ δ > 0, ∀ A, μ A < δ → ∫⁻ x in A, p x ∂μ < ε :=
  exists_pos_setLIntegral_lt_of_measure_lt h hε

/-- Зауваження 2: міра Дірака не має бази `dx` — `δ` не записується як `δ(x) dx`. -/
theorem dirac_not_abs_cont : ¬ (Measure.dirac (0 : ℝ) ≪ (volume : Measure ℝ)) := by
  intro h
  have h0 : (volume : Measure ℝ) {0} = 0 := Real.volume_singleton
  have h1 := h h0
  rw [dirac_apply_of_mem (Set.mem_singleton 0)] at h1
  exact one_ne_zero h1

end Atlas.An0405
