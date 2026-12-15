import Mathlib

/-!
Шварц, т. 1, гл. II §6 — топологічний добуток.
Нотатка: vault/analysis/02-topology/02.06-product-topology/an.02.06 Product topology.md
-/

namespace Atlas.An0206

open Set Metric Topology Filter

variable {X Y Z : Type*} [TopologicalSpace X] [TopologicalSpace Y] [TopologicalSpace Z]

/-- (II, 6; 1): у mathlib метрика добутку — саме `max(d₁, d₂)`. -/
theorem prod_dist {E F : Type*} [MetricSpace E] [MetricSpace F] (p q : E × F) :
    dist p q = max (dist p.1 q.1) (dist p.2 q.2) :=
  Prod.dist_eq

/-- Топологія добутку (с. 64): відкрита ⇔ з кожною точкою містить відкритий прямокутник. -/
theorem open_iff_rectangles (s : Set (X × Y)) :
    IsOpen s ↔ ∀ a b, (a, b) ∈ s → ∃ u v, IsOpen u ∧ IsOpen v ∧ a ∈ u ∧ b ∈ v ∧ u ×ˢ v ⊆ s :=
  isOpen_prod_iff

/-- Проєкції неперервні: прообраз відкритої `A₁` — `A₁ × E₂`. -/
theorem fst_continuous : Continuous (Prod.fst : X × Y → X) := continuous_fst

omit [TopologicalSpace X] [TopologicalSpace Y] in
theorem fst_preimage (A : Set X) : (Prod.fst : X × Y → X) ⁻¹' A = A ×ˢ (univ : Set Y) := by
  ext p
  simp

/-- Теорема 17: збіжність у добутку — покоординатна. -/
theorem tendsto_prod_iff (u : ℕ → X × Y) (p : X × Y) :
    Tendsto u atTop (𝓝 p) ↔
      Tendsto (fun n => (u n).1) atTop (𝓝 p.1) ∧ Tendsto (fun n => (u n).2) atTop (𝓝 p.2) :=
  Prod.tendsto_iff u p

/-- `h = (f, g)` неперервне ⇔ `f` і `g` неперервні. -/
theorem pair_continuous (f : X → Y) (g : X → Z) :
    Continuous (fun x => (f x, g x)) ↔ Continuous f ∧ Continuous g :=
  continuous_prodMk

/-- Теорема 17₂: відстань — неперервна функція на `E × E`. -/
theorem dist_continuous (E : Type*) [MetricSpace E] : Continuous fun p : E × E => dist p.1 p.2 :=
  continuous_dist

/-- (II, 6; 2), друга нерівність: `‖λx − αa‖ ≤ |λ − α| ‖x‖ + |α| ‖x − a‖`. -/
theorem smul_bound {V : Type*} [NormedAddCommGroup V] [NormedSpace ℝ V] (lam α : ℝ) (x a : V) :
    ‖lam • x - α • a‖ ≤ |lam - α| * ‖x‖ + |α| * ‖x - a‖ := by
  have h : lam • x - α • a = (lam - α) • x + α • (x - a) := by
    rw [sub_smul, smul_sub]
    abel
  rw [h]
  calc ‖(lam - α) • x + α • (x - a)‖ ≤ ‖(lam - α) • x‖ + ‖α • (x - a)‖ := norm_add_le _ _
    _ = |lam - α| * ‖x‖ + |α| * ‖x - a‖ := by rw [norm_smul, norm_smul, Real.norm_eq_abs,
        Real.norm_eq_abs]

/-- Нормований простір — топологічний векторний простір: додавання й множення на скаляр
неперервні. -/
theorem normed_tvs (V : Type*) [NormedAddCommGroup V] [NormedSpace ℝ V] :
    ContinuousAdd V ∧ ContinuousSMul ℝ V :=
  ⟨inferInstance, inferInstance⟩

/-- (II, 6; 3): `f(x, y) = xy/(x² + y²)` — роздільно неперервна… -/
noncomputable def f (p : ℝ × ℝ) : ℝ := p.1 * p.2 / (p.1 ^ 2 + p.2 ^ 2)

theorem f_axis_x (x : ℝ) : f (x, 0) = 0 := by simp [f]

theorem f_axis_y (y : ℝ) : f (0, y) = 0 := by simp [f]

theorem f_diag (t : ℝ) (ht : t ≠ 0) : f (t, t) = 1 / 2 := by
  have h2 : t ^ 2 ≠ 0 := pow_ne_zero 2 ht
  unfold f
  simp only
  field_simp
  ring

/-- …але не неперервна в нулі: на діагоналі вона стала `1/2`. -/
theorem f_not_continuousAt : ¬ContinuousAt f (0, 0) := by
  intro h
  have h1 := tendsto_one_div_add_atTop_nhds_zero_nat (𝕜 := ℝ)
  have hs : Tendsto (fun n : ℕ => (1 / ((n : ℝ) + 1), 1 / ((n : ℝ) + 1))) atTop (𝓝 (0, 0)) :=
    h1.prodMk_nhds h1
  have hc := h.tendsto.comp hs
  have hconst : (f ∘ fun n : ℕ => (1 / ((n : ℝ) + 1), 1 / ((n : ℝ) + 1))) = fun _ => 1 / 2 := by
    funext n
    exact f_diag _ (by positivity)
  rw [hconst, show f (0, 0) = 0 from f_axis_x 0] at hc
  have := tendsto_nhds_unique tendsto_const_nhds hc
  norm_num at this

/-- Задача 5: діагональ `Δ ⊂ X × X` замкнена ⇔ `X` гаусдорфів. -/
theorem diagonal_closed_iff : T2Space X ↔ IsClosed (diagonal X) :=
  t2_iff_isClosed_diagonal

end Atlas.An0206
