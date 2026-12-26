import Mathlib

/-!
# an.04.10 Кратні інтеграли в ℝⁿ, об'єми, заміна змінних (Шварц, гл. IV §10, с. 742–777)

* теорема 102 (у формі наслідку 2, (IV, 10; 1)) — `thm102`;
* теорема 102₂ (образ множини, де якобіан нульовий, має міру нуль) — `thm102_2`;
* наслідок 4 (інваріантність щодо зсувів) — `cor4`;
* наслідок 5 (mes ξ(A) = |Δ| mes A) — `cor5`; гомотетія `mes kA = |k|ⁿ mes A` — `homothety`;
* полярні координати (IV, 10; 17) — `polar`;
* тотожність Лагранжа (IV, 10; 27)–(28) для N = 2 і N = 3 — `lagrange2`, `lagrange3`;
* нерівність Адамара (IV, 10; 28₂) — `hadamard` (через форму об'єму), для 2 × 2 — `hadamard2`;
* радіальні функції (IV, 10; 58) — `radial_integrable`, `radial`.
-/

namespace Atlas.An0410

open MeasureTheory Module
open scoped Pointwise

/-- Теорема 102 / наслідок 2: заміна змінних для ін'єктивного диференційовного `ξ` на
вимірній `s`: `∫_{ξ(s)} f dx = ∫_s |det ξ'(t)| f(ξ(t)) dt`. -/
theorem thm102 {E F : Type*} [NormedAddCommGroup E] [NormedSpace ℝ E] [FiniteDimensional ℝ E]
    [MeasurableSpace E] [BorelSpace E] [NormedAddCommGroup F] [NormedSpace ℝ F]
    (μ : Measure E) [μ.IsAddHaarMeasure] {s : Set E} {ξ : E → E} {ξ' : E → E →L[ℝ] E}
    (hs : MeasurableSet s) (hξ' : ∀ x ∈ s, HasFDerivWithinAt ξ (ξ' x) s x)
    (hξ : Set.InjOn ξ s) (f : E → F) :
    ∫ x in ξ '' s, f x ∂μ = ∫ t in s, |(ξ' t).det| • f (ξ t) ∂μ :=
  integral_image_eq_integral_abs_det_fderiv_smul μ hs hξ' hξ f

/-- Теорема 102₂: образ множини, де якобіан дорівнює нулю, має міру нуль. -/
theorem thm102_2 {E : Type*} [NormedAddCommGroup E] [NormedSpace ℝ E] [FiniteDimensional ℝ E]
    [MeasurableSpace E] [BorelSpace E] (μ : Measure E) [μ.IsAddHaarMeasure] {s : Set E}
    {ξ : E → E} {ξ' : E → E →L[ℝ] E} (hξ' : ∀ x ∈ s, HasFDerivWithinAt ξ (ξ' x) s x)
    (h0 : ∀ x ∈ s, (ξ' x).det = 0) : μ (ξ '' s) = 0 :=
  addHaar_image_eq_zero_of_det_fderivWithin_eq_zero μ hξ' h0

/-- Наслідок 5: `mes ξ(A) = |det ξ| · mes A` для лінійного `ξ`. -/
theorem cor5 {E : Type*} [NormedAddCommGroup E] [NormedSpace ℝ E] [FiniteDimensional ℝ E]
    [MeasurableSpace E] [BorelSpace E] (μ : Measure E) [μ.IsAddHaarMeasure] (ξ : E →ₗ[ℝ] E)
    (A : Set E) : μ (ξ '' A) = ENNReal.ofReal |LinearMap.det ξ| * μ A :=
  Measure.addHaar_image_linearMap μ ξ A

/-- Гомотетія: `mes (k • A) = |k|ⁿ · mes A`. -/
theorem homothety {E : Type*} [NormedAddCommGroup E] [NormedSpace ℝ E] [FiniteDimensional ℝ E]
    [MeasurableSpace E] [BorelSpace E] (μ : Measure E) [μ.IsAddHaarMeasure] (k : ℝ) (A : Set E) :
    μ (k • A) = ENNReal.ofReal (|k| ^ finrank ℝ E) * μ A :=
  by rw [Measure.addHaar_smul μ k A, abs_pow]

/-- Наслідок 4: міра Лебега інваріантна щодо зсувів. -/
theorem cor4 {n : ℕ} (a : Fin n → ℝ) (A : Set (Fin n → ℝ)) :
    volume ((fun x => a + x) '' A) = volume A := by
  simp [Set.image_add_left, measure_preimage_add]

/-- (IV, 10; 17): полярні координати. -/
theorem polar {F : Type*} [NormedAddCommGroup F] [NormedSpace ℝ F] (f : ℝ × ℝ → F) :
    (∫ p in polarCoord.target, p.1 • f (polarCoord.symm p)) = ∫ p, f p :=
  integral_comp_polarCoord_symm f

/-- (IV, 10; 27)–(28), `N = 2`. -/
theorem lagrange2 (x₁ x₂ y₁ y₂ : ℝ) :
    (x₁ ^ 2 + x₂ ^ 2) * (y₁ ^ 2 + y₂ ^ 2) - (x₁ * y₁ + x₂ * y₂) ^ 2 = (x₁ * y₂ - x₂ * y₁) ^ 2 := by
  ring

/-- (IV, 10; 27)–(28), `N = 3`: сума квадратів площ проєкцій на координатні площини. -/
theorem lagrange3 (x₁ x₂ x₃ y₁ y₂ y₃ : ℝ) :
    (x₁ ^ 2 + x₂ ^ 2 + x₃ ^ 2) * (y₁ ^ 2 + y₂ ^ 2 + y₃ ^ 2) - (x₁ * y₁ + x₂ * y₂ + x₃ * y₃) ^ 2 =
      (x₁ * y₂ - x₂ * y₁) ^ 2 + (x₁ * y₃ - x₃ * y₁) ^ 2 + (x₂ * y₃ - x₃ * y₂) ^ 2 := by
  ring

/-- (IV, 10; 28₂) для `2 × 2`: `|ad − bc| ≤ √(a² + b²) √(c² + d²)`. -/
theorem hadamard2 (a b c d : ℝ) :
    |a * d - b * c| ≤ Real.sqrt (a ^ 2 + b ^ 2) * Real.sqrt (c ^ 2 + d ^ 2) := by
  rw [← Real.sqrt_mul (by positivity), ← Real.sqrt_sq_eq_abs]
  apply Real.sqrt_le_sqrt
  nlinarith [sq_nonneg (a * c + b * d)]

/-- Нерівність Адамара (28₂): модуль форми об'єму не перевищує добутку довжин ребер. -/
theorem hadamard {n : ℕ} {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E]
    [Fact (finrank ℝ E = n)] (o : Orientation ℝ E (Fin n)) (v : Fin n → E) :
    |o.volumeForm v| ≤ ∏ i, ‖v i‖ :=
  o.abs_volumeForm_apply_le v

/-- Наслідок 2 теореми 108: `f(‖x‖)` інтегровна на `E` ⇔ `t^(N-1) f(t)` інтегровна на `(0, ∞)`. -/
theorem radial_integrable {E F : Type*} [NormedAddCommGroup E] [NormedSpace ℝ E]
    [FiniteDimensional ℝ E] [Nontrivial E] [MeasurableSpace E] [BorelSpace E]
    [NormedAddCommGroup F] [NormedSpace ℝ F] (μ : Measure E) [μ.IsAddHaarMeasure] {f : ℝ → F} :
    Integrable (fun x => f ‖x‖) μ ↔
      IntegrableOn (fun t : ℝ => t ^ (finrank ℝ E - 1) • f t) (Set.Ioi 0) :=
  integrable_fun_norm_addHaar μ

/-- Формула (IV, 10; 58) з `S_N = N · vol(B₁)` (наслідок 3 теореми 108). -/
theorem radial {E F : Type*} [NormedAddCommGroup E] [NormedSpace ℝ E]
    [FiniteDimensional ℝ E] [Nontrivial E] [MeasurableSpace E] [BorelSpace E]
    [NormedAddCommGroup F] [NormedSpace ℝ F] (μ : Measure E) [μ.IsAddHaarMeasure] (f : ℝ → F) :
    ∫ x, f ‖x‖ ∂μ = finrank ℝ E • μ.real (Metric.ball 0 1) •
      ∫ t in Set.Ioi (0 : ℝ), t ^ (finrank ℝ E - 1) • f t :=
  integral_fun_norm_addHaar μ f

end Atlas.An0410
