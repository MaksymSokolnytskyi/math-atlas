import Mathlib

/-!
# Шварц, гл. III §7: формула Тейлора, максимум і мінімум

Тейлор із залишком Лагранжа (теорема 20A) і оцінка залишку (теорема 20) для функцій дійсної
змінної, теорема Ферма (23), теорема 22 при m = 0, приклади до теореми 24.
-/

namespace Atlas.An0307

/-- Теорема 20A (n = 1 у Шварца): залишок у формі Лагранжа. -/
theorem taylor_lagrange {f : ℝ → ℝ} {x x₀ : ℝ} {n : ℕ} (hx : x₀ ≠ x)
    (hf : ContDiffOn ℝ n f (Set.uIcc x₀ x))
    (hd : DifferentiableOn ℝ (iteratedDerivWithin n f (Set.uIcc x₀ x)) (Set.uIoo x₀ x)) :
    ∃ x' ∈ Set.uIoo x₀ x, f x - taylorWithinEval f n (Set.uIcc x₀ x) x₀ x =
      iteratedDerivWithin (n + 1) f (Set.uIcc x₀ x) x' * (x - x₀) ^ (n + 1) / (n + 1).factorial :=
  taylor_mean_remainder_lagrange hx hf hd

/-- Теорема 20 для кривої (III, 7; 2) — у mathlib зі сталою 1/n! замість 1/(n+1)!. -/
theorem taylor_bound {E : Type*} [NormedAddCommGroup E] [NormedSpace ℝ E] {f : ℝ → E}
    {a b C x : ℝ} {n : ℕ} (hf : ContDiffOn ℝ (n + 1) f (Set.Icc a b)) (hx : x ∈ Set.Icc a b)
    (hC : ∀ y ∈ Set.Icc a b, ‖iteratedDerivWithin (n + 1) f (Set.Icc a b) y‖ ≤ C) :
    ‖f x - taylorWithinEval f n (Set.Icc a b) a x‖ ≤ C * (x - a) ^ (n + 1) / n.factorial :=
  taylor_mean_remainder_bound hf hx hC

/-- Теорема 23 (Ферма): у точці локального максимуму f'(a) = 0. -/
theorem fermat_max {E : Type*} [NormedAddCommGroup E] [NormedSpace ℝ E] {f : E → ℝ} {a : E}
    (h : IsLocalMax f a) : fderiv ℝ f a = 0 :=
  h.fderiv_eq_zero

/-- Теорема 23 для мінімуму. -/
theorem fermat_min {E : Type*} [NormedAddCommGroup E] [NormedSpace ℝ E] {f : E → ℝ}
    {f' : StrongDual ℝ E} {a : E} (h : IsLocalMin f a) (hf : HasFDerivAt f f' a) : f' = 0 :=
  h.hasFDerivAt_eq_zero hf

/-- Теорема 22 при m = 0: f' ≡ 0 на відкритій зв'язній множині ⇒ f стала. -/
theorem const_of_zero_deriv {E G : Type*} [NormedAddCommGroup E] [NormedSpace ℝ E]
    [NormedAddCommGroup G] [NormedSpace ℝ G] {f : E → G} {s : Set E} (hs : IsOpen s)
    (hc : IsPreconnected s) (hf : DifferentiableOn ℝ f s) (h0 : Set.EqOn (fderiv ℝ f) 0 s)
    {x y : E} (hx : x ∈ s) (hy : y ∈ s) : f x = f y :=
  hs.is_const_of_fderiv_eq_zero hc hf h0 hx hy

/-- (III, 7; 36): f = −(x² + y⁴) має строгий максимум у нулі, хоча форма −X² не від'ємно
визначена. -/
theorem quartic_max (x y : ℝ) : -(x ^ 2 + y ^ 4) ≤ -((0 : ℝ) ^ 2 + (0 : ℝ) ^ 4) := by
  have : 0 ≤ x ^ 2 + y ^ 4 := by positivity
  linarith

/-- (III, 7; 38): f = −x² + y⁴ задовольняє необхідну умову (III, 7; 27), але максимуму в нулі
немає: f(0, y) > 0 = f(0, 0) при y ≠ 0. -/
theorem quartic_no_max (y : ℝ) (hy : y ≠ 0) : -(0 : ℝ) ^ 2 + y ^ 4 > -(0 : ℝ) ^ 2 + 0 ^ 4 := by
  have : 0 < y ^ 4 := by positivity
  simpa using this

/-- Сідло xy (виноска, с. 290): уздовж y = kx функція kx² — мінімум при k > 0. -/
theorem saddle_along_line (k x : ℝ) (hk : 0 < k) : 0 ≤ x * (k * x) := by
  have : x * (k * x) = k * x ^ 2 := by ring
  rw [this]; positivity

end Atlas.An0307
