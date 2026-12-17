import Mathlib

/-!
# Шварц, гл. IV §3 — продовження додатної міри (частина 1: міра множин)

У mathlib міра — функція множин, а не функціонал на `𝒞_K`; зв'язок (теорема Ріса) — у
`MeasureTheory.Measure` ↔ `RieszMarkovKakutani`. Тут — властивості з теореми 19 і довкола неї.

* монотонність і зліченна підадитивність (IV, 3; 6): `outer_mono`, `outer_iUnion_le`;
* σ-адитивність для неперетинних вимірних (IV, 3; 7₃), (IV, 3; 8): `additive_disjoint`;
* неперервність знизу (IV, 3; 9) і зверху для скінченної міри: `from_below`, `from_above`;
* контрприклад до 5° без скінченності: `tails_infinite`, `tails_empty`;
* відкриті й замкнені множини — борелівські, отже вимірні (теорема 19, 1°): `open_meas`, `closed_meas`;
* інтервали: `volume_open_interval`; зліченні множини мають міру 0: `rationals_null`.

Частина 2: `null_iUnion` (теорема 20), `ae_countable_and` (21), `comp_continuous` (22),
`limit_measurable`, `limit_ae_measurable` (23), `step_approx_tendsto` (23₂).

Частина 3: верхній інтеграл (`upper_congr_ae`, `upper_mono`, `upper_add`, `upper_const_mul`,
`upper_indicator`), теорема 26 (`markov`, `finite_ae`, `zero_ae`), теореми 27–29
(`integral_ae`, `integral_additive`, `integral_indicator`, `norm_integral`), теореми 30, 32
(`continuous_compact_integrable`, `dense_continuous`), наслідок 2 теореми 30 (`ext_by_intervals`).
-/

namespace Atlas.An0403

open MeasureTheory Set Filter Topology ENNReal Function

variable {α : Type*} [MeasurableSpace α] (μ : Measure α)

/-- `A ⊂ B ⇒ μ*(A) ≤ μ*(B)` (с. 494). -/
theorem outer_mono {A B : Set α} (h : A ⊆ B) : μ A ≤ μ B := measure_mono h

/-- (IV, 3; 6): `μ*(⋃ Aₙ) ≤ Σ μ*(Aₙ)` для довільних множин. -/
theorem outer_iUnion_le (A : ℕ → Set α) : μ (⋃ n, A n) ≤ ∑' n, μ (A n) := measure_iUnion_le A

/-- (IV, 3; 8) з рівністю: неперетинні вимірні множини. -/
theorem additive_disjoint {A : ℕ → Set α} (hd : Pairwise (Disjoint on A))
    (hm : ∀ n, MeasurableSet (A n)) : μ (⋃ n, A n) = ∑' n, μ (A n) := measure_iUnion hd hm

/-- Теорема 19, 4°: зростаючі множини — `μ(⋃ Aₙ) = lim μ(Aₙ)`. -/
theorem from_below {A : ℕ → Set α} (hm : Monotone A) :
    Tendsto (fun n => μ (A n)) atTop (𝓝 (μ (⋃ n, A n))) := tendsto_measure_iUnion_atTop hm

/-- Теорема 19, 5°: спадні вимірні множини, одна зі скінченною мірою. -/
theorem from_above {A : ℕ → Set α} (hs : ∀ n, MeasurableSet (A n)) (hm : Antitone A)
    (hf : ∃ n, μ (A n) ≠ ∞) : Tendsto (fun n => μ (A n)) atTop (𝓝 (μ (⋂ n, A n))) :=
  tendsto_measure_iInter_atTop (fun n => (hs n).nullMeasurableSet) hm hf

/-- Контрприклад до 5° без умови скінченності: `[n, +∞[` має нескінченну міру… -/
theorem tails_infinite (n : ℕ) : volume (Ici (n : ℝ)) = ∞ := Real.volume_Ici

/-- …а перетин порожній. -/
theorem tails_empty : (⋂ n : ℕ, Ici (n : ℝ)) = ∅ := by
  ext x
  simp only [mem_iInter, mem_Ici, mem_empty_iff_false, iff_false, not_forall, not_le]
  obtain ⟨n, hn⟩ := exists_nat_gt x
  exact ⟨n, hn⟩

/-- Теорема 19, 1°: відкриті множини вимірні. -/
theorem open_meas {X : Type*} [TopologicalSpace X] [MeasurableSpace X] [OpensMeasurableSpace X]
    {U : Set X} (h : IsOpen U) : MeasurableSet U := h.measurableSet

/-- Теорема 19, 1°: замкнені множини вимірні. -/
theorem closed_meas {X : Type*} [TopologicalSpace X] [MeasurableSpace X] [OpensMeasurableSpace X]
    {F : Set X} (h : IsClosed F) : MeasurableSet F := h.measurableSet

/-- (IV, 3; 5): `μ*(]a, b[) = b − a` для `dx`. -/
theorem volume_open_interval (a b : ℝ) : volume (Ioo a b) = ENNReal.ofReal (b - a) :=
  Real.volume_Ioo

/-- Зліченна множина має міру нуль; зокрема `ℚ ⊂ ℝ`. -/
theorem rationals_null : volume (range ((↑) : ℚ → ℝ)) = 0 :=
  (countable_range _).measure_zero _

/-! ## Частина 2: нуль-множини, «майже всюди», вимірні функції (с. 506–519) -/

/-- Теорема 20: зліченне об'єднання нуль-множин — нуль-множина. -/
theorem null_iUnion {s : ℕ → Set α} (h : ∀ n, μ (s n) = 0) : μ (⋃ n, s n) = 0 :=
  measure_iUnion_null h

/-- Теорема 21: зліченна кон'юнкція властивостей, що виконуються м. в., виконується м. в. -/
theorem ae_countable_and {p : α → ℕ → Prop} (h : ∀ n, ∀ᵐ a ∂μ, p a n) :
    ∀ᵐ a ∂μ, ∀ n, p a n :=
  ae_all_iff.mpr h

/-- Теорема 22: неперервна ∘ вимірна — вимірна. -/
theorem comp_continuous {β γ : Type*} [TopologicalSpace β] [MeasurableSpace β] [BorelSpace β]
    [TopologicalSpace γ] [MeasurableSpace γ] [BorelSpace γ] {f : α → β} {g : β → γ}
    (hf : Measurable f) (hg : Continuous g) : Measurable (g ∘ f) :=
  hg.measurable.comp hf

/-- Теорема 23: поточкова границя вимірних функцій у метризовний простір вимірна. -/
theorem limit_measurable {β : Type*} [TopologicalSpace β]
    [TopologicalSpace.PseudoMetrizableSpace β] [MeasurableSpace β] [BorelSpace β]
    {f : ℕ → α → β} {g : α → β} (hf : ∀ n, Measurable (f n)) (lim : Tendsto f atTop (𝓝 g)) :
    Measurable g :=
  measurable_of_tendsto_metrizable hf lim

/-- Теорема 23 у формі «м. в.»: м. в. границя (м. в.) вимірних функцій м. в. вимірна. -/
theorem limit_ae_measurable {β : Type*} [TopologicalSpace β]
    [TopologicalSpace.PseudoMetrizableSpace β] [MeasurableSpace β] [BorelSpace β]
    {f : ℕ → α → β} {g : α → β} (hf : ∀ n, AEMeasurable (f n) μ)
    (h : ∀ᵐ x ∂μ, Tendsto (fun n => f n x) atTop (𝓝 (g x))) : AEMeasurable g μ :=
  aemeasurable_of_tendsto_metrizable_ae atTop hf h

/-- Теорема 23₂ (⇒): етажні наближення за щільною послідовністю (`approxOn` — та сама побудова,
що в Шварца: найближча точка з перших n членів щільної послідовності) збігаються до f. -/
theorem step_approx_tendsto {β : Type*} [MeasurableSpace β] [PseudoEMetricSpace β]
    [OpensMeasurableSpace β] {f : α → β} (hf : Measurable f) {s : Set β} {y₀ : β} (h₀ : y₀ ∈ s)
    [TopologicalSpace.SeparableSpace s] {x : α} (hx : f x ∈ closure s) :
    Tendsto (fun n => SimpleFunc.approxOn f hf s y₀ h₀ n x) atTop (𝓝 (f x)) :=
  SimpleFunc.tendsto_approxOn hf h₀ hx

/-! ## Частина 3: інтеграл Лебега (с. 520–533)

У mathlib `∫⁻` (`lintegral`) — інтеграл функції зі значеннями в `ℝ≥0∞` (аналог верхнього
інтеграла Шварца для вимірних функцій), `∫` — інтеграл Бохнера (аналог інтеграла Лебега
векторних функцій зі значеннями в банаховому просторі). -/

/-- Теорема 24: м. в. рівні функції мають рівні (верхні) інтеграли. -/
theorem upper_congr_ae {f g : α → ℝ≥0∞} (h : f =ᵐ[μ] g) : ∫⁻ a, f a ∂μ = ∫⁻ a, g a ∂μ :=
  lintegral_congr_ae h

/-- Теорема 25: монотонність. -/
theorem upper_mono {f g : α → ℝ≥0∞} (h : f ≤ g) : ∫⁻ a, f a ∂μ ≤ ∫⁻ a, g a ∂μ :=
  lintegral_mono h

/-- Теорема 25 для вимірної f: адитивність (у Шварца для довільних — лише опуклість). -/
theorem upper_add {f : α → ℝ≥0∞} (hf : Measurable f) (g : α → ℝ≥0∞) :
    ∫⁻ a, f a + g a ∂μ = ∫⁻ a, f a ∂μ + ∫⁻ a, g a ∂μ :=
  lintegral_add_left hf g

/-- Теорема 25: однорідність. -/
theorem upper_const_mul (r : ℝ≥0∞) {f : α → ℝ≥0∞} (hf : Measurable f) :
    ∫⁻ a, r * f a ∂μ = r * ∫⁻ a, f a ∂μ :=
  lintegral_const_mul r hf

/-- (IV, 3; 18): інтеграл індикатора — міра. -/
theorem upper_indicator {s : Set α} (hs : MeasurableSet s) :
    ∫⁻ a, s.indicator 1 a ∂μ = μ s :=
  lintegral_indicator_one hs

/-- (IV, 3; 19): нерівність Маркова. -/
theorem markov {f : α → ℝ≥0∞} (hf : AEMeasurable f μ) (t : ℝ≥0∞) :
    t * μ {x | t ≤ f x} ≤ ∫⁻ a, f a ∂μ :=
  mul_meas_ge_le_lintegral₀ hf t

/-- Теорема 26, перша частина: скінченний інтеграл ⇒ f скінченна м. в. -/
theorem finite_ae {f : α → ℝ≥0∞} (hf : Measurable f) (h : ∫⁻ a, f a ∂μ ≠ ∞) :
    ∀ᵐ x ∂μ, f x < ∞ :=
  ae_lt_top hf h

/-- Теорема 26, друга частина: нульовий інтеграл ⇔ f = 0 м. в. -/
theorem zero_ae {f : α → ℝ≥0∞} (hf : Measurable f) : ∫⁻ a, f a ∂μ = 0 ↔ f =ᵐ[μ] 0 :=
  lintegral_eq_zero_iff hf

variable {E : Type*} [NormedAddCommGroup E] [NormedSpace ℝ E]

/-- Теорема 27: інтегровні функції, рівні м. в., мають рівні інтеграли. -/
theorem integral_ae {f g : α → E} (h : f =ᵐ[μ] g) : ∫ a, f a ∂μ = ∫ a, g a ∂μ :=
  integral_congr_ae h

/-- Теорема 28 (IV, 3; 25): адитивність. -/
theorem integral_additive {f g : α → E} (hf : Integrable f μ) (hg : Integrable g μ) :
    ∫ a, f a + g a ∂μ = ∫ a, f a ∂μ + ∫ a, g a ∂μ :=
  integral_add hf hg

/-- Наслідок 2 теореми 28: ∫ φ_A = μ(A) (для μ(A) < ∞ — `measureReal`). -/
theorem integral_indicator {s : Set α} (hs : MeasurableSet s) :
    ∫ a, s.indicator 1 a ∂μ = μ.real s :=
  integral_indicator_one hs

/-- Теорема 29 (IV, 3; 27): ‖∫f‖ ≤ ∫‖f‖. -/
theorem norm_integral (f : α → E) : ‖∫ a, f a ∂μ‖ ≤ ∫ a, ‖f a‖ ∂μ :=
  norm_integral_le_integral_norm f

omit [NormedSpace ℝ E] in
/-- Теорема 30, крок 1 / теорема 32: неперервні з компактним носієм інтегровні. -/
theorem continuous_compact_integrable {X : Type*} [TopologicalSpace X] [MeasurableSpace X]
    [OpensMeasurableSpace X] {ν : Measure X} [IsFiniteMeasureOnCompacts ν] {f : X → E}
    (hf : Continuous f) (hc : HasCompactSupport f) : Integrable f ν :=
  hf.integrable_of_hasCompactSupport hc

/-- Теорема 32: неперервні функції з компактним носієм щільні в L¹. -/
theorem dense_continuous {X : Type*} [TopologicalSpace X] [NormalSpace X] [MeasurableSpace X]
    [BorelSpace X] [R1Space X] [WeaklyLocallyCompactSpace X] {ν : Measure X} [ν.Regular]
    {f : X → E} (hf : Integrable f ν) {ε : ℝ} (hε : 0 < ε) :
    ∃ g : X → E, HasCompactSupport g ∧ (∫ x, ‖f x - g x‖ ∂ν) ≤ ε ∧ Continuous g ∧
      Integrable g ν :=
  hf.exists_hasCompactSupport_integral_sub_le hε

/-- Наслідок 2 теореми 30: міра Радона на ℝ визначена мірами відрізків. -/
theorem ext_by_intervals (ν₁ ν₂ : Measure ℝ) [IsLocallyFiniteMeasure ν₁]
    (h : ∀ ⦃a b : ℝ⦄, a ≤ b → ν₁ (Set.Icc a b) = ν₂ (Set.Icc a b)) : ν₁ = ν₂ :=
  Measure.ext_of_Icc ν₁ ν₂ h

end Atlas.An0403
