import Mathlib

/-!
# Шварц, гл. III §5: формула скінченних приростів

Нерівність скінченних приростів (теорема 13) і наслідки 1–2, контрприклад e^{2πix} до рівності,
теорема 14 (похідна як границя похідних) у дійсному випадку.
-/

open Real Complex

namespace Atlas.An0305

variable {E F : Type*} [NormedAddCommGroup E] [NormedSpace ℝ E] [NormedAddCommGroup F]
  [NormedSpace ℝ F]

set_option linter.unusedSectionVars false

/-- Теорема 13, (III, 5; 1): ‖f(y) − f(x)‖ ≤ M‖y − x‖ на опуклій множині з ‖f'‖ ≤ M. -/
theorem mean_value_ineq {f : E → F} {f' : E → E →L[ℝ] F} {s : Set E} {M : ℝ}
    (hf : ∀ x ∈ s, HasFDerivWithinAt f (f' x) s x) (hM : ∀ x ∈ s, ‖f' x‖ ≤ M)
    (hs : Convex ℝ s) {x y : E} (hx : x ∈ s) (hy : y ∈ s) :
    ‖f y - f x‖ ≤ M * ‖y - x‖ :=
  hs.norm_image_sub_le_of_norm_hasFDerivWithin_le hf hM hx hy

/-- Наслідок 1, (III, 5; 8): ‖f(y) − f(x) − L(y − x)‖ ≤ ω‖y − x‖, ω = sup ‖f' − L‖. -/
theorem mean_value_linear {f : E → F} {f' : E → E →L[ℝ] F} {s : Set E} {ω : ℝ}
    {L : E →L[ℝ] F} (hf : ∀ x ∈ s, HasFDerivWithinAt f (f' x) s x)
    (hω : ∀ x ∈ s, ‖f' x - L‖ ≤ ω) (hs : Convex ℝ s) {x y : E} (hx : x ∈ s) (hy : y ∈ s) :
    ‖f y - f x - L (y - x)‖ ≤ ω * ‖y - x‖ :=
  hs.norm_image_sub_le_of_norm_hasFDerivWithin_le' hf hω hx hy

/-- Наслідок 2: на опуклій множині обмежена похідна ⇒ ліпшицевість. -/
theorem lipschitz_of_bounded_deriv {f : E → F} {f' : E → E →L[ℝ] F} {s : Set E} {M : NNReal}
    (hf : ∀ x ∈ s, HasFDerivWithinAt f (f' x) s x) (hM : ∀ x ∈ s, ‖f' x‖₊ ≤ M)
    (hs : Convex ℝ s) : LipschitzOnWith M f s :=
  hs.lipschitzOnWith_of_nnNorm_hasFDerivWithin_le hf hM

/-- Лема (III, 5; 3) у формі для кривої: ‖f(b) − f(a)‖ ≤ C(b − a), якщо ‖f'‖ ≤ C. -/
theorem curve_bound {f f' : ℝ → F} {a b C : ℝ} (hab : a ≤ b)
    (hf : ∀ x ∈ Set.Icc a b, HasDerivWithinAt f (f' x) (Set.Icc a b) x)
    (hC : ∀ x ∈ Set.Ico a b, ‖f' x‖ ≤ C) : ‖f b - f a‖ ≤ C * (b - a) :=
  norm_image_sub_le_of_norm_deriv_le_segment' hf hC b ⟨hab, le_rfl⟩

/-- Рівність Лагранжа не переноситься на ℂ: e^{2πix} має рівні значення в 0 і 1 … -/
theorem circle_endpoints : Complex.exp (2 * π * I * (1 : ℝ)) = Complex.exp (2 * π * I * (0 : ℝ)) := by
  simp [Complex.exp_two_pi_mul_I]

/-- … а похідна 2πi·e^{2πix} ніде не дорівнює нулю. -/
theorem circle_deriv_ne_zero (x : ℝ) : 2 * π * I * Complex.exp (2 * π * I * x) ≠ 0 := by
  have hpi : (2 * π * I : ℂ) ≠ 0 := by
    simp [Real.pi_ne_zero, Complex.I_ne_zero]
  exact mul_ne_zero hpi (Complex.exp_ne_zero _)

/-- Теорема 14 (дійсна змінна): якщо f неперервна в x, диференційовна поза x і f' → g(x),
то f'(x) = g(x). -/
theorem deriv_of_limit {f g : ℝ → F} {x : ℝ} (hf : ∀ y, y ≠ x → HasDerivAt f (g y) y)
    (hfc : ContinuousAt f x) (hg : ContinuousAt g x) : HasDerivAt f (g x) x :=
  hasDerivAt_of_hasDerivAt_of_ne hf hfc hg

end Atlas.An0305
