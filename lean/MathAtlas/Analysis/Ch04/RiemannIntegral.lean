import Mathlib

/-!
Шварц, «Анализ», гл. IV §1 — інтеграл Рімана на прямій.
Нотатка: vault/analysis/04-integral-calculus/04.01-riemann-integral/

mathlib будує інтеграл Бохнера (Лебега для банахових значень); для інтегровних за Ріманом функцій
він збігається з інтегралом Шварца. Тому властивості формулюємо для `∫ x in a..b, f x`.
-/

namespace Atlas.An0401

open MeasureTheory intervalIntegral

variable {E : Type*} [NormedAddCommGroup E] [NormedSpace ℝ E]

/-- Теорема 4 (IV, 1; 14): лінійність. -/
theorem theorem4 {f g : ℝ → E} {a b : ℝ} (hf : IntervalIntegrable f volume a b)
    (hg : IntervalIntegrable g volume a b) (c : ℝ) :
    (∫ x in a..b, (f x + g x)) = (∫ x in a..b, f x) + ∫ x in a..b, g x ∧
      (∫ x in a..b, c • f x) = c • ∫ x in a..b, f x :=
  ⟨integral_add hf hg, integral_smul c f⟩

/-- Теорема 5 (IV, 1; 17): ‖∫f‖ ≤ ∫‖f‖. -/
theorem theorem5 {f : ℝ → E} {a b : ℝ} (hab : a ≤ b) :
    ‖∫ x in a..b, f x‖ ≤ ∫ x in a..b, ‖f x‖ :=
  norm_integral_le_integral_norm hab

/-- Наслідок 3 (IV, 1; 19): ‖∫_{[a,b]} f‖ ≤ (b − a)·sup‖f‖. -/
theorem corollary3 {f : ℝ → E} {a b C : ℝ} (h : ∀ x ∈ Set.uIoc a b, ‖f x‖ ≤ C) :
    ‖∫ x in a..b, f x‖ ≤ C * |b - a| :=
  norm_integral_le_of_norm_le_const h

/-- Наслідок теореми 4 (IV, 1; 16): адитивність за відрізком. -/
theorem additivity {f : ℝ → E} {a b c : ℝ} (h1 : IntervalIntegrable f volume a b)
    (h2 : IntervalIntegrable f volume b c) :
    (∫ x in a..b, f x) + (∫ x in b..c, f x) = ∫ x in a..c, f x :=
  integral_add_adjacent_intervals h1 h2

/-- Наслідок 2 теореми 5: монотонність. -/
theorem corollary2 {f g : ℝ → ℝ} {a b : ℝ} (hab : a ≤ b) (hf : IntervalIntegrable f volume a b)
    (hg : IntervalIntegrable g volume a b) (h : ∀ x ∈ Set.Icc a b, f x ≤ g x) :
    (∫ x in a..b, f x) ≤ ∫ x in a..b, g x :=
  integral_mono_on hab hf hg h

/-- Теорема 6 (IV, 1; 22): ∫ L∘f = L(∫f) для неперервного лінійного L. -/
theorem theorem6 {F : Type*} [NormedAddCommGroup F] [NormedSpace ℝ F] [CompleteSpace E]
    [CompleteSpace F] (L : E →L[ℝ] F) {f : ℝ → E} {a b : ℝ}
    (hf : IntervalIntegrable f volume a b) :
    (∫ x in a..b, L (f x)) = L (∫ x in a..b, f x) :=
  L.intervalIntegral_comp_comm hf

omit [NormedSpace ℝ E] in
/-- Наслідок 2 теореми 8: неперервна функція інтегровна. -/
theorem continuous_integrable {f : ℝ → E} {a b : ℝ} (hf : ContinuousOn f (Set.uIcc a b)) :
    IntervalIntegrable f volume a b :=
  hf.intervalIntegrable

/-- Наслідок 3 теореми 8: монотонна функція інтегровна. -/
theorem monotone_integrable {f : ℝ → ℝ} {a b : ℝ} (hf : Monotone f) :
    IntervalIntegrable f volume a b :=
  hf.intervalIntegrable

/-- Сталі (ступінчаста функція з одним інтервалом): ∫_a^b c = (b − a)·c. -/
theorem step_const [CompleteSpace E] (c : E) (a b : ℝ) : (∫ _ in a..b, c) = (b - a) • c :=
  integral_const c

/-- Зауваження 2°–4°: χ_ℚ не інтегровна за Ріманом, але інтеграл Лебега від неї дорівнює 0. -/
theorem dirichlet_lebesgue (a b : ℝ) :
    (∫ x in a..b, Set.indicator (Set.range ((↑) : ℚ → ℝ)) (fun _ => (1 : ℝ)) x) = 0 := by
  have hnull : volume (Set.range ((↑) : ℚ → ℝ)) = 0 :=
    (Set.countable_range _).measure_zero volume
  rw [intervalIntegral.integral_congr_ae (g := fun _ => (0 : ℝ))]
  · simp
  · have : ∀ᵐ x ∂volume, x ∉ Set.range ((↑) : ℚ → ℝ) := measure_eq_zero_iff_ae_notMem.mp hnull
    filter_upwards [this] with x hx _
    simp only [Set.mem_range, not_exists] at hx
    simp [Set.indicator, hx]

/-- Виноска до теореми про середнє: без g ≥ 0 нерівність ∫fg ≤ M∫g хибна (f = g = x на [−1, 1]). -/
theorem mean_value_needs_sign :
    (∫ x in (-1 : ℝ)..1, x * x) = 2 / 3 ∧ (∫ x in (-1 : ℝ)..1, x) = 0 := by
  constructor
  · have : (fun x : ℝ => x * x) = fun x => x ^ 2 := by ext x; ring
    rw [this, integral_pow]; norm_num
  · rw [integral_id]; norm_num

/-- Середнє значення sin на [0, π] дорівнює 2/π: ∫₀^π sin = 2. -/
theorem mean_sin : (∫ x in (0 : ℝ)..Real.pi, Real.sin x) = 2 := by
  rw [integral_sin]; simp; norm_num

end Atlas.An0401
