import Mathlib

/-!
# Шварц, гл. IV §7 (с. 630–657) — широка і вузька збіжність мір Радона

* приклад 1°: `δ_(aₙ) → δ_(a)` широко (`example1_dirac`);
* приклад 2°: рівномірна неперервність фінітної неперервної функції і рівномірна збіжність
  зсувів (`uniformContinuous_of_compact_support`, `example2_translate`);
* приклад 3°: образи мір `Hₙμ → Hμ` при поточковій збіжності `Hₙ → H` (`example3_images`);
* наслідок 2 теореми 63 для ймовірнісних мір — портманто (`cor2_null_frontier`);
* лема Бера (`baire`), теорема Банаха — Штейнгауза (`thm65_bounded`, `thm65_limit`,
  `thm65_limit_apply`), наслідок 2 (IV, 7; 17₂) (`cor2_moving`);
* частина 2: теорема 66 (`thm66`), оцінка `(1 − u)ⁿ ≤ e^{−nu}` (`one_sub_pow_le_exp`), маса, що тікає
  на нескінченність (`escaping_dirac`, `escaping_dirac_mass`), теорема 69 (`thm69`).
-/

open Filter Topology MeasureTheory
open scoped BoundedContinuousFunction

namespace Atlas.An0407

/-- Приклад 1° (с. 632): `aₙ → a` ⇒ `∫ φ dδ_(aₙ) → ∫ φ dδ_(a)` для неперервної `φ`. -/
theorem example1_dirac {X : Type*} [TopologicalSpace X] [MeasurableSpace X]
    [MeasurableSingletonClass X] {a : ℕ → X} {b : X} (ha : Tendsto a atTop (𝓝 b))
    {φ : X → ℝ} (hφ : Continuous φ) :
    Tendsto (fun n => ∫ x, φ x ∂(Measure.dirac (a n))) atTop
      (𝓝 (∫ x, φ x ∂(Measure.dirac b))) := by
  simp only [integral_dirac]
  exact (hφ.tendsto b).comp ha

/-- Приклад 2°, крок 1 (с. 633): неперервна функція з компактним носієм рівномірно неперервна. -/
theorem uniformContinuous_of_compact_support {φ : ℝ → ℝ} (hφ : Continuous φ)
    (hc : HasCompactSupport φ) : UniformContinuous φ :=
  hφ.uniformContinuous_of_tendsto_cocompact hc.is_zero_at_infty

/-- Приклад 2°, крок 2: `hₙ → h` ⇒ `φ(x + hₙ) → φ(x + h)` рівномірно по `x`. -/
theorem example2_translate {φ : ℝ → ℝ} (hφ : Continuous φ) (hc : HasCompactSupport φ)
    {h : ℕ → ℝ} {h₀ : ℝ} (hh : Tendsto h atTop (𝓝 h₀)) :
    ∀ ε > 0, ∀ᶠ n in atTop, ∀ x, |φ (x + h n) - φ (x + h₀)| < ε := by
  intro ε hε
  obtain ⟨δ, hδ, H⟩ :=
    Metric.uniformContinuous_iff.1 (uniformContinuous_of_compact_support hφ hc) ε hε
  filter_upwards [Metric.tendsto_nhds.1 hh δ hδ] with n hn x
  have hd : dist (x + h n) (x + h₀) < δ := by
    rw [Real.dist_eq, add_sub_add_left_eq_sub, ← Real.dist_eq]
    exact hn
  have := H hd
  rwa [Real.dist_eq] at this

/-- Приклад 3° (с. 634): `μ` скінченна, `Hₙ → H` поточково ⇒ `Hₙμ(φ) = ∫ φ ∘ Hₙ dμ → Hμ(φ)`
для обмеженої неперервної `φ` (теорема Лебега з мажорантою `‖φ‖`). -/
theorem example3_images {X Y : Type*} [MeasurableSpace X] [TopologicalSpace Y]
    [MeasurableSpace Y] [OpensMeasurableSpace Y] (μ : Measure X) [IsFiniteMeasure μ]
    {H : ℕ → X → Y} {H₀ : X → Y} (hH : ∀ n, Measurable (H n))
    (hlim : ∀ x, Tendsto (fun n => H n x) atTop (𝓝 (H₀ x))) (φ : BoundedContinuousFunction Y ℝ) :
    Tendsto (fun n => ∫ x, φ (H n x) ∂μ) atTop (𝓝 (∫ x, φ (H₀ x) ∂μ)) := by
  refine tendsto_integral_of_dominated_convergence (fun _ => ‖φ‖) (fun n => ?_)
    (integrable_const _) (fun n => ?_) ?_
  · exact (φ.continuous.measurable.comp (hH n)).aestronglyMeasurable
  · exact ae_of_all _ fun x => φ.norm_coe_le_norm _
  · exact ae_of_all _ fun x => (φ.continuous.tendsto _).comp (hlim x)

/-- Наслідок 2 теореми 63 для ймовірнісних мір (портманто): `μₙ → μ` широко і `μ(∂A) = 0` ⇒
`μₙ(A) → μ(A)`. -/
theorem cor2_null_frontier {Ω : Type*} [MeasurableSpace Ω] [TopologicalSpace Ω]
    [OpensMeasurableSpace Ω] [HasOuterApproxClosed Ω] {μ : ProbabilityMeasure Ω}
    {μs : ℕ → ProbabilityMeasure Ω} (hlim : Tendsto μs atTop (𝓝 μ)) {A : Set Ω}
    (hA : μ (frontier A) = 0) : Tendsto (fun n => μs n A) atTop (𝓝 (μ A)) :=
  ProbabilityMeasure.tendsto_measure_of_null_frontier_of_tendsto hlim hA

/-- Лема Бера (с. 641–642): у повному метричному просторі зліченний перетин відкритих щільних
множин щільний. -/
theorem baire {X : Type*} [MetricSpace X] [CompleteSpace X] {O : ℕ → Set X}
    (ho : ∀ n, IsOpen (O n)) (hd : ∀ n, Dense (O n)) : Dense (⋂ n, O n) :=
  dense_iInter_of_isOpen_nat ho hd

variable {E F : Type*} [NormedAddCommGroup E] [NormedSpace ℝ E] [NormedAddCommGroup F]
  [NormedSpace ℝ F]

/-- Теорема 65, перша частина: поточково збіжна послідовність неперервних лінійних відображень
банахового простору має обмежені норми. -/
theorem thm65_bounded [CompleteSpace E] {u : ℕ → E →L[ℝ] F} {v : E → F}
    (h : ∀ x, Tendsto (fun n => u n x) atTop (𝓝 (v x))) : ∃ M, ∀ n, ‖u n‖ ≤ M := by
  apply banach_steinhaus
  intro x
  obtain ⟨C, hC⟩ := isBounded_iff_forall_norm_le.1 (Metric.isBounded_range_of_tendsto _ (h x))
  exact ⟨C, fun n => hC _ ⟨n, rfl⟩⟩

/-- Теорема 65, друга частина: границя лінійна й неперервна. -/
noncomputable def thm65_limit [CompleteSpace E] (u : ℕ → E →L[ℝ] F) {v : E → F}
    (h : Tendsto (fun n x => u n x) atTop (𝓝 v)) : E →L[ℝ] F :=
  continuousLinearMapOfTendsto u h

theorem thm65_limit_apply [CompleteSpace E] (u : ℕ → E →L[ℝ] F) {v : E → F}
    (h : Tendsto (fun n x => u n x) atTop (𝓝 v)) (x : E) : thm65_limit u h x = v x :=
  rfl

/-- Наслідок 2 теореми 65, (IV, 7; 17₂): `‖uₙ‖ ≤ M`, `uₙ → w` поточково, `φₙ → φ` ⇒
`uₙ(φₙ) → w(φ)`. -/
theorem cor2_moving {u : ℕ → E →L[ℝ] F} {w : E →L[ℝ] F} {M : ℝ}
    (hM : ∀ n, ‖u n‖ ≤ M) (hu : ∀ x, Tendsto (fun n => u n x) atTop (𝓝 (w x)))
    {φ : ℕ → E} {φ₀ : E} (hφ : Tendsto φ atTop (𝓝 φ₀)) :
    Tendsto (fun n => u n (φ n)) atTop (𝓝 (w φ₀)) := by
  have h1 : Tendsto (fun n => u n (φ n - φ₀)) atTop (𝓝 0) := by
    refine squeeze_zero_norm (fun n => (u n).le_of_opNorm_le (hM n) _) ?_
    have := ((tendsto_sub_nhds_zero_iff.2 hφ).norm).const_mul M
    simpa using this
  have := h1.add (hu φ₀)
  simpa [map_sub] using this

/-- Теорема 66 (с. 645): `A` компактний, `f : B × A → C` неперервна ⇒ частинні функції `f_y`
рівномірно на `A` збігаються до `f_b` при `y → b`. -/
theorem thm66 {A B C : Type*} [TopologicalSpace A] [CompactSpace A] [TopologicalSpace B]
    [MetricSpace C] (f : C(B × A, C)) (b : B) {ε : ℝ} (hε : 0 < ε) :
    ∀ᶠ y in 𝓝 b, ∀ x : A, dist (f (y, x)) (f (b, x)) < ε := by
  have hc : Continuous f.curry := f.curry.continuous
  have h := (hc.tendsto b).eventually (Metric.ball_mem_nhds (f.curry b) hε)
  filter_upwards [h] with y hy x
  exact (ContinuousMap.dist_lt_iff hε).1 hy x

/-- Оцінка с. 652: `(1 − u)ⁿ ≤ e^{−nu}` для `0 ≤ u ≤ 1`. -/
theorem one_sub_pow_le_exp {u : ℝ} (h1 : u ≤ 1) (n : ℕ) :
    (1 - u) ^ n ≤ Real.exp (-(n * u)) := by
  have hb : 1 - u ≤ Real.exp (-u) := by linarith [Real.add_one_le_exp (-u)]
  calc (1 - u) ^ n ≤ Real.exp (-u) ^ n := pow_le_pow_left₀ (by linarith) hb n
    _ = Real.exp (-(n * u)) := by rw [← Real.exp_natCast_mul]; ring_nf

/-- Зауваження с. 656: якщо `aₙ` тікають на нескінченність, то `φ(aₙ) = 0` з деякого `n` для
кожної `φ` з компактним носієм — тому `δ_(aₙ) → 0` широко. -/
theorem escaping_dirac {X : Type*} [TopologicalSpace X] {φ : X → ℝ} (hφ : HasCompactSupport φ)
    {a : ℕ → X} (ha : Tendsto a atTop (cocompact X)) : ∀ᶠ n in atTop, φ (a n) = 0 := by
  have h := ha (hφ.isCompact.compl_mem_cocompact)
  filter_upwards [h] with n hn
  exact image_eq_zero_of_notMem_tsupport hn

/-- …але повна маса `δ_(aₙ)` дорівнює 1: вузької збіжності до 0 немає. -/
theorem escaping_dirac_mass {X : Type*} [MeasurableSpace X] (a : X) :
    (Measure.dirac a) Set.univ = 1 := by simp

/-- Теорема 69 (с. 653): вузько збіжна послідовність — поточково збіжні неперервні функціонали на
банаховому просторі `(X →ᵇ ℝ)` обмежених неперервних функцій, тож їхні норми обмежені
(Банах — Штейнгауз). -/
theorem thm69 {X : Type*} [TopologicalSpace X] {u : ℕ → (X →ᵇ ℝ) →L[ℝ] ℝ}
    {v : (X →ᵇ ℝ) → ℝ} (h : ∀ φ, Tendsto (fun n => u n φ) atTop (𝓝 (v φ))) :
    ∃ C, ∀ n, ‖u n‖ ≤ C := by
  apply banach_steinhaus
  intro φ
  obtain ⟨C, hC⟩ := isBounded_iff_forall_norm_le.1 (Metric.isBounded_range_of_tendsto _ (h φ))
  exact ⟨C, fun n => hC _ ⟨n, rfl⟩⟩

end Atlas.An0407
