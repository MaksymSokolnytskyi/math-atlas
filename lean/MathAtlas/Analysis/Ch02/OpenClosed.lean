import Mathlib

/-!
Шварц, т. 1, гл. II §2 — відкриті й замкнені частини, околи, внутрішність, межа, замикання,
щільні множини, підпростори.
Нотатка: vault/analysis/02-topology/02.02-open-closed-sets/an.02.02 Open and closed sets. Neighbourhoods, interior, boundary, closure, density.md
-/

namespace Atlas.An0202

open Set Metric Topology Filter

variable {E : Type*} [MetricSpace E]

/-- Приклад с. 45: відкрита куля відкрита. -/
theorem ball_open (a : E) (R : ℝ) : IsOpen (ball a R) :=
  isOpen_ball

/-- Приклад с. 46: замкнена куля замкнена; сфера замкнена. -/
theorem closedBall_closed (a : E) (R : ℝ) : IsClosed (closedBall a R) ∧ IsClosed (sphere a R) :=
  ⟨isClosed_closedBall, isClosed_sphere⟩

/-- (II, 2; 1) b): перетин скінченної сім'ї відкритих множин відкритий. -/
theorem open_finite_inter {ι : Type*} (s : Finset ι) (U : ι → Set E) (h : ∀ i ∈ s, IsOpen (U i)) :
    IsOpen (⋂ i ∈ s, U i) :=
  isOpen_biInter_finset h

/-- (II, 2; 1) c): будь-яке об'єднання відкритих відкрите. -/
theorem open_union {ι : Type*} (U : ι → Set E) (h : ∀ i, IsOpen (U i)) : IsOpen (⋃ i, U i) :=
  isOpen_iUnion h

/-- (II, 2; 1) d): аксіома відокремлюваності Гаусдорфа. -/
theorem hausdorff {a b : E} (h : a ≠ b) :
    ∃ U V : Set E, IsOpen U ∧ IsOpen V ∧ a ∈ U ∧ b ∈ V ∧ Disjoint U V :=
  t2_separation h

/-- Зауваження 1°: перетин зліченної сім'ї відкритих ]−1/(n+1), 1/(n+1)[ — точка {0}. -/
theorem inter_shrinking :
    (⋂ n : ℕ, Ioo (-(1 / ((n : ℝ) + 1))) (1 / ((n : ℝ) + 1))) = {0} := by
  ext x
  simp only [mem_iInter, mem_Ioo, mem_singleton_iff]
  constructor
  · intro h
    by_contra hx
    obtain ⟨n, hn⟩ := exists_nat_one_div_lt (abs_pos.mpr hx)
    have := h n
    have : |x| < 1 / ((n : ℝ) + 1) := abs_lt.mpr this
    linarith
  · rintro rfl n
    have : (0 : ℝ) < 1 / ((n : ℝ) + 1) := by positivity
    constructor <;> linarith

/-- …і {0} не відкрита в ℝ. -/
theorem singleton_not_open : ¬IsOpen ({0} : Set ℝ) := by
  intro h
  obtain ⟨ε, hε, hball⟩ := Metric.isOpen_iff.mp h 0 rfl
  have : ε / 2 ∈ ball (0 : ℝ) ε := by
    rw [mem_ball, Real.dist_eq, sub_zero, abs_of_pos (by linarith)]
    linarith
  have := hball this
  simp at this
  linarith

/-- Теорема 1: A відкрита ⇔ A — окіл кожної своєї точки. -/
theorem open_iff_nhds (A : Set E) : IsOpen A ↔ ∀ x ∈ A, A ∈ 𝓝 x :=
  isOpen_iff_mem_nhds

/-- Теорема 2: x ∈ Å ⇔ A — окіл x ⇔ деяка куля з центром x лежить в A. -/
theorem mem_interior (A : Set E) (x : E) :
    x ∈ interior A ↔ ∃ ε > 0, ball x ε ⊆ A := by
  rw [mem_interior_iff_mem_nhds, Metric.mem_nhds_iff]

/-- Теорема 3: x на межі ⇔ кожен окіл x перетинає і A, і ∁A. -/
theorem mem_frontier_iff (A : Set E) (x : E) :
    x ∈ frontier A ↔ ∀ V ∈ 𝓝 x, (V ∩ A).Nonempty ∧ (V ∩ Aᶜ).Nonempty := by
  rw [frontier_eq_closure_inter_closure, mem_inter_iff, mem_closure_iff_nhds, mem_closure_iff_nhds]
  exact ⟨fun ⟨h1, h2⟩ V hV => ⟨h1 V hV, h2 V hV⟩,
    fun h => ⟨fun V hV => (h V hV).1, fun V hV => (h V hV).2⟩⟩

/-- Теорема 4: Ā = Å ∪ межа, і x ∈ Ā ⇔ кожен окіл x перетинає A. -/
theorem closure_parts (A : Set E) (x : E) :
    closure A = interior A ∪ frontier A ∧ (x ∈ closure A ↔ ∀ V ∈ 𝓝 x, (V ∩ A).Nonempty) :=
  ⟨closure_eq_interior_union_frontier A, mem_closure_iff_nhds⟩

/-- Метричний опис замикання (вправа): x ∈ Ā ⇔ d(x, A) = 0. -/
theorem closure_infDist {A : Set E} (h : A.Nonempty) (x : E) :
    x ∈ closure A ↔ infDist x A = 0 :=
  mem_closure_iff_infDist_zero h

/-- Приклад с. 50: ℚ щільна в ℝ, і ірраціональні теж; тому внутрішність ℚ порожня. -/
theorem rationals_dense : DenseRange ((↑) : ℚ → ℝ) ∧ Dense {x : ℝ | Irrational x} :=
  ⟨Rat.denseRange_cast, dense_irrational⟩

theorem interior_rationals_empty : interior (range ((↑) : ℚ → ℝ)) = ∅ := by
  rw [interior_eq_empty_iff_dense_compl]
  refine dense_irrational.mono ?_
  rintro x hx ⟨q, rfl⟩
  exact hx ⟨q, rfl⟩

/-- ℝ сепарабельний. -/
example : TopologicalSpace.SeparableSpace ℝ := inferInstance

/-- Теорема 5: відкрита в підпросторі F ⇔ F ∩ (відкрита в E). -/
theorem subspace_open (F : Set E) (A : Set F) :
    IsOpen A ↔ ∃ A₁ : Set E, IsOpen A₁ ∧ (↑) ⁻¹' A₁ = A :=
  isOpen_induced_iff

/-- Теорема 6 a), b): якщо F відкрита (замкнена) в E, то відкрите (замкнене) в F — відкрите
(замкнене) в E. -/
theorem open_in_open {F : Set E} (hF : IsOpen F) {A : Set F} (hA : IsOpen A) :
    IsOpen ((↑) '' A : Set E) :=
  hF.isOpenMap_subtypeVal A hA

theorem closed_in_closed {F : Set E} (hF : IsClosed F) {A : Set F} (hA : IsClosed A) :
    IsClosed ((↑) '' A : Set E) :=
  hF.isClosedMap_subtypeVal A hA

end Atlas.An0202
