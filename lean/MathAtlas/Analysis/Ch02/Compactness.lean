import Mathlib

/-!
Шварц, т. 1, гл. II §7 — компактні простори, елементарні властивості.
Нотатка: vault/analysis/02-topology/02.07-compactness/an.02.07 Compact spaces. Elementary properties.md
-/

namespace Atlas.An0207

open Set Metric Topology Filter

/-- Означення (с. 68): з кожного відкритого покриття компакта можна виділити скінченне. -/
theorem finite_subcover {X : Type*} [TopologicalSpace X] {K : Set X} (hK : IsCompact K)
    {ι : Type*} (U : ι → Set X) (hU : ∀ i, IsOpen (U i)) (hcov : K ⊆ ⋃ i, U i) :
    ∃ t : Finset ι, K ⊆ ⋃ i ∈ t, U i :=
  hK.elim_finite_subcover U hU hcov

/-- Теорема 18 (Гейне–Борель): `[a, b]` компактний. -/
theorem interval_compact (a b : ℝ) : IsCompact (Icc a b) := isCompact_Icc

/-- …а `ℝ` — ні: покриття `]n − 1, n + 1[` не має скінченного підпокриття. -/
theorem real_not_compact : ¬IsCompact (univ : Set ℝ) := noncompact_univ ℝ

/-- Теорема 19: розширена пряма `ℝ̄` компактна. -/
theorem ereal_compact : CompactSpace EReal := inferInstance

/-- Компакт метричного простору обмежений (с. 69). -/
theorem compact_bounded {E : Type*} [MetricSpace E] {K : Set E} (hK : IsCompact K) :
    Bornology.IsBounded K :=
  hK.isBounded

/-- Наслідок 2 теореми 20: спадна послідовність непорожніх замкнених частин компакта має
непорожній перетин. -/
theorem nested_nonempty {X : Type*} [TopologicalSpace X] (F : ℕ → Set X)
    (hdec : ∀ n, F (n + 1) ⊆ F n) (hne : ∀ n, (F n).Nonempty) (h0 : IsCompact (F 0))
    (hcl : ∀ n, IsClosed (F n)) : (⋂ n, F n).Nonempty :=
  IsCompact.nonempty_iInter_of_sequence_nonempty_isCompact_isClosed F hdec hne h0 hcl

/-- На `ℝ` без компактності це хибно: `[n, +∞[` спадають, непорожні, але перетин порожній. -/
theorem rays_empty : (⋂ n : ℕ, Ici (n : ℝ)) = ∅ := by
  ext x
  simp only [mem_iInter, mem_Ici, mem_empty_iff_false, iff_false, not_forall, not_le]
  obtain ⟨n, hn⟩ := exists_nat_gt x
  exact ⟨n, hn⟩

/-- Теорема 21: компактна частина гаусдорфового простору замкнена. -/
theorem compact_closed {X : Type*} [TopologicalSpace X] [T2Space X] {K : Set X}
    (hK : IsCompact K) : IsClosed K :=
  hK.isClosed

/-- Теорема 22: замкнена частина компакта компактна. -/
theorem closed_in_compact {X : Type*} [TopologicalSpace X] {K F : Set X} (hK : IsCompact K)
    (hF : IsClosed F) (hFK : F ⊆ K) : IsCompact F :=
  hK.of_isClosed_subset hF hFK

/-- Теорема 23: у скінченновимірному нормованому просторі компакт = замкнена обмежена множина. -/
theorem heine_borel (n : ℕ) (K : Set (EuclideanSpace ℝ (Fin n))) :
    IsCompact K ↔ IsClosed K ∧ Bornology.IsBounded K :=
  Metric.isCompact_iff_isClosed_bounded

/-- …а якщо замкнена куля компактна, то простір скінченновимірний (теорема 45₂, с. 74). -/
theorem compact_ball_finiteDim {V : Type*} [NormedAddCommGroup V] [NormedSpace ℝ V]
    (h : IsCompact (closedBall (0 : V) 1)) : FiniteDimensional ℝ V :=
  FiniteDimensional.of_isCompact_closedBall₀ ℝ zero_lt_one h

/-- Теорема 25 (Больцано–Вейєрштрасс): кожна послідовність у компакті має збіжну
підпослідовність. -/
theorem bolzano_weierstrass {E : Type*} [MetricSpace E] {K : Set E} (hK : IsCompact K)
    {x : ℕ → E} (hx : ∀ n, x n ∈ K) :
    ∃ a ∈ K, ∃ φ : ℕ → ℕ, StrictMono φ ∧ Tendsto (x ∘ φ) atTop (𝓝 a) :=
  hK.tendsto_subseq hx

/-- …і навпаки: у метричному просторі секвенційна компактність дає компактність. -/
theorem compact_iff_seq {E : Type*} [MetricSpace E] (K : Set E) : IsCompact K ↔ IsSeqCompact K :=
  isCompact_iff_isSeqCompact

/-- Лема 1 (число Лебега). -/
theorem lebesgue {E : Type*} [MetricSpace E] {K : Set E} (hK : IsCompact K) {ι : Type*}
    (U : ι → Set E) (hU : ∀ i, IsOpen (U i)) (hcov : K ⊆ ⋃ i, U i) :
    ∃ δ > 0, ∀ x ∈ K, ∃ i, ball x δ ⊆ U i :=
  lebesgue_number_lemma_of_metric hK hU hcov

/-- Лема 2: компакт покривається скінченною кількістю куль будь-якого радіуса. -/
theorem finite_eps_net {E : Type*} [MetricSpace E] {K : Set E} (hK : IsCompact K) {ε : ℝ}
    (hε : 0 < ε) : ∃ t ⊆ K, t.Finite ∧ K ⊆ ⋃ x ∈ t, ball x ε :=
  finite_cover_balls_of_compact hK hε

/-- Теорема 26: добуток компактів компактний. -/
theorem prod_compact {X Y : Type*} [TopologicalSpace X] [TopologicalSpace Y] {K : Set X}
    {L : Set Y} (hK : IsCompact K) (hL : IsCompact L) : IsCompact (K ×ˢ L) :=
  hK.prod hL

/-- Наслідок: замкнений паралелепіпед `[0, 1]²` компактний. -/
theorem square_compact : IsCompact (Icc (0 : ℝ) 1 ×ˢ Icc (0 : ℝ) 1) :=
  isCompact_Icc.prod isCompact_Icc

end Atlas.An0207
