import Mathlib

/-!
Шварц, т. 1, гл. II §5 — послідовності, границі, збіжність.
Нотатка: vault/analysis/02-topology/02.05-sequences-limits/an.02.05 Sequences. Limits. Convergence.md
-/

namespace Atlas.An0205

open Set Metric Topology Filter

variable {E F : Type*} [MetricSpace E] [MetricSpace F]

/-- 1°: збіжність у метричному просторі — ε–n₀. -/
theorem tendsto_eps {u : ℕ → E} {l : E} :
    Tendsto u atTop (𝓝 l) ↔ ∀ ε > 0, ∃ n₀, ∀ n ≥ n₀, dist (u n) l < ε :=
  Metric.tendsto_atTop

/-- Приклад: `1/(n+1) → 0`. -/
theorem one_div_tendsto : Tendsto (fun n : ℕ => 1 / ((n : ℝ) + 1)) atTop (𝓝 0) :=
  tendsto_one_div_add_atTop_nhds_zero_nat

/-- Виноска 1 с. 61: збіжність не залежить від порядку членів. -/
theorem reorder {X : Type*} [TopologicalSpace X] {u : ℕ → X} {l : X} (h : Tendsto u atTop (𝓝 l))
    (p : ℕ ≃ ℕ) : Tendsto (u ∘ p) atTop (𝓝 l) :=
  h.comp p.injective.nat_tendsto_atTop

/-- 2°: подвійна послідовність `1/(m+1) + 1/(n+1)` прямує до 0, коли `m` і `n` прямують до ∞. -/
theorem double_and :
    Tendsto (fun p : ℕ × ℕ => 1 / ((p.1 : ℝ) + 1) + 1 / ((p.2 : ℝ) + 1)) (atTop ×ˢ atTop) (𝓝 0) := by
  have h := tendsto_one_div_add_atTop_nhds_zero_nat (𝕜 := ℝ)
  simpa using (h.comp tendsto_fst).add (h.comp tendsto_snd)

/-- Загальне означення (с. 61–62): границя вздовж `A` — це `𝓝[A] a`. Функція, рівна 1 у нулі й 0
поза ним: уздовж `ℝ ∖ {0}` прямує до 0… -/
noncomputable def bump (x : ℝ) : ℝ := if x = 0 then 1 else 0

theorem bump_punctured : Tendsto bump (𝓝[≠] 0) (𝓝 0) := by
  apply tendsto_const_nhds.congr'
  filter_upwards [self_mem_nhdsWithin] with x hx
  have hx' : x ≠ 0 := hx
  simp [bump, hx']

/-- …а вздовж усієї прямої (Шварц не виколює точку `a`) границі 0 немає. -/
theorem bump_not_full : ¬Tendsto bump (𝓝 0) (𝓝 0) := by
  intro h
  have := (h.mono_left (pure_le_nhds 0)) (Metric.ball_mem_nhds (0 : ℝ) one_half_pos)
  norm_num [bump, Real.dist_eq] at this

/-- Теорема 14: границя послідовності в гаусдорфовому просторі єдина. -/
theorem limit_unique {X : Type*} [TopologicalSpace X] [T2Space X] {u : ℕ → X} {a b : X}
    (ha : Tendsto u atTop (𝓝 a)) (hb : Tendsto u atTop (𝓝 b)) : a = b :=
  tendsto_nhds_unique ha hb

/-- Теорема 15: у метризовному просторі `a ∈ Ā` ⇔ `a` — границя послідовності з `A`. -/
theorem mem_closure_iff_seq (A : Set E) (a : E) :
    a ∈ closure A ↔ ∃ x : ℕ → E, (∀ n, x n ∈ A) ∧ Tendsto x atTop (𝓝 a) :=
  mem_closure_iff_seq_limit

/-- Наслідок: `A` замкнена ⇔ містить границі всіх своїх збіжних послідовностей. -/
theorem isClosed_iff_seq (A : Set E) :
    IsClosed A ↔ ∀ x : ℕ → E, ∀ a, (∀ n, x n ∈ A) → Tendsto x atTop (𝓝 a) → a ∈ A := by
  rw [← isSeqClosed_iff_isClosed]
  exact ⟨fun h x a hx ha => h hx ha, fun h x a hx ha => h x a hx ha⟩

/-- Теорема 16: неперервність у точці ⇔ секвенційна неперервність. -/
theorem continuousAt_iff_seq (f : E → F) (a : E) :
    ContinuousAt f a ↔ ∀ u : ℕ → E, Tendsto u atTop (𝓝 a) → Tendsto (f ∘ u) atTop (𝓝 (f a)) :=
  tendsto_nhds_iff_seq_tendsto

/-- Задача 3: `f(x, y) = x²y/(x⁴ + y²)` (у Lean `0/0 = 0`, тож `f(0,0) = 0`). -/
noncomputable def g (p : ℝ × ℝ) : ℝ := p.1 ^ 2 * p.2 / (p.1 ^ 4 + p.2 ^ 2)

theorem g_parabola (t : ℝ) (ht : t ≠ 0) : g (t, t ^ 2) = 1 / 2 := by
  have h4 : t ^ 4 ≠ 0 := pow_ne_zero 4 ht
  unfold g
  have : t ^ 4 + (t ^ 2) ^ 2 = 2 * t ^ 4 := by ring
  simp only
  rw [this]
  field_simp

/-- …розривна в нулі: послідовність `(1/(n+1), 1/(n+1)²) → 0`, а значення сталі `1/2` (теорема 16). -/
theorem g_not_continuousAt : ¬ContinuousAt g (0, 0) := by
  intro h
  have h1 := tendsto_one_div_add_atTop_nhds_zero_nat (𝕜 := ℝ)
  have hs : Tendsto (fun n : ℕ => (1 / ((n : ℝ) + 1), (1 / ((n : ℝ) + 1)) ^ 2)) atTop (𝓝 (0, 0)) := by
    simpa using h1.prodMk_nhds (h1.pow 2)
  have hc := h.tendsto.comp hs
  have hconst : (g ∘ fun n : ℕ => (1 / ((n : ℝ) + 1), (1 / ((n : ℝ) + 1)) ^ 2)) = fun _ => 1 / 2 := by
    funext n
    exact g_parabola _ (by positivity)
  rw [hconst] at hc
  have h0 : g (0, 0) = 0 := by simp [g]
  rw [h0] at hc
  have := tendsto_nhds_unique tendsto_const_nhds hc
  norm_num at this

end Atlas.An0205
