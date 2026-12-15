import Mathlib

/-!
# Шварц, гл. II §15: функціональні простори, поточкова й рівномірна збіжність

У mathlib простір обмежених неперервних відображень — `α →ᵇ β` (`BoundedContinuousFunction`)
з sup-метрикою (II, 15; 3); рівномірна збіжність — `TendstoUniformly`, локально рівномірна —
`TendstoLocallyUniformly`.
-/

set_option linter.unusedSectionVars false

namespace Atlas.An0215

open Filter Topology BoundedContinuousFunction

/-- Наслідок 2 теореми 65 (і теорема 64): якщо `F` повний, то простір `(F^E)_bc` обмежених
неперервних відображень із sup-метрикою повний. -/
theorem bc_complete (E F : Type*) [TopologicalSpace E] [MetricSpace F] [CompleteSpace F] :
    CompleteSpace (BoundedContinuousFunction E F) :=
  inferInstance

/-- Наслідок 3: якщо `F` банахів, то `(F^E)_bc` — банахів простір. -/
theorem bc_banach (E F : Type*) [TopologicalSpace E] [NormedAddCommGroup F] [CompleteSpace F] :
    CompleteSpace (BoundedContinuousFunction E F) :=
  inferInstance

/-- Рівномірна збіжність тягне поточкову. -/
theorem uniform_pointwise {E F ι : Type*} [UniformSpace F] {f : ι → E → F} {g : E → F}
    {p : Filter ι} (h : TendstoUniformly f g p) (x : E) :
    Tendsto (fun n => f n x) p (𝓝 (g x)) :=
  h.tendsto_at x

/-- Теорема 65: рівномірна границя неперервних функцій неперервна. -/
theorem continuous_of_uniform {E F : Type*} [TopologicalSpace E] [UniformSpace F]
    {f : ℕ → E → F} {g : E → F} (h : TendstoUniformly f g atTop) (hf : ∀ n, Continuous (f n)) :
    Continuous g :=
  h.continuous (Frequently.of_forall hf)

/-- Теорема 65 для локально рівномірної збіжності. -/
theorem continuous_of_locally_uniform {E F : Type*} [TopologicalSpace E] [UniformSpace F]
    {f : ℕ → E → F} {g : E → F} (h : TendstoLocallyUniformly f g atTop)
    (hf : ∀ n, Continuous (f n)) : Continuous g :=
  h.continuous (Frequently.of_forall hf)

/-- С. 153: на локально компактному просторі локально рівномірна збіжність ⟺ рівномірна
на кожному компакті. -/
theorem locally_uniform_iff_compact {E F : Type*} [TopologicalSpace E] [LocallyCompactSpace E]
    [UniformSpace F] {f : ℕ → E → F} {g : E → F} :
    TendstoLocallyUniformly f g atTop ↔ ∀ K, IsCompact K → TendstoUniformlyOn f g atTop K :=
  tendstoLocallyUniformly_iff_forall_isCompact

/-- Теорема 66: при рівномірній збіжності границі можна переставити. -/
theorem limit_interchange {E F : Type*} [UniformSpace F] {f : ℕ → E → F} {g : E → F}
    {q : Filter E} {L : ℕ → F} {l : F} (h : TendstoUniformly f g atTop)
    (hL : ∀ n, Tendsto (f n) q (𝓝 (L n))) (hl : Tendsto L atTop (𝓝 l)) : Tendsto g q (𝓝 l) :=
  h.tendsto_of_eventually_tendsto (Eventually.of_forall hL) hl

/-- Ознака Вейєрштрасса (с. 160): нормально збіжний ряд функцій збігається рівномірно. -/
theorem weierstrass_m_test {E F : Type*} [NormedAddCommGroup F] [CompleteSpace F]
    {u : ℕ → ℝ} {f : ℕ → E → F} (hu : Summable u) (hfu : ∀ n x, ‖f n x‖ ≤ u n) :
    TendstoUniformly (fun t x => ∑ n ∈ t, f n x) (fun x => ∑' n, f n x) atTop :=
  tendstoUniformly_tsum hu hfu

/-- Ознака Вейєрштрасса + теорема 65: сума нормально збіжного ряду неперервних функцій
неперервна. -/
theorem continuous_normal_sum {E F : Type*} [TopologicalSpace E] [NormedAddCommGroup F]
    [CompleteSpace F] {u : ℕ → ℝ} {f : ℕ → E → F} (hf : ∀ n, Continuous (f n))
    (hu : Summable u) (hfu : ∀ n x, ‖f n x‖ ≤ u n) : Continuous fun x => ∑' n, f n x :=
  continuous_tsum hf hu hfu

/-- Теорема 67 (Абель): якщо `Σ aₙ` збігається до `l`, то `Σ aₙ xⁿ → l` при `x → 1⁻`. -/
theorem abel {a : ℕ → ℝ} {l : ℝ}
    (h : Tendsto (fun n => ∑ i ∈ Finset.range n, a i) atTop (𝓝 l)) :
    Tendsto (fun x => ∑' n, a n * x ^ n) (𝓝[<] 1) (𝓝 l) :=
  Real.tendsto_tsum_powerSeries_nhdsWithin_lt h

/-- (II, 15; 30): ряд Лейбніца для π/4. -/
theorem leibniz :
    Tendsto (fun k => ∑ i ∈ Finset.range k, (-1 : ℝ) ^ i / (2 * i + 1)) atTop (𝓝 (Real.pi / 4)) :=
  Real.tendsto_sum_pi_div_four

end Atlas.An0215
