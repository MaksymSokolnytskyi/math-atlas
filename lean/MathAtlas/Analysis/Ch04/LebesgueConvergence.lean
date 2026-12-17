import Mathlib

/-!
# Шварц, гл. IV §4 — теорема Лебега про збіжність, простір L¹

Частина 1 (с. 534–551): граничні теореми.

* теорема 33 (Єгоров): `egorov`;
* наслідок 0 теореми 36 — неперервність знизу для довільних множин (IV, 4; 23₂): `outer_from_below`;
* теореми 34–35 (Лебег, мажорована збіжність): `dominated`; приклад 1°: `pow_integral`,
  `pow_integral_tendsto`;
* теорема 36 (у Шварца — «Фату», сьогодні — монотонна збіжність): `monotone_conv`; лема Фату в
  сучасному формулюванні: `fatou`;
* наслідок 4 (перестановка Σ і ∫ для додатних рядів): `tsum_lintegral`; теорема 37: `integral_series`;
* теорема 38 (підпослідовність, що збігається м. в.): `subseq_ae`.

Властивості Лузіна (наслідок теореми 33) у mathlib у такому вигляді немає.
-/

namespace Atlas.An0404

open MeasureTheory Set Filter Topology ENNReal

variable {α : Type*} [MeasurableSpace α] {μ : Measure α}

/-- Теорема 33 (Єгоров): на множині скінченної міри м. в. збіжність рівномірна поза
множиною як завгодно малої міри. -/
theorem egorov {β : Type*} [MetricSpace β] {f : ℕ → α → β} {g : α → β} {s : Set α}
    (hf : ∀ n, StronglyMeasurable (f n)) (hg : StronglyMeasurable g) (hs : MeasurableSet s)
    (hμ : μ s ≠ ∞) (hfg : ∀ᵐ x ∂μ, x ∈ s → Tendsto (fun n => f n x) atTop (𝓝 (g x)))
    {ε : ℝ≥0∞} (hε : 0 < ε) :
    ∃ t ⊆ s, MeasurableSet t ∧ μ t ≤ ε ∧ TendstoUniformlyOn f g atTop (s \ t) :=
  tendstoUniformlyOn_of_ae_tendsto hf hg hs hμ hfg hε

/-- (IV, 4; 23₂): `μ*(⋃ Aₙ) = lim μ*(Aₙ)` для зростаючої послідовності **довільних** множин. -/
theorem outer_from_below {A : ℕ → Set α} (hA : Monotone A) : μ (⋃ n, A n) = ⨆ n, μ (A n) :=
  hA.measure_iUnion

/-- Теорема 35 (Лебег): м. в. збіжність + інтегровна мажоранта ⇒ `∫ fₙ → ∫ f`. -/
theorem dominated {E : Type*} [NormedAddCommGroup E] [NormedSpace ℝ E] {F : ℕ → α → E}
    {f : α → E} (g : α → ℝ) (hF : ∀ n, AEStronglyMeasurable (F n) μ) (hg : Integrable g μ)
    (hbound : ∀ n, ∀ᵐ x ∂μ, ‖F n x‖ ≤ g x)
    (hlim : ∀ᵐ x ∂μ, Tendsto (fun n => F n x) atTop (𝓝 (f x))) :
    Tendsto (fun n => ∫ x, F n x ∂μ) atTop (𝓝 (∫ x, f x ∂μ)) :=
  tendsto_integral_of_dominated_convergence g hF hg hbound hlim

/-- Приклад 1° (IV, 4; 10): `∫₀¹ xⁿ dx = 1/(n+1)`. -/
theorem pow_integral (n : ℕ) : ∫ x in (0 : ℝ)..1, x ^ n = 1 / (n + 1) := by
  simp [integral_pow]

/-- … і ці інтеграли прямують до 0. -/
theorem pow_integral_tendsto :
    Tendsto (fun n : ℕ => ∫ x in (0 : ℝ)..1, x ^ n) atTop (𝓝 0) := by
  simp_rw [pow_integral]
  exact tendsto_one_div_add_atTop_nhds_zero_nat

/-- Теорема 36: для зростаючої послідовності невід'ємних функцій `∫ fₙ ↑ ∫ f`
(тут — для AE-вимірних; у Шварца — для верхніх інтегралів без вимірності). -/
theorem monotone_conv {f : ℕ → α → ℝ≥0∞} (hf : ∀ n, AEMeasurable (f n) μ)
    (hmono : ∀ᵐ x ∂μ, Monotone fun n => f n x) :
    ∫⁻ x, ⨆ n, f n x ∂μ = ⨆ n, ∫⁻ x, f n x ∂μ :=
  lintegral_iSup' hf hmono

/-- Лема Фату (сучасне формулювання): `∫ liminf fₙ ≤ liminf ∫ fₙ`. -/
theorem fatou {f : ℕ → α → ℝ≥0∞} (hf : ∀ n, Measurable (f n)) :
    ∫⁻ x, liminf (fun n => f n x) atTop ∂μ ≤ liminf (fun n => ∫⁻ x, f n x ∂μ) atTop :=
  lintegral_liminf_le hf

/-- Наслідок 4 (IV, 4; 29): `∫ Σ uₙ = Σ ∫ uₙ` для невід'ємних. -/
theorem tsum_lintegral {u : ℕ → α → ℝ≥0∞} (hu : ∀ n, AEMeasurable (u n) μ) :
    ∫⁻ x, ∑' n, u n x ∂μ = ∑' n, ∫⁻ x, u n x ∂μ :=
  lintegral_tsum hu

/-- Теорема 37 (IV, 4; 31): якщо `Σ ∫ ‖uₙ‖ < ∞`, ряд можна інтегрувати почленно. -/
theorem integral_series {E : Type*} [NormedAddCommGroup E] [NormedSpace ℝ E] [CompleteSpace E]
    {u : ℕ → α → E} (hu : ∀ n, AEStronglyMeasurable (u n) μ)
    (hsum : ∑' n, ∫⁻ x, ‖u n x‖ₑ ∂μ ≠ ∞) :
    ∫ x, ∑' n, u n x ∂μ = ∑' n, ∫ x, u n x ∂μ :=
  integral_tsum hu hsum

/-- Теорема 38: з послідовності, що збігається в L¹ (і навіть за мірою), можна виділити
підпослідовність, що збігається майже скрізь. -/
theorem subseq_ae {f : ℕ → α → ℝ} {g : α → ℝ}
    (hL1 : Tendsto (fun n => eLpNorm (f n - g) 1 μ) atTop (𝓝 0)) :
    ∃ ns : ℕ → ℕ, StrictMono ns ∧ ∀ᵐ x ∂μ, Tendsto (fun i => f (ns i) x) atTop (𝓝 (g x)) :=
  (tendstoInMeasure_of_tendsto_eLpNorm one_ne_zero hL1).exists_seq_tendsto_ae

end Atlas.An0404
