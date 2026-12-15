import Mathlib

/-!
Шварц, т. 1, гл. II §12 — теорема про нерухому точку (Банах): стиски повного простору,
оцінки збіжності, ітерація-стиск, залежність нерухомої точки від параметра.
Нотатка: vault/analysis/02-topology/02.12-fixed-point/an.02.12 Fixed-point theorem.md
-/

namespace Atlas.An0212

open Function Filter Topology NNReal

variable {α : Type*} [MetricSpace α] {K : ℝ≥0} {f : α → α}

/-- (II, 12; 2): у стиску не більше однієї нерухомої точки — навіть без повноти. -/
theorem fixed_unique (hf : ContractingWith K f) {a b : α} (ha : IsFixedPt f a)
    (hb : IsFixedPt f b) : a = b :=
  hf.fixedPoint_unique' ha hb

/-- Теорема 46 (Банах): стиск непорожнього повного простору має єдину нерухому точку. -/
theorem banach [Nonempty α] [CompleteSpace α] (hf : ContractingWith K f) :
    ∃! a, IsFixedPt f a :=
  ⟨ContractingWith.fixedPoint f hf, hf.fixedPoint_isFixedPt, fun _ hy => hf.fixedPoint_unique hy⟩

/-- Послідовні наближення `x, f x, f (f x), …` збігаються до нерухомої точки. -/
theorem iterates_converge [Nonempty α] [CompleteSpace α] (hf : ContractingWith K f) (x : α) :
    Tendsto (fun n => f^[n] x) atTop (𝓝 (ContractingWith.fixedPoint f hf)) :=
  hf.tendsto_iterate_fixedPoint x

/-- (II, 12; 6): апріорна оцінка `d(xₙ, a) ≤ kⁿ/(1 − k) · d(x₀, x₁)`. -/
theorem apriori [Nonempty α] [CompleteSpace α] (hf : ContractingWith K f) (x : α) (n : ℕ) :
    dist (f^[n] x) (ContractingWith.fixedPoint f hf) ≤ dist x (f x) * (K : ℝ) ^ n / (1 - K) :=
  hf.apriori_dist_iterate_fixedPoint_le x n

/-- Зауваження 1°: зсув `x ↦ x + 1` має `k = 1` і не має нерухомих точок. -/
theorem shift_no_fixed (x : ℝ) : ¬IsFixedPt (· + 1) x := by
  intro h
  have : x + 1 = x := h
  linarith

/-- Повнота потрібна: `x ↦ x/2` стискає `]0, 1]`, але нерухомої точки там немає. -/
theorem half_no_fixed {x : ℝ} (hx : x ∈ Set.Ioc (0 : ℝ) 1) : x / 2 ≠ x := by
  intro h
  linarith [hx.1]

/-- Зауваження 2°: якщо ітерація `f^[n]` — стиск, то `f` має єдину нерухому точку. -/
theorem iterate_contraction [Nonempty α] [CompleteSpace α] {n : ℕ}
    (hf : ContractingWith K f^[n]) : ∃! a, IsFixedPt f a :=
  ⟨ContractingWith.fixedPoint f^[n] hf, ContractingWith.isFixedPt_fixedPoint_iterate hf,
    fun _ hy => hf.fixedPoint_unique (hy.iterate n)⟩

/-- Теорема 46₂ (кількісна форма): якщо стиски `f`, `g` зі сталою `k` близькі рівномірно,
`d(f z, g z) ≤ C`, то їхні нерухомі точки близькі: `d(a_f, a_g) ≤ C/(1 − k)`. -/
theorem param_bound [Nonempty α] [CompleteSpace α] {g : α → α} (hf : ContractingWith K f)
    (hg : ContractingWith K g) {C : ℝ} (hfg : ∀ z, dist (f z) (g z) ≤ C) :
    dist (ContractingWith.fixedPoint f hf) (ContractingWith.fixedPoint g hg) ≤ C / (1 - K) :=
  hf.fixedPoint_lipschitz_in_map hg hfg

/-- Задача 1: рівняння `cos x = x` має корінь на `[0, 1]`. -/
theorem dottie_exists : ∃ x ∈ Set.Icc (0 : ℝ) 1, Real.cos x = x := by
  have hc : ContinuousOn (fun x : ℝ => Real.cos x - x) (Set.Icc 0 1) := by fun_prop
  have h0 : (0 : ℝ) ∈ Set.Icc ((fun x : ℝ => Real.cos x - x) 1) ((fun x : ℝ => Real.cos x - x) 0) := by
    simp only [Real.cos_zero, sub_zero, Set.mem_Icc]
    exact ⟨by linarith [Real.cos_le_one 1], zero_le_one⟩
  obtain ⟨c, hc', hc0⟩ := intermediate_value_Icc' (zero_le_one) hc h0
  refine ⟨c, hc', ?_⟩
  simp only at hc0
  linarith

end Atlas.An0212
