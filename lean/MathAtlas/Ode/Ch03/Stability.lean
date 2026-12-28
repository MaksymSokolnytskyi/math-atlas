import Mathlib

/-!
# Арнольд, гл. 3, §23. Стійкість положень рівноваги

Лема про нелінійну добавку; експоненційна оцінка (5); збереження енергії в задачі `ẋ₁ = x₂, ẋ₂ = −x₁ⁿ`;
задачі: регулятор, притримування записів, палиця на пальці, мережа Гопфілда.
-/

namespace Atlas.De0323

/-- Лема п. 4: добавка порядку `r³` при малих `r` з'їдає не більш як половину швидкості спадання. -/
theorem small_perturbation {g C r L1 L2 : ℝ} (h1 : L1 ≤ -2 * g * r ^ 2) (h2 : |L2| ≤ C * r ^ 3)
    (hr : C * r ≤ g) : L1 + L2 ≤ -g * r ^ 2 := by
  have h3 : L2 ≤ C * r ^ 3 := (le_abs_self _).trans h2
  nlinarith [mul_le_mul_of_nonneg_right hr (sq_nonneg r)]

/-- Нерівність (5): якщо `f' ≤ −γ f`, то `f(t) ≤ f(0) e^{−γt}` при `t ≥ 0`. -/
theorem exponential_bound {f f' : ℝ → ℝ} {g : ℝ} (hf : ∀ t, HasDerivAt f (f' t) t)
    (h : ∀ t, f' t ≤ -g * f t) {t : ℝ} (ht : 0 ≤ t) : f t ≤ f 0 * Real.exp (-g * t) := by
  have hd : ∀ s, HasDerivAt (fun s => f s * Real.exp (g * s))
      (f' s * Real.exp (g * s) + f s * (Real.exp (g * s) * g)) s := fun s => by
    have he : HasDerivAt (fun s : ℝ => Real.exp (g * s)) (Real.exp (g * s) * g) s := by
      simpa using ((hasDerivAt_id s).const_mul g).exp
    exact (hf s).mul he
  have hanti : Antitone fun s => f s * Real.exp (g * s) := by
    apply antitone_of_deriv_nonpos fun s => (hd s).differentiableAt
    intro s
    rw [(hd s).deriv]
    nlinarith [h s, Real.exp_pos (g * s)]
  have h0 : f t * Real.exp (g * t) ≤ f 0 * Real.exp (g * 0) := hanti ht
  simp only [mul_zero, Real.exp_zero, mul_one] at h0
  have hpos := Real.exp_pos (g * t)
  rw [neg_mul, Real.exp_neg, ← div_eq_mul_inv, le_div_iff₀ hpos]
  exact h0

/-- Задача 2 автора (с. 216): величина `x₂²/2 + x₁ⁿ⁺¹/(n+1)` не змінюється вздовж розв'язків. -/
theorem energy_conserved {x y : ℝ → ℝ} {t : ℝ} (n : ℕ) (hx : HasDerivAt x (y t) t)
    (hy : HasDerivAt y (-(x t) ^ n) t) :
    HasDerivAt (fun s => y s ^ 2 / 2 + x s ^ (n + 1) / (n + 1)) 0 t := by
  have h := ((hy.pow 2).div_const 2).add ((hx.pow (n + 1)).div_const ((n : ℝ) + 1))
  have hn : (n : ℝ) + 1 ≠ 0 := by positivity
  convert h using 1
  push_cast
  field_simp
  ring

/-- Задача 1: умова `ab > c` для регулятора рівносильна `b J ω₀ / (2F) > m`. -/
theorem governor_condition {b m g s c k J w : ℝ} (hm : 0 < m) (hg : 0 < g) (hs : 0 < s) (hc : 0 < c)
    (hJ : 0 < J) (hw : 0 < w) :
    2 * k * g * s / (J * w) < b / m * (g * s / c) ↔ m * (2 * (k * c)) < b * J * w := by
  have h : b / m * (g * s / c) - 2 * k * g * s / (J * w) =
      g * s / (m * c * J * w) * (b * J * w - m * (2 * (k * c))) := by
    field_simp
  have hp : 0 < g * s / (m * c * J * w) := by positivity
  rw [← sub_pos, h, mul_pos_iff_of_pos_left hp, sub_pos]

/-- Задача 2: `ab > c` для `λ(1 + τ₁λ)(1 + τ₂λ) + K` означає `K < 1/τ₁ + 1/τ₂`. -/
theorem stall_condition {K p q : ℝ} (hp : 0 < p) (hq : 0 < q) :
    K / (p * q) < (1 / p + 1 / q) * (1 / (p * q)) ↔ K < 1 / p + 1 / q := by
  rw [mul_one_div, div_lt_div_iff_of_pos_right (mul_pos hp hq)]

/-- Задача 3: друга похідна функції `(λ² − a)e^{λτ} + p + dλ` не залежить від настройок `p, d`. -/
theorem second_derivative (a p d r x : ℝ) :
    deriv (deriv fun x => (x ^ 2 - a) * Real.exp (x * r) + p + d * x) x =
      Real.exp (x * r) * ((x ^ 2 - a) * r ^ 2 + 4 * x * r + 2) := by
  have he : ∀ x : ℝ, HasDerivAt (fun x : ℝ => Real.exp (x * r)) (Real.exp (x * r) * r) x := fun x => by
    simpa using ((hasDerivAt_id x).mul_const r).exp
  have h2 : ∀ x : ℝ, HasDerivAt (fun x : ℝ => x ^ 2 - a) (2 * x) x := fun x => by
    simpa using (hasDerivAt_pow 2 x).sub_const a
  have h1 : (deriv fun x => (x ^ 2 - a) * Real.exp (x * r) + p + d * x) =
      fun x => 2 * x * Real.exp (x * r) + (x ^ 2 - a) * (Real.exp (x * r) * r) + d := by
    funext x
    have h := (((h2 x).mul (he x)).add_const p).add ((hasDerivAt_id x).const_mul d)
    exact h.deriv.trans (by ring)
  rw [h1]
  have h3 : HasDerivAt (fun x : ℝ => 2 * x) 2 x := by simpa using (hasDerivAt_id x).const_mul (2 : ℝ)
  have h4 := ((h3.mul (he x)).add ((h2 x).mul ((he x).mul_const r))).add_const d
  have h5 := h4.deriv
  simp only [Pi.mul_def, Pi.add_def] at h5
  rw [h5]
  ring

/-- Задача 4: енергія мережі Гопфілда не зростає: `Ė = −Σ sᵢ vᵢ²`, де `sᵢ ≥ 0` — нахили активації. -/
theorem energy_decreases {ι : Type*} (I : Finset ι) (s v : ι → ℝ) (hs : ∀ i ∈ I, 0 ≤ s i) :
    -∑ i ∈ I, s i * v i ^ 2 ≤ 0 :=
  neg_nonpos.2 (Finset.sum_nonneg fun i hi => mul_nonneg (hs i hi) (sq_nonneg _))

end Atlas.De0323
