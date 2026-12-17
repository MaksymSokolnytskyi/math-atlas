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

Частина 2 (с. 551–561):

* теорема 39 (у mathlib — означення `Integrable`): `integrable_iff_meas_finite`; наслідок 2:
  `integrable_of_bounded`;
* наслідок 4 і нерівність Єнсена: `mean_mem_convex`, `jensen`;
* н. н. знизу функція вимірна: `lsc_measurable`;
* теорема 39₃ (Віталі — Каратеодорі): `lsc_majorant`;
* теорема 39₄ (лише зліченні напрямлені сім'ї): `directed_sup`.
Частина 3 (с. 561–572): простори 𝓛ᵖ.

* теорема 40 (Мінковський): `minkowski`; теореми 41–42: `memLp_norm`, `memLp_add`;
* теорема 44 (у mathlib — фактично означення `MemLp`): `memLp_iff_meas`; `memLp_one`;
* теорема 45: `memLp_comp_clm`, `integral_clm`;
* теорема 46 (Гельдер): `holder`, `memLp_mul`; наслідок 3 (скінченна міра):
  `norm_le_of_finite`, `memLp_of_le_exponent`.

Частина 4 (с. 572–578): простори `Lᵖ`, `L^∞`.

* теорема 47 (Фішер — Рісс): `fischer_riesz`; теорема 48: `norm_integral_le`,
  `norm_integral_clm_le_one`; теорема 49: `dense_continuous`;
* `𝓛^∞`: `norm_le_essSup`, `eLpNorm_top`; теорема 50 при `‖μ‖ = 1`: `norm_mono_exponent`.

Частина 5 (с. 578–590): продовження мір без додатності. Шварц працює з `L`-неперервними
формами на `Γ(X)`; mathlib — зі знаковими мірами на σ-алгебрі, тож переносимо суть:

* лема 1 (π-λ, монотонний клас): `isPiSystem_open`, `lemma1`; теорема 50₂: `uniqueness`;
* теорема 50₅ (Ган) і неєдиність: `hahn`, `hahn_unique`; Жордан: `jordan_disjoint`;
* наслідок (диз'юнктні міри): `disjoint_iff`.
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


/-! ### Частина 2 (с. 551–561): характеристика інтегровних функцій, н. н. знизу функції -/

section Part2

/-- Теорема 39, 2°: у mathlib це **означення** — інтегровна ⇔ (майже) сильно вимірна і
`∫⁻ ‖f‖ₑ < ∞`. -/
theorem integrable_iff_meas_finite {α E : Type*} [MeasurableSpace α] [NormedAddCommGroup E]
    {μ : Measure α} (f : α → E) :
    Integrable f μ ↔ AEStronglyMeasurable f μ ∧ ∫⁻ x, ‖f x‖ₑ ∂μ < ∞ := by
  rfl

/-- Наслідок 2 теореми 39: при скінченній мірі обмежена вимірна функція інтегровна. -/
theorem integrable_of_bounded {α E : Type*} [MeasurableSpace α] [NormedAddCommGroup E]
    {μ : Measure α} [IsFiniteMeasure μ] {f : α → E} (hf : AEStronglyMeasurable f μ) (C : ℝ)
    (hC : ∀ x, ‖f x‖ ≤ C) : Integrable f μ :=
  Integrable.of_bound hf C (Eventually.of_forall hC)

/-- Наслідок 4 теореми 39: середнє значення лежить в опуклій замкненій множині. -/
theorem mean_mem_convex {α E : Type*} [MeasurableSpace α] [NormedAddCommGroup E]
    [NormedSpace ℝ E] [CompleteSpace E] {μ : Measure α} [IsFiniteMeasure μ] [NeZero μ]
    {s : Set E} {f : α → E} (hs : Convex ℝ s) (hsc : IsClosed s) (hfs : ∀ᵐ x ∂μ, f x ∈ s)
    (hfi : Integrable f μ) : (⨍ x, f x ∂μ) ∈ s :=
  hs.average_mem hsc hfs hfi

/-- Нерівність Єнсена — наслідок 4 для надграфіка опуклої функції. -/
theorem jensen {α : Type*} [MeasurableSpace α] {μ : Measure α} [IsProbabilityMeasure μ]
    {s : Set ℝ} {f : α → ℝ} {g : ℝ → ℝ} (hg : ConvexOn ℝ s g) (hgc : ContinuousOn g s)
    (hsc : IsClosed s) (hfs : ∀ᵐ x ∂μ, f x ∈ s) (hfi : Integrable f μ)
    (hgi : Integrable (g ∘ f) μ) : g (∫ x, f x ∂μ) ≤ ∫ x, g (f x) ∂μ :=
  hg.map_integral_le hgc hsc hfs hfi hgi

/-- Н. н. знизу функція борелівська, отже вимірна (с. 555–556). -/
theorem lsc_measurable {α : Type*} [TopologicalSpace α] [MeasurableSpace α] [OpensMeasurableSpace α]
    {f : α → ℝ≥0∞} (hf : LowerSemicontinuous f) : Measurable f :=
  hf.measurable

/-- Теорема 39₃ (Віталі — Каратеодорі): вимірну `f ≥ 0` можна зверху наблизити н. н. знизу
функцією з інтегралом, як завгодно близьким. -/
theorem lsc_majorant {α : Type*} [TopologicalSpace α] [MeasurableSpace α] [BorelSpace α]
    (μ : Measure α) [μ.WeaklyRegular] (f : α → ℝ≥0∞) (hf : Measurable f) {ε : ℝ≥0∞} (hε : ε ≠ 0) :
    ∃ g : α → ℝ≥0∞, (∀ x, f x ≤ g x) ∧ LowerSemicontinuous g ∧ ∫⁻ x, g x ∂μ ≤ ∫⁻ x, f x ∂μ + ε :=
  exists_le_lowerSemicontinuous_lintegral_ge μ f hf hε

/-- Теорема 39₄ у зліченному варіанті mathlib: для напрямленої сім'ї `∫⁻ sup = sup ∫⁻`. -/
theorem directed_sup {α ι : Type*} [MeasurableSpace α] {μ : Measure α} [Countable ι]
    {f : ι → α → ℝ≥0∞} (hf : ∀ i, AEMeasurable (f i) μ) (hd : Directed (· ≤ ·) f) :
    ∫⁻ x, ⨆ i, f i x ∂μ = ⨆ i, ∫⁻ x, f i x ∂μ :=
  lintegral_iSup_directed hf hd

end Part2

/-! ### Частина 3 (с. 561–572): простори 𝓛ᵖ -/

section Part3

variable {E : Type*} [NormedAddCommGroup E]

/-- Теорема 40 (Мінковський): `Nₚ(f + g) ≤ Nₚ(f) + Nₚ(g)` при `p ≥ 1`. -/
theorem minkowski {p : ℝ≥0∞} (hp : 1 ≤ p) (f g : α → E) :
    eLpNorm (f + g) p μ ≤ eLpNorm f p μ + eLpNorm g p μ :=
  eLpNorm_add_le hp

/-- Теорема 42: 𝓛ᵖ замкнений щодо додавання. -/
theorem memLp_add {p : ℝ≥0∞} {f g : α → E} (hf : MemLp f p μ) (hg : MemLp g p μ) :
    MemLp (f + g) p μ :=
  hf.add hg

/-- Теорема 41: `f ∈ 𝓛ᵖ ⇒ ‖f‖ ∈ 𝓛ᵖ`. -/
theorem memLp_norm {p : ℝ≥0∞} {f : α → E} (hf : MemLp f p μ) : MemLp (fun x => ‖f x‖) p μ :=
  hf.norm

/-- Теорема 44 (у mathlib — фактично означення `MemLp`): `f ∈ 𝓛ᵖ ⇔` вимірна і `Nₚ(f) < ∞`. -/
theorem memLp_iff_meas {p : ℝ≥0∞} (hp : p ≠ 0) (f : α → E) :
    MemLp f p μ ↔ AEStronglyMeasurable f μ ∧ eLpNorm f p μ < ∞ :=
  ⟨fun h => ⟨h.aestronglyMeasurable, h.eLpNorm_lt_top⟩,
    fun h => (memLp_iff_eLpNorm_of_ne_zero hp).2 h.2⟩

/-- `𝓛¹` — інтегровні функції. -/
theorem memLp_one {f : α → E} : MemLp f 1 μ ↔ Integrable f μ :=
  memLp_one_iff_integrable

/-- Теорема 46 (Гельдер) для невід'ємних дійсних функцій і спряжених показників. -/
theorem holder {p q : ℝ} (hpq : p.HolderConjugate q) {f g : α → ℝ} (hf0 : 0 ≤ᵐ[μ] f)
    (hg0 : 0 ≤ᵐ[μ] g) (hf : MemLp f (ENNReal.ofReal p) μ) (hg : MemLp g (ENNReal.ofReal q) μ) :
    ∫ a, f a * g a ∂μ ≤ (∫ a, f a ^ p ∂μ) ^ (1 / p) * (∫ a, g a ^ q ∂μ) ^ (1 / q) :=
  integral_mul_le_Lp_mul_Lq_of_nonneg hpq hf0 hg0 hf hg

/-- Теорема 46: добуток `𝓛ᵖ · 𝓛^q ⊂ 𝓛ʳ` при `1/r = 1/p + 1/q`. -/
theorem memLp_mul {p q r : ℝ≥0∞} [ENNReal.HolderTriple p q r] {f g : α → ℝ}
    (hf : MemLp f p μ) (hg : MemLp g q μ) : MemLp (f * g) r μ :=
  hf.mul hg

/-- Наслідок 3: при скінченній мірі `N_r(f) ≤ Nₚ(f) · μ(X)^(1/r − 1/p)` для `r ≤ p`. -/
theorem norm_le_of_finite {r p : ℝ≥0∞} (hrp : r ≤ p) {f : α → E} (hf : AEStronglyMeasurable f μ) :
    eLpNorm f r μ ≤ eLpNorm f p μ * μ Set.univ ^ (1 / r.toReal - 1 / p.toReal) :=
  eLpNorm_le_eLpNorm_mul_rpow_measure_univ hrp hf

/-- Наслідок 3: при скінченній мірі `𝓛ᵖ ⊂ 𝓛ʳ` для `r ≤ p`. -/
theorem memLp_of_le_exponent [IsFiniteMeasure μ] {r p : ℝ≥0∞} {f : α → E} (hf : MemLp f p μ)
    (hrp : r ≤ p) : MemLp f r μ :=
  hf.mono_exponent hrp

/-- Теорема 45: неперервне лінійне `L` переводить 𝓛ᵖ в 𝓛ᵖ. -/
theorem memLp_comp_clm {F : Type*} [NormedAddCommGroup F] [NormedSpace ℝ E] [NormedSpace ℝ F]
    {p : ℝ≥0∞} (L : E →L[ℝ] F) {f : α → E} (hf : MemLp f p μ) : MemLp (L ∘ f) p μ :=
  L.comp_memLp' hf

/-- Теорема 45, `p = 1`: `∫ L ∘ f = L (∫ f)` (IV, 4; 53). -/
theorem integral_clm {F : Type*} [NormedAddCommGroup F] [NormedSpace ℝ E] [NormedSpace ℝ F]
    [CompleteSpace E] [CompleteSpace F] (L : E →L[ℝ] F) {f : α → E} (hf : Integrable f μ) :
    ∫ x, L (f x) ∂μ = L (∫ x, f x ∂μ) :=
  L.integral_comp_comm hf

end Part3

section Part4

variable {E : Type*} [NormedAddCommGroup E]

/-- Теорема 47 (Фішер — Рісс): `Lᵖ(X, μ; F)` — банахів простір при `p ≥ 1` і банаховому `F`. -/
theorem fischer_riesz {p : ℝ≥0∞} [Fact (1 ≤ p)] [CompleteSpace E] : CompleteSpace (Lp E p μ) :=
  inferInstance

/-- Теорема 48 (IV, 4; 62): `‖∫ f‖ ≤ N₁(f)`. -/
theorem norm_integral_le [NormedSpace ℝ E] (f : α → E) : ‖∫ x, f x ∂μ‖ ≤ ∫ x, ‖f x‖ ∂μ :=
  norm_integral_le_integral_norm f

/-- Теорема 48: інтеграл — неперервне лінійне відображення `L¹(F) → F` з нормою `≤ 1`. -/
theorem norm_integral_clm_le_one [NormedSpace ℝ E] [CompleteSpace E] :
    ‖L1.integralCLM (α := α) (E := E) (μ := μ)‖ ≤ 1 :=
  L1.norm_Integral_le_one

/-- Теорема 49: неперервні функції з компактним носієм щільні в `𝓛ᵖ`, `p < ∞`. -/
theorem dense_continuous [TopologicalSpace α] [NormalSpace α] [R1Space α]
    [WeaklyLocallyCompactSpace α] [BorelSpace α] [μ.Regular] [NormedSpace ℝ E] {p : ℝ≥0∞}
    (hp : p ≠ ∞) {f : α → E} (hf : MemLp f p μ) {ε : ℝ≥0∞} (hε : ε ≠ 0) :
    ∃ g : α → E, HasCompactSupport g ∧ eLpNorm (f - g) p μ ≤ ε ∧ Continuous g ∧ MemLp g p μ :=
  hf.exists_hasCompactSupport_eLpNorm_sub_le hp hε

/-- `𝓛^∞`: `N_∞` — істотний супремум, і `‖f‖ ≤ N_∞(f)` майже всюди (властивість 2°). -/
theorem norm_le_essSup (f : α → E) : ∀ᵐ x ∂μ, ‖f x‖ₑ ≤ eLpNormEssSup f μ :=
  ae_le_eLpNormEssSup

theorem eLpNorm_top {f : α → E} (hf : AEStronglyMeasurable f μ) :
    eLpNorm f ∞ μ = eLpNormEssSup f μ :=
  eLpNorm_exponent_top hf

/-- Теорема 50 при `‖μ‖ = 1`: `p ↦ Nₚ(f)` неспадна (на `[1, ∞]`, включно з `∞`). -/
theorem norm_mono_exponent [IsProbabilityMeasure μ] {p q : ℝ≥0∞} (hpq : p ≤ q) (f : α → E) :
    eLpNorm f p μ ≤ eLpNorm f q μ :=
  eLpNorm_le_eLpNorm_of_exponent_le hpq

end Part4

section Part5

/-- Лема 1 (π-λ): відкриті множини стійкі відносно перетину. -/
theorem isPiSystem_open {β : Type*} [TopologicalSpace β] : IsPiSystem {s : Set β | IsOpen s} :=
  isPiSystem_isOpen

open Function in
/-- Лема 1 (π-λ, форма індукції): властивість, що виконується на π-системі-генераторі, на `∅`
і зберігається доповненням та зліченним диз'юнктним об'єднанням, виконується на всіх вимірних. -/
theorem lemma1 {β : Type*} {m : MeasurableSpace β} {C : ∀ s : Set β, MeasurableSet s → Prop}
    {S : Set (Set β)} (h_eq : m = MeasurableSpace.generateFrom S) (h_inter : IsPiSystem S)
    (empty : C ∅ .empty) (basic : ∀ t (ht : t ∈ S), C t (h_eq ▸ .basic t ht))
    (compl : ∀ t (htm : MeasurableSet t), C t htm → C tᶜ htm.compl)
    (iUnion : ∀ (f : ℕ → Set β), Pairwise (Disjoint on f) → ∀ (hfm : ∀ i, MeasurableSet (f i)),
      (∀ i, C (f i) (hfm i)) → C (⋃ i, f i) (.iUnion hfm)) :
    ∀ t (ht : MeasurableSet t), C t ht :=
  MeasurableSpace.induction_on_inter h_eq h_inter empty basic compl iUnion

/-- Теорема 50₂ (форма для скінченних мір): міри, рівні на π-системі-генераторі і на `X`,
рівні. -/
theorem uniqueness {ν : Measure α} [IsFiniteMeasure μ] (S : Set (Set α))
    (hA : ‹MeasurableSpace α› = MeasurableSpace.generateFrom S) (hS : IsPiSystem S)
    (h : ∀ s ∈ S, μ s = ν s) (h_univ : μ univ = ν univ) : μ = ν :=
  ext_of_generate_finite S hA hS h h_univ

/-- Теорема 50₅ (Ган): `X = X⁺ ⊔ X⁻`, `μ` вполне додатна на `X⁺` і вполне від'ємна на `X⁻`. -/
theorem hahn (s : SignedMeasure α) :
    ∃ i j : Set α, MeasurableSet i ∧ 0 ≤[i] s ∧ MeasurableSet j ∧ s ≤[j] 0 ∧ IsCompl i j :=
  s.exists_isCompl_positive_negative

/-- Зауваження с. 588: два розклади Гана відрізняються на вполне нульову множину. -/
theorem hahn_unique {s : SignedMeasure α} {i j : Set α} (hi : MeasurableSet i)
    (hj : MeasurableSet j) (hi' : 0 ≤[i] s ∧ s ≤[iᶜ] 0) (hj' : 0 ≤[j] s ∧ s ≤[jᶜ] 0) :
    s (symmDiff i j) = 0 :=
  (SignedMeasure.of_symmDiff_compl_positive_negative hi hj hi' hj').1

/-- Теорема 18 + 50₅: `μ⁺` і `μ⁻` диз'юнктні (розклад Жордана). -/
theorem jordan_disjoint (s : SignedMeasure α) :
    s.toJordanDecomposition.posPart ⟂ₘ s.toJordanDecomposition.negPart :=
  s.toJordanDecomposition.mutuallySingular

/-- Наслідок теореми 50₅: `μ ⊥ ν` ⇔ є вимірна `X_μ` з `ν(X_μ) = 0`, `μ(∁X_μ) = 0`. -/
theorem disjoint_iff {ν : Measure α} :
    ν ⟂ₘ μ ↔ ∃ s, MeasurableSet s ∧ ν s = 0 ∧ μ sᶜ = 0 :=
  Iff.rfl

end Part5

end Atlas.An0404
