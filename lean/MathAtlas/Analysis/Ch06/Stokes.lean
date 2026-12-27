import Mathlib

/-!
# an.06.07 Формула Стокса (Шварц, т. 2, гл. VI §7, с. 213–245)

* розмірність 1: `path_formula` (теорема 39 для гладкого шляху), `half_line` (випадок 2 теореми 37);
* формули Гріна: `green_first`, `green_second`; єдиність: `harmonic_unique`;
* задачі нотатки: `flat_stable`, `tunnel_motion`, `film_bound`, `reciprocity`.
-/

open MeasureTheory intervalIntegral Matrix

namespace Atlas.An0607

variable {E F : Type*} [NormedAddCommGroup E] [NormedSpace ℝ E] [NormedAddCommGroup F]
  [NormedSpace ℝ F] [CompleteSpace F]

/-- `∫_M df = f(M(β)) − f(M(α))`. -/
theorem path_formula (f : E → F) (f' : E → E →L[ℝ] F) (M M' : ℝ → E) (α β : ℝ)
    (hf : ∀ x, HasFDerivAt f (f' x) x) (hM : ∀ t, HasDerivAt M (M' t) t)
    (hf' : Continuous f') (hM' : Continuous M') :
    ∫ t in α..β, f' (M t) (M' t) = f (M β) - f (M α) := by
  have hc : Continuous M := continuous_iff_continuousAt.mpr fun t => (hM t).continuousAt
  exact integral_eq_sub_of_hasDerivAt (fun t _ => (hf (M t)).comp_hasDerivAt t (hM t))
    (((hf'.comp hc).clm_apply hM').intervalIntegrable _ _)

/-- Випадок 2 у розмірності 1: `∫_{x ≤ 0} f′ = f(0)`, якщо `f` зникає на `−∞`. -/
theorem half_line (f f' : ℝ → ℝ) (hf : ∀ x, HasDerivAt f (f' x) x)
    (hi : IntegrableOn f' (Set.Iic 0)) (h0 : Filter.Tendsto f Filter.atBot (nhds 0)) :
    ∫ x in Set.Iic 0, f' x = f 0 := by
  rw [integral_Iic_of_hasDerivAt_of_tendsto' (fun x _ => hf x) hi h0, sub_zero]

theorem green_first (u u' w' w'' : ℝ → ℝ) (a b : ℝ) (hu : ∀ x, HasDerivAt u (u' x) x)
    (hw : ∀ x, HasDerivAt w' (w'' x) x) (cu : Continuous u') (cw : Continuous w'') :
    u b * w' b - u a * w' a = (∫ x in a..b, u' x * w' x) + ∫ x in a..b, u x * w'' x := by
  have h := integral_mul_deriv_eq_deriv_mul (fun x _ => hu x) (fun x _ => hw x)
    (cu.intervalIntegrable a b) (cw.intervalIntegrable a b)
  rw [h]
  ring

theorem green_second (u u' u'' w w' w'' : ℝ → ℝ) (a b : ℝ) (hu : ∀ x, HasDerivAt u (u' x) x)
    (hu' : ∀ x, HasDerivAt u' (u'' x) x) (hw : ∀ x, HasDerivAt w (w' x) x)
    (hw' : ∀ x, HasDerivAt w' (w'' x) x) (cu : Continuous u') (cu' : Continuous u'')
    (cw : Continuous w') (cw' : Continuous w'') :
    (u b * w' b - w b * u' b) - (u a * w' a - w a * u' a) =
      (∫ x in a..b, u x * w'' x) - ∫ x in a..b, w x * u'' x := by
  have h1 := green_first u u' w' w'' a b hu hw' cu cw'
  have h2 := green_first w w' u' u'' a b hw hu' cw cu'
  have h3 : ∫ x in a..b, u' x * w' x = ∫ x in a..b, w' x * u' x := by
    simp only [mul_comm]
  linarith

/-- Нульова енергія ⇒ градієнт нуль: крок доведення єдиності. -/
theorem harmonic_unique (g : ℝ → ℝ) (a b : ℝ) (hab : a < b) (hg : Continuous g)
    (h : ∫ x in a..b, g x ^ 2 = 0) : ∀ x ∈ Set.Icc a b, g x = 0 := by
  by_contra hne
  push Not at hne
  obtain ⟨c, hc, hgc⟩ := hne
  have : 0 < ∫ x in a..b, g x ^ 2 :=
    integral_pos hab (hg.pow 2).continuousOn (fun x _ => sq_nonneg _) ⟨c, hc, by positivity⟩
  linarith

/-- Колода густини `d` плаває рівно, якщо метацентр вищий за центр мас: `6d(1 − d) < 1`. -/
theorem flat_stable (d : ℝ) (hd : 0 < d) :
    (1 - d) / 2 < 1 / 12 / d ↔ 6 * d * (1 - d) < 1 := by
  rw [lt_div_iff₀ hd]
  constructor <;> intro h <;> linarith

/-- Рух у тунелі: `x″ = −(g/R)x`. -/
theorem tunnel_motion (R k t : ℝ) :
    HasDerivAt (fun s => R * Real.cos (k * s)) (-(R * k * Real.sin (k * t))) t ∧
      HasDerivAt (fun s => -(R * k * Real.sin (k * s))) (-(k ^ 2) * (R * Real.cos (k * t))) t := by
  have h : HasDerivAt (fun s : ℝ => k * s) k t := by
    simpa using (hasDerivAt_id t).const_mul k
  constructor
  · convert (h.cos.const_mul R) using 1
    ring
  · convert (h.sin.const_mul (R * k)).neg using 1
    ring

/-- Потік одиничної нормалі плівки крізь іншу поверхню не більший за її площу. -/
theorem film_bound (a b c d : ℝ) :
    1 + a * c + b * d ≤ √(1 + a ^ 2 + b ^ 2) * √(1 + c ^ 2 + d ^ 2) := by
  rw [← Real.sqrt_mul (by positivity)]
  apply Real.le_sqrt_of_sq_le
  nlinarith [sq_nonneg (a - c), sq_nonneg (b - d), sq_nonneg (a * d - b * c)]

/-- Взаємність: `L` симетрична, `Lu = i`, `Lw = j` ⇒ `u·j = w·i`. -/
theorem reciprocity {n : Type*} [Fintype n] (L : Matrix n n ℝ) (hL : L.IsSymm)
    (u w i j : n → ℝ) (hu : L *ᵥ u = i) (hw : L *ᵥ w = j) : u ⬝ᵥ j = w ⬝ᵥ i := by
  rw [← hu, ← hw, dotProduct_mulVec, ← mulVec_transpose, hL.eq, dotProduct_comm]

end Atlas.An0607
