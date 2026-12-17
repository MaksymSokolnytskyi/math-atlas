import Mathlib

/-!
# Шварц, гл. IV §2 — міри Радона (означення, норми; розбиття одиниці; носій; решітки)

* міра Дірака на 𝒞(X) для компактного X (IV, 2; 5): `dirac`, `dirac_apply`, `dirac_bound`;
* (IV, 2; 2): `radon_bound` — |μ(φ)| ≤ ‖μ‖ |||φ|||;
* (IV, 2; 7₂): `atomic_bound` — |Σ cᵥ φ(aᵥ)| ≤ Σ|cᵥ| при |||φ||| ≤ 1;
* мірнотеоретичний δ: `integral_dirac_eq`;
* приклад 2: `lebesgue_one`, `lebesgue_norm_le` — ‖dx‖_[a,b] ≤ b − a;
* густина, змінена в скінченній кількості точок, дає ту саму міру: `density_finite_change`;
* лема 1, гладка шапочка (IV, 2; 23): `capG`, `capG_contDiff`, `capG_eq_zero`, `capG_pos`;
* теорема 11: `partition_of_unity`; наслідки 2, 6: `urysohn`, `separate`; теорема 12: `tietze`;
* носій міри: `support_isClosed`, `mem_support_iff` (теорема 14), `support_eq_empty`, `support_add`,
  `support_dirac`, `integral_eq_of_eqOn_support` (теорема 13₂), `finite_support_decomp` (27₃);
* решітки (с. 481–482): `pos_sub_neg`, `abs_eq_pos_add_neg`, `sup_add_inf'`, `sup_eq_add_posPart`,
  `pos_inf_neg`; додатні форми: `positive_monotone`, `positive_abs_le` (39₂).
-/

namespace Atlas.An0402

open MeasureTheory

variable {X : Type*} [TopologicalSpace X] [CompactSpace X]

/-- Міра Дірака (IV, 2; 5) як неперервна лінійна форма на 𝒞(X) = C(X, ℂ). -/
noncomputable def dirac (a : X) : C(X, ℂ) →L[ℂ] ℂ :=
  ContinuousMap.evalCLM ℂ a

omit [CompactSpace X] in
theorem dirac_apply (a : X) (φ : C(X, ℂ)) : dirac a φ = φ a := rfl

/-- |δ_(a)(φ)| ≤ |||φ|||, тобто ‖δ_(a)‖ ≤ 1. -/
theorem dirac_bound (a : X) (φ : C(X, ℂ)) : ‖dirac a φ‖ ≤ ‖φ‖ :=
  φ.norm_coe_le_norm a

/-- (IV, 2; 2): міра Радона на компакті — елемент спряженого простору, |μ(φ)| ≤ ‖μ‖ |||φ|||. -/
theorem radon_bound (μ : C(X, ℂ) →L[ℂ] ℂ) (φ : C(X, ℂ)) : ‖μ φ‖ ≤ ‖μ‖ * ‖φ‖ :=
  μ.le_opNorm φ

/-- (IV, 2; 7₂): для скінченної атомарної міри |Σ cᵥ φ(aᵥ)| ≤ Σ|cᵥ|, якщо |||φ||| ≤ 1. -/
theorem atomic_bound {ι : Type*} (s : Finset ι) (a : ι → X) (c : ι → ℂ) (φ : C(X, ℂ))
    (h : ‖φ‖ ≤ 1) : ‖∑ i ∈ s, c i * φ (a i)‖ ≤ ∑ i ∈ s, ‖c i‖ := by
  refine (norm_sum_le _ _).trans (Finset.sum_le_sum fun i _ => ?_)
  rw [norm_mul]
  calc ‖c i‖ * ‖φ (a i)‖ ≤ ‖c i‖ * 1 := by
        gcongr
        exact (φ.norm_coe_le_norm _).trans h
    _ = ‖c i‖ := mul_one _

/-- Мірнотеоретичний δ_(a): ∫ φ dδ_(a) = φ(a). -/
theorem integral_dirac_eq (φ : ℝ → ℂ) (a : ℝ) : ∫ x, φ x ∂(Measure.dirac a) = φ a :=
  integral_dirac φ a

/-- Приклад 2: ∫_[a,b] 1 dx = b − a (значення dx на φ ≡ 1). -/
theorem lebesgue_one (a b : ℝ) : ∫ _ in a..b, (1 : ℝ) = b - a := by
  simp

/-- Приклад 2: ‖dx‖_[a,b] ≤ b − a: |∫_a^b φ| ≤ |b − a| при |φ| ≤ 1. -/
theorem lebesgue_norm_le (a b : ℝ) (φ : ℝ → ℂ) (h : ∀ x, ‖φ x‖ ≤ 1) :
    ‖∫ x in a..b, φ x‖ ≤ |b - a| := by
  simpa using intervalIntegral.norm_integral_le_of_norm_le_const (fun x _ => h x)

/-- Міра з густиною не змінюється, якщо густину змінити в скінченній кількості точок (с. 445). -/
theorem density_finite_change (p q φ : ℝ → ℝ) (s : Set ℝ) (hs : s.Finite)
    (h : ∀ x ∉ s, p x = q x) (a b : ℝ) :
    ∫ x in a..b, p x * φ x = ∫ x in a..b, q x * φ x := by
  apply intervalIntegral.integral_congr_ae
  have hae : ∀ᵐ x ∂volume, x ∉ s := measure_eq_zero_iff_ae_notMem.mp (hs.measure_zero volume)
  filter_upwards [hae] with x hx _
  rw [h x hx]

end Atlas.An0402

namespace Atlas.An0402

open Set

/-! ### Частина 2: розбиття одиниці (теорема 11 і наслідки) -/

section Partition

/-- Лема 1, гладка шапочка (IV, 2; 23): `G(s) = e^{−1/(η² − s)}` при `s < η²`, нуль далі.
У mathlib це `expNegInvGlue (η² − s)`. -/
noncomputable def capG (η s : ℝ) : ℝ := expNegInvGlue (η ^ 2 - s)

theorem capG_contDiff (η : ℝ) {n : ℕ∞} : ContDiff ℝ n (capG η) :=
  expNegInvGlue.contDiff.comp (contDiff_const.sub contDiff_id)

theorem capG_eq_zero {η s : ℝ} (h : η ^ 2 ≤ s) : capG η s = 0 :=
  expNegInvGlue.zero_of_nonpos (by linarith)

theorem capG_pos {η s : ℝ} (h : s < η ^ 2) : 0 < capG η s :=
  expNegInvGlue.pos_of_pos (by linarith)

theorem capG_nonneg (η s : ℝ) : 0 ≤ capG η s := expNegInvGlue.nonneg _

variable {X : Type*} [TopologicalSpace X] [T2Space X] [LocallyCompactSpace X]
  [SigmaCompactSpace X]

/-- Теорема 11: локально компактний, зліченний на нескінченності (σ-компактний) гаусдорфів
простір; кожне відкрите покриття `(U i)` має підпорядковане розбиття одиниці
(локально скінченне, `0 ≤ αᵢ`, `Σ αᵢ = 1`, `tsupport αᵢ ⊆ U i`). -/
theorem partition_of_unity {ι : Type*} (U : ι → Set X) (ho : ∀ i, IsOpen (U i))
    (hU : (univ : Set X) ⊆ ⋃ i, U i) :
    ∃ f : PartitionOfUnity ι X univ, f.IsSubordinate U :=
  PartitionOfUnity.exists_isSubordinate isClosed_univ U ho hU

/-- Наслідок 2 (Урисон): для неперетинних замкнених `A`, `B` є неперервна `α`, `0 ≤ α ≤ 1`,
`α = 1` на `A`, `α = 0` на `B`. Нормальність випливає з паракомпактності (зауваження 4°). -/
theorem urysohn {A B : Set X} (hA : IsClosed A) (hB : IsClosed B) (hd : Disjoint A B) :
    ∃ α : C(X, ℝ), EqOn α 1 A ∧ EqOn α 0 B ∧ ∀ x, α x ∈ Icc (0 : ℝ) 1 := by
  obtain ⟨f, hfB, hfA, hf⟩ := exists_continuous_zero_one_of_isClosed hB hA hd.symm
  exact ⟨f, hfA, hfB, hf⟩

/-- Наслідок 6: дві неперетинні замкнені множини мають неперетинні відкриті околи. -/
theorem separate {A B : Set X} (hA : IsClosed A) (hB : IsClosed B) (hd : Disjoint A B) :
    ∃ U V : Set X, IsOpen U ∧ IsOpen V ∧ A ⊆ U ∧ B ⊆ V ∧ Disjoint U V := by
  obtain ⟨α, hαA, hαB, -⟩ := urysohn hA hB hd
  refine ⟨α ⁻¹' Ioi (1 / 2), α ⁻¹' Iio (1 / 2), isOpen_Ioi.preimage α.continuous,
    isOpen_Iio.preimage α.continuous, fun x hx => ?_, fun x hx => ?_, ?_⟩
  · simp only [mem_preimage, mem_Ioi, hαA hx, Pi.one_apply]; norm_num
  · simp only [mem_preimage, mem_Iio, hαB hx, Pi.zero_apply]; norm_num
  · rw [Set.disjoint_left]
    intro x h1 h2
    simp only [mem_preimage, mem_Ioi, mem_Iio] at h1 h2
    linarith

end Partition

/-- Теорема 12 (Тітце) для дійсних функцій: неперервну `g` на замкненому `Y` зі значеннями
в проміжку `[m, M]` можна продовжити на весь (нормальний) простір зі значеннями там само —
отже `sup G = sup g`, `inf G = inf g` (IV, 2; 27). -/
theorem tietze {X : Type*} [TopologicalSpace X] [NormalSpace X] {Y : Set X} (hY : IsClosed Y)
    (g : C(Y, ℝ)) {m M : ℝ} (hg : ∀ y, g y ∈ Icc m M) (hmM : m ≤ M) :
    ∃ G : C(X, ℝ), (∀ x, G x ∈ Icc m M) ∧ ∀ y : Y, G y = g y := by
  obtain ⟨G, hG, hGg⟩ := ContinuousMap.exists_extension_forall_mem_of_isClosedEmbedding g hg
    ⟨m, left_mem_Icc.mpr hmM⟩ hY.isClosedEmbedding_subtypeVal
  exact ⟨G, hG, fun y => congrFun hGg y⟩

end Atlas.An0402

namespace Atlas.An0402

open MeasureTheory Set Topology

/-! ### Частина 3: носій міри, продовження, склеювання -/

section Support

variable {X : Type*} [TopologicalSpace X] [MeasurableSpace X]

/-- Носій міри замкнений (означення с. 466: доповнення до найбільшої відкритої множини,
де міра нульова). -/
theorem support_isClosed (μ : Measure X) : IsClosed μ.support :=
  Measure.isClosed_support

/-- Теорема 14: `a ∈ supp μ` ⇔ міра кожного околу `a` додатна. -/
theorem mem_support_iff (μ : Measure X) (a : X) :
    a ∈ μ.support ↔ ∀ U ∈ 𝓝 a, 0 < μ U :=
  Measure.mem_support_iff_forall a

/-- Порожній носій має лише нульова міра (у спадково ліндельофовому просторі, напр. `ℝⁿ`). -/
theorem support_eq_empty [HereditarilyLindelofSpace X] (μ : Measure X) : μ.support = ∅ ↔ μ = 0 :=
  Measure.support_eq_empty_iff

/-- Для **додатних** мір носій суми — об'єднання носіїв (для знакозмінних лише `⊆`:
`δ − δ = 0`). -/
theorem support_add (μ ν : Measure X) : (μ + ν).support = μ.support ∪ ν.support :=
  Measure.support_add μ ν

/-- Приклад 1: носій міри Дірака — одна точка. -/
theorem support_dirac [T1Space X] [MeasurableSingletonClass X] (a : X) :
    (Measure.dirac a).support = {a} := by
  ext x
  rw [Measure.mem_support_iff_forall, mem_singleton_iff]
  constructor
  · intro h
    by_contra hxa
    have hU : ({a}ᶜ : Set X) ∈ 𝓝 x := isOpen_compl_singleton.mem_nhds hxa
    have := h _ hU
    simp at this
  · rintro rfl U hU
    simp [mem_of_mem_nhds hU]

/-- Теорема 13₂ (мірнотеоретично): функції, рівні на носії міри, мають рівні інтеграли.
Потрібно, щоб носій мав повну міру — так є в спадково ліндельофових просторах (напр., `ℝⁿ`). -/
theorem integral_eq_of_eqOn_support [HereditarilyLindelofSpace X] (μ : Measure X)
    {f g : X → ℝ} (h : EqOn f g μ.support) : ∫ x, f x ∂μ = ∫ x, g x ∂μ := by
  apply integral_congr_ae
  filter_upwards [Measure.support_mem_ae (μ := μ)] with x hx using h hx

end Support

/-- (IV, 2; 27₃): якщо `θᵢ(aⱼ) = δᵢⱼ`, то `φ − Σ φ(aᵢ) θᵢ` дорівнює нулю в усіх `aⱼ`. Звідси
наслідок: міра з носієм у `{a₁, …, aₙ}` — це `Σ cᵢ δ_(aᵢ)` з `cᵢ = μ(θᵢ)`. -/
theorem finite_support_decomp {X : Type*} {n : ℕ} (a : Fin n → X) (θ : Fin n → X → ℝ)
    (hθ : ∀ i j, θ i (a j) = if i = j then 1 else 0) (φ : X → ℝ) (j : Fin n) :
    φ (a j) - ∑ i, φ (a i) * θ i (a j) = 0 := by
  simp [hθ]

end Atlas.An0402

namespace Atlas.An0402

/-! ### Частина 4: дійсні, додатні міри; решітки -/

section Lattice

variable {α : Type*} [Lattice α] [AddCommGroup α] [IsOrderedAddMonoid α]

/-- `e = e⁺ − e⁻` (с. 481). -/
theorem pos_sub_neg (e : α) : e⁺ - e⁻ = e := posPart_sub_negPart e

/-- `|e| = e⁺ + e⁻` (с. 482). -/
theorem abs_eq_pos_add_neg (e : α) : |e| = e⁺ + e⁻ := (posPart_add_negPart e).symm

/-- `sup(e, f) + inf(e, f) = e + f` (с. 481). -/
theorem sup_add_inf' (e f : α) : e ⊔ f + e ⊓ f = e + f := by
  rw [add_comm]; exact inf_add_sup e f

/-- `sup(e, f) = e + (f − e)⁺` — у впорядкованому векторному просторі досить уміти брати `⁺`. -/
theorem sup_eq_add_posPart (e f : α) : e ⊔ f = e + (f - e)⁺ := by
  rw [posPart_def, add_sup]
  simp [sup_comm]

/-- `e⁺` і `e⁻` «диз'юнктні»: `inf(e⁺, e⁻) = 0` (с. 482). -/
theorem pos_inf_neg (e : α) : e⁺ ⊓ e⁻ = 0 := posPart_inf_negPart_eq_zero e

end Lattice

section Positive

variable {X : Type*} [TopologicalSpace X]

/-- Додатна лінійна форма монотонна: `φ₁ ≤ φ₂ ⇒ μ(φ₁) ≤ μ(φ₂)` (с. 478). -/
theorem positive_monotone (μ : C(X, ℝ) →ₗ[ℝ] ℝ) (hμ : ∀ f, 0 ≤ f → 0 ≤ μ f)
    {f g : C(X, ℝ)} (h : f ≤ g) : μ f ≤ μ g := by
  have := hμ (g - f) (sub_nonneg.mpr h)
  rw [map_sub] at this
  linarith

/-- (IV, 2; 39₂) для дійсних `φ`: `|μ(φ)| ≤ μ(|φ|)`. -/
theorem positive_abs_le (μ : C(X, ℝ) →ₗ[ℝ] ℝ) (hμ : ∀ f, 0 ≤ f → 0 ≤ μ f) (f : C(X, ℝ)) :
    |μ f| ≤ μ |f| := by
  rw [abs_le]
  constructor
  · have := positive_monotone μ hμ (neg_le.mp (neg_le_abs f))
    rw [map_neg] at this
    linarith
  · exact positive_monotone μ hμ (le_abs_self f)

end Positive

end Atlas.An0402
