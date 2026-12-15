import Mathlib

/-!
Шварц, т. 1, гл. II §10 — доповнення: компоненти зв'язності, локальна зв'язність, критерії
негомеоморфності, обернена до монотонної функції, метрики на `ℝ̄`.
Нотатка: vault/analysis/02-topology/02.10-connectedness-supplement/an.02.10 Supplement general topology of connected spaces.md
-/

namespace Atlas.An0210

open Set Topology

/-- Теорема 36₂: об'єднання зв'язних множин з попарно непорожніми перетинами зв'язне. -/
theorem union_pairwise {ι X : Type*} [TopologicalSpace X] (A : ι → Set X)
    (hA : ∀ i, IsPreconnected (A i)) (hint : ∀ i j, (A i ∩ A j).Nonempty) :
    IsPreconnected (⋃ i, A i) := by
  apply isPreconnected_of_forall_pair
  intro x hx y hy
  obtain ⟨i, hi⟩ := mem_iUnion.mp hx
  obtain ⟨j, hj⟩ := mem_iUnion.mp hy
  obtain ⟨z, hzi, hzj⟩ := hint i j
  refine ⟨A i ∪ A j, union_subset (subset_iUnion _ i) (subset_iUnion _ j), Or.inl hi, Or.inr hj, ?_⟩
  exact (hA i).union z hzi hzj (hA j)

/-- Теорема 36₃: замикання зв'язної множини зв'язне. -/
theorem closure_connected {X : Type*} [TopologicalSpace X] {A : Set X} (hA : IsPreconnected A) :
    IsPreconnected (closure A) :=
  hA.closure

/-- Теорема 36₅: компонента точки — найбільша зв'язна множина, що її містить… -/
theorem component_largest {X : Type*} [TopologicalSpace X] {x : X} {s : Set X}
    (hs : IsPreconnected s) (hx : x ∈ s) : s ⊆ connectedComponent x :=
  hs.subset_connectedComponent hx

/-- …вона зв'язна… -/
theorem component_connected {X : Type*} [TopologicalSpace X] (x : X) :
    IsConnected (connectedComponent x) :=
  isConnected_connectedComponent

/-- …і замкнена. -/
theorem component_closed {X : Type*} [TopologicalSpace X] (x : X) :
    IsClosed (connectedComponent x) :=
  isClosed_connectedComponent

/-- Теорема 36₆: у локально зв'язному просторі компоненти відкриті. -/
theorem component_open {X : Type*} [TopologicalSpace X] [LocallyConnectedSpace X] (x : X) :
    IsOpen (connectedComponent x) :=
  isOpen_connectedComponent

/-- Теорема 36₇: локально лінійно зв'язний простір зв'язний ⇔ лінійно зв'язний. -/
theorem connected_iff_path {X : Type*} [TopologicalSpace X] [LocallyPathConnectedSpace X] :
    PathConnectedSpace X ↔ ConnectedSpace X :=
  pathConnectedSpace_iff_connectedSpace

/-- Зауваження 2°: відкрита множина нормованого простору зв'язна ⇔ лінійно зв'язна. -/
theorem open_connected_iff_path {E : Type*} [NormedAddCommGroup E] [NormedSpace ℝ E] {U : Set E}
    (hU : IsOpen U) : IsConnected U ↔ IsPathConnected U :=
  hU.isConnected_iff_isPathConnected

/-- `ℝ` без точки не зв'язна… -/
theorem real_punctured_not_connected : ¬IsPreconnected ({0}ᶜ : Set ℝ) := by
  intro h
  have := (isPreconnected_iff_ordConnected.mp h).out (show (-1 : ℝ) ∈ ({0}ᶜ : Set ℝ) by simp)
    (show (1 : ℝ) ∈ ({0}ᶜ : Set ℝ) by simp) (show (0 : ℝ) ∈ Icc (-1) 1 by norm_num)
  simp at this

/-- …а площина без точки лінійно зв'язна. -/
theorem plane_punctured_connected (p : ℝ × ℝ) : IsPathConnected ({p}ᶜ : Set (ℝ × ℝ)) :=
  isPathConnected_compl_singleton_of_one_lt_rank
    (by rw [rank_prod', Module.rank_self, one_add_one_eq_two]; exact Cardinal.one_lt_two) p

/-- Критерій негомеоморфності (с. 97): `ℝ` і `ℝ²` не гомеоморфні. -/
theorem real_not_homeo_plane (h : ℝ ≃ₜ ℝ × ℝ) : False := by
  have h1 := (plane_punctured_connected (h 0)).isConnected.isPreconnected
  have h2 := h1.image h.symm h.symm.continuous.continuousOn
  have heq : h.symm '' ({h 0}ᶜ : Set (ℝ × ℝ)) = ({0}ᶜ : Set ℝ) := by
    ext x
    simp [Homeomorph.image_symm]
  rw [heq] at h2
  exact real_punctured_not_connected h2

/-- Зауваження до теореми 37: неперервна ін'єкція `ℝ → ℝ` строго монотонна. -/
theorem inj_monotone {f : ℝ → ℝ} (hc : Continuous f) (hi : Function.Injective f) :
    StrictMono f ∨ StrictAnti f :=
  hc.strictMono_of_inj hi

/-- Теорема 37: строго зростаюча сюр'єкція `ℝ → ℝ` — гомеоморфізм (обернена неперервна). -/
noncomputable def monoHomeo (f : ℝ → ℝ) (hm : StrictMono f) (hs : Function.Surjective f) :
    ℝ ≃ₜ ℝ :=
  (StrictMono.orderIsoOfSurjective f hm hs).toHomeomorph

/-- Теорема 38: `ℝ̄` метризовна. -/
theorem ereal_metrizable : TopologicalSpace.MetrizableSpace EReal :=
  inferInstance

end Atlas.An0210
