import Mathlib

/-!
Шварц, т. 1, гл. II §9 — зв'язні простори, лінійна зв'язність, перехід через межу.
Нотатка: vault/analysis/02-topology/02.09-connectedness/an.02.09 Connected spaces.md
-/

namespace Atlas.An0209

open Set Metric Topology

/-- Теорема 32: частина `ℝ` зв'язна ⇔ вона «інтервал» (разом з двома точками містить відрізок
між ними). -/
theorem real_connected_iff (s : Set ℝ) : IsPreconnected s ↔ OrdConnected s :=
  isPreconnected_iff_ordConnected

/-- Наслідок: `ℚ` (як частина `ℝ`) не зв'язна — між 0 і 1 лежить `√2 − 1`. -/
theorem rat_not_connected : ¬IsPreconnected (range ((↑) : ℚ → ℝ)) := by
  intro h
  have hoc := isPreconnected_iff_ordConnected.mp h
  have h0 : (0 : ℝ) ∈ range ((↑) : ℚ → ℝ) := ⟨0, by simp⟩
  have h1 : (1 : ℝ) ∈ range ((↑) : ℚ → ℝ) := ⟨1, by simp⟩
  have hs := Real.sq_sqrt (show (0 : ℝ) ≤ 2 by norm_num)
  have hn := Real.sqrt_nonneg 2
  have hmem : √2 - 1 ∈ Icc (0 : ℝ) 1 := ⟨by nlinarith, by nlinarith⟩
  have hin := hoc.out h0 h1 hmem
  have hi : Irrational (√2 - 1) := by simpa using irrational_sqrt_two.sub_intCast 1
  exact hi hin

/-- Сфера в `ℝ` (вимірність 1) — дві точки, не зв'язна. -/
theorem sphere_real_not_connected : ¬IsPreconnected (sphere (0 : ℝ) 1) := by
  intro h
  have := (isPreconnected_iff_ordConnected.mp h).out (show (-1 : ℝ) ∈ sphere 0 1 by simp)
    (show (1 : ℝ) ∈ sphere 0 1 by simp) (show (0 : ℝ) ∈ Icc (-1) 1 by norm_num)
  simp at this

/-- Теорема 33: неперервний образ зв'язної множини зв'язний. -/
theorem image_connected {X Y : Type*} [TopologicalSpace X] [TopologicalSpace Y] {s : Set X}
    (hs : IsPreconnected s) {f : X → Y} (hf : Continuous f) : IsPreconnected (f '' s) :=
  hs.image f hf.continuousOn

/-- Наслідок (властивість проміжних значень): на зв'язному просторі неперервна дійсна функція
набуває всіх значень між двома своїми значеннями. -/
theorem ivt {X : Type*} [TopologicalSpace X] [PreconnectedSpace X] {f : X → ℝ} (hf : Continuous f)
    (a b : X) : Icc (f a) (f b) ⊆ range f :=
  intermediate_value_univ a b hf

/-- Теорема 35: лінійно зв'язна множина зв'язна. -/
theorem pathConnected_connected {X : Type*} [TopologicalSpace X] {s : Set X}
    (hs : IsPathConnected s) : IsConnected s :=
  hs.isConnected

/-- Приклад: куля в нормованому просторі лінійно зв'язна (відрізки). -/
theorem ball_pathConnected {E : Type*} [NormedAddCommGroup E] [NormedSpace ℝ E] (x : E) {r : ℝ}
    (hr : 0 < r) : IsPathConnected (ball x r) :=
  (convex_ball x r).isPathConnected (nonempty_ball.2 hr)

/-- Сфера лінійно зв'язна, якщо дійсна вимірність > 1 (у Шварца ця умова не сказана). -/
theorem sphere_pathConnected {E : Type*} [NormedAddCommGroup E] [NormedSpace ℝ E]
    (h : 1 < Module.rank ℝ E) (x : E) {r : ℝ} (hr : 0 ≤ r) : IsPathConnected (sphere x r) :=
  isPathConnected_sphere h x hr

/-- «Синусоїда тополога»: графік `sin (1/x)` на `]0, 1]` зв'язний, а отже, зв'язне і його
замикання (з вертикальним відрізком) — хоча воно не лінійно зв'язне. -/
theorem sine_curve_connected :
    IsConnected (closure ((fun x : ℝ => (x, Real.sin (1 / x))) '' Ioc 0 1)) := by
  refine ((isConnected_Ioc zero_lt_one).image _ ?_).closure
  apply ContinuousOn.prodMk continuousOn_id
  apply Real.continuous_sin.comp_continuousOn
  apply continuousOn_const.div continuousOn_id
  intro x hx
  exact hx.1.ne'

/-- Теорема 36 (перехід через «митницю»): зв'язна `B`, що має точки у внутрішності й у
зовнішності `A`, перетинає межу `A`. -/
theorem customs {E : Type*} [TopologicalSpace E] {A B : Set E} (hB : IsPreconnected B)
    (h1 : (B ∩ interior A).Nonempty) (h2 : (B ∩ interior Aᶜ).Nonempty) :
    (B ∩ frontier A).Nonempty := by
  by_contra h
  rw [not_nonempty_iff_eq_empty] at h
  have hcov : B ⊆ interior A ∪ interior Aᶜ := by
    intro x hx
    by_cases hi : x ∈ interior A
    · exact Or.inl hi
    · right
      rw [interior_compl]
      intro hc
      have hxf : x ∈ B ∩ frontier A := ⟨hx, hc, hi⟩
      rw [h] at hxf
      exact hxf
  obtain ⟨x, -, hxA, hxA'⟩ := hB _ _ isOpen_interior isOpen_interior hcov h1 h2
  exact interior_subset hxA' (interior_subset hxA)

end Atlas.An0209
