import Mathlib

/-!
Шварц, т. 1, гл. II §4 — метричні й топологічні простори.
Нотатка: vault/analysis/02-topology/02.04-metric-vs-topological/an.02.04 Metric spaces and topological spaces.md
-/

namespace Atlas.An0204

open Set Metric Topology Filter

/-- (II, 4; 2), перша нерівність: кожна координата не більша за ‖x‖₁ — тож ‖x‖_∞ ≤ ‖x‖₁. -/
theorem coord_le_sum {n : ℕ} (x : Fin n → ℝ) (i : Fin n) : |x i| ≤ ∑ j, |x j| :=
  Finset.single_le_sum (f := fun j => |x j|) (fun _ _ => abs_nonneg _) (Finset.mem_univ i)

/-- (II, 4; 2), друга нерівність: ‖x‖₁ ≤ n · max |xᵢ|. -/
theorem sum_le_card_mul {n : ℕ} (x : Fin n → ℝ) (M : ℝ) (h : ∀ i, |x i| ≤ M) :
    ∑ j, |x j| ≤ n * M := by
  calc ∑ j, |x j| ≤ ∑ _j : Fin n, M := Finset.sum_le_sum fun j _ => h j
    _ = n * M := by simp

/-- Обмежена метрика `min(d, 1)` (с. 57): нерівність трикутника переживає обрізання. -/
theorem min_one_triangle {a b c : ℝ} (hb : 0 ≤ b) (hc : 0 ≤ c) (h : a ≤ b + c) :
    min a 1 ≤ min b 1 + min c 1 := by
  rcases le_or_gt 1 b with hb1 | hb1
  · have : min b 1 = 1 := min_eq_right hb1
    have : 0 ≤ min c 1 := le_min hc zero_le_one
    have : min a 1 ≤ 1 := min_le_right _ _
    linarith
  rcases le_or_gt 1 c with hc1 | hc1
  · have : min c 1 = 1 := min_eq_right hc1
    have : 0 ≤ min b 1 := le_min hb zero_le_one
    have : min a 1 ≤ 1 := min_le_right _ _
    linarith
  have h1 : min b 1 = b := min_eq_left hb1.le
  have h2 : min c 1 = c := min_eq_left hc1.le
  have : min a 1 ≤ a := min_le_left _ _
  linarith

/-- …і кулі радіуса `r ≤ 1` в `d` і в `min(d, 1)` — ті самі, тож метрики еквівалентні. -/
theorem min_ball_eq {E : Type*} [MetricSpace E] (x : E) {r : ℝ} (hr : r ≤ 1) :
    {y | min (dist y x) 1 < r} = ball x r := by
  ext y
  change min (dist y x) 1 < r ↔ dist y x < r
  constructor
  · intro h
    rcases min_choice (dist y x) 1 with h' | h' <;> rw [h'] at h
    · exact h
    · linarith
  · exact lt_of_le_of_lt (min_le_left _ _)

/-- Теорема 13: у скінченновимірному просторі лінійна бієкція — гомеоморфізм (для будь-яких норм).
Застосована до тотожного відображення, це й означає: усі норми задають одну топологію. -/
noncomputable def finiteDimHomeo {V W : Type*} [NormedAddCommGroup V] [NormedSpace ℝ V]
    [FiniteDimensional ℝ V] [NormedAddCommGroup W] [NormedSpace ℝ W] [FiniteDimensional ℝ W]
    (e : V ≃ₗ[ℝ] W) : V ≃ₜ W :=
  e.toContinuousLinearEquiv.toHomeomorph

/-- …і кількісно: `‖e x‖ ≤ C ‖x‖` — нерівності теореми 12. -/
theorem finiteDim_bound {V W : Type*} [NormedAddCommGroup V] [NormedSpace ℝ V]
    [FiniteDimensional ℝ V] [NormedAddCommGroup W] [NormedSpace ℝ W] [FiniteDimensional ℝ W]
    (e : V ≃ₗ[ℝ] W) : ∃ C, ∀ x, ‖e x‖ ≤ C * ‖x‖ :=
  ⟨‖(e.toContinuousLinearEquiv : V →L[ℝ] W)‖, fun x =>
    (e.toContinuousLinearEquiv : V →L[ℝ] W).le_opNorm x⟩

/-- Відкриті множини метричного простору: «разом з кожною точкою містить кулю». -/
theorem metric_open_iff {E : Type*} [MetricSpace E] (s : Set E) :
    IsOpen s ↔ ∀ x ∈ s, ∃ ε > 0, ball x ε ⊆ s :=
  Metric.isOpen_iff

/-- Метричний простір гаусдорфів (аксіома d)), тож границя єдина (теорема 14). -/
theorem metric_t2 (E : Type*) [MetricSpace E] : T2Space E := inferInstance

theorem limit_unique {E : Type*} [MetricSpace E] {u : ℕ → E} {a b : E}
    (ha : Tendsto u atTop (𝓝 a)) (hb : Tendsto u atTop (𝓝 b)) : a = b :=
  tendsto_nhds_unique ha hb

/-- Виноска с. 58–59: без аксіоми d) границя не єдина. Простір Серпінського `Prop`:
єдиний окіл `False` — увесь простір, тож будь-яка послідовність прямує до `False`… -/
theorem sierpinski_tendsto_false (u : ℕ → Prop) : Tendsto u atTop (𝓝 False) := by
  rw [nhds_false]
  exact le_top

/-- …зокрема стала послідовність `True` має дві границі: `True` і `False`. -/
theorem sierpinski_two_limits :
    Tendsto (fun _ : ℕ => True) atTop (𝓝 True) ∧ Tendsto (fun _ : ℕ => True) atTop (𝓝 False) :=
  ⟨tendsto_const_nhds, sierpinski_tendsto_false _⟩

/-- Гаусдорфова топологія на скінченній множині дискретна (задача 1). -/
theorem finite_t2_discrete {X : Type*} [TopologicalSpace X] [T2Space X] [Finite X] :
    DiscreteTopology X :=
  inferInstance

/-- Індукована топологія (с. 59): відкриті в `F` — сліди відкритих у `X`. -/
theorem subspace_open {X : Type*} [TopologicalSpace X] (F : Set X) (s : Set F) :
    IsOpen s ↔ ∃ U : Set X, IsOpen U ∧ Subtype.val ⁻¹' U = s :=
  isOpen_induced_iff

/-- Розширена пряма (с. 60): околи `+∞` — множини, що містять `]A, +∞]`. -/
theorem ereal_nhds_top (s : Set EReal) : s ∈ 𝓝 (⊤ : EReal) ↔ ∃ A : ℝ, Ioi (A : EReal) ⊆ s := by
  simpa using EReal.nhds_top_basis.mem_iff

/-- …і `ℝ` — відкритий підпростір `ℝ̄` зі своєю звичайною топологією. -/
theorem real_open_in_ereal : Topology.IsOpenEmbedding ((↑) : ℝ → EReal) :=
  EReal.isOpenEmbedding_coe

end Atlas.An0204
