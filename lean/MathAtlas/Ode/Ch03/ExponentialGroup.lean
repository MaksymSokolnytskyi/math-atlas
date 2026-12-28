import Mathlib

/-!
# de.03.15 Властивості експоненти (Арнольд, §15, с. 167–172)

* `e^{(t+s)A} = e^{tA}e^{sA}`, похідна; розв'язок `ẋ = Ax` і його єдиність;
* коли `F(h)ᵐ` близьке до `G(h)ᵐ`; формула Ейлера;
* задачі: луна, розмиття, поворотні позиційні коди.
-/

namespace Atlas.De0315

open NormedSpace

section Operators

variable {𝔸 : Type*} [NormedRing 𝔸] [NormedAlgebra ℝ 𝔸] [CompleteSpace 𝔸]

/-- П. 1, (1): групова властивість. -/
theorem exp_group (a : 𝔸) (t s : ℝ) : exp ((t + s) • a) = exp (t • a) * exp (s • a) := by
  let _ := NormedAlgebra.restrictScalars ℚ ℝ 𝔸
  rw [add_smul]
  exact exp_add_of_commute (((Commute.refl a).smul_left t).smul_right s)

/-- П. 1, (2): `d/dt e^{tA} = A e^{tA}`. -/
theorem exp_deriv (a : 𝔸) (t : ℝ) : HasDerivAt (fun u : ℝ => exp (u • a)) (a * exp (t • a)) t :=
  hasDerivAt_exp_smul_const' a t

/-- П. 2: якщо `Y′ = AY`, то `e^{−tA}Y(t)` стала; отже, розв'язок єдиний. -/
theorem solution_unique {a : 𝔸} {y : ℝ → 𝔸} (hy : ∀ t, HasDerivAt y (a * y t) t) (t : ℝ) :
    exp ((-t) • a) * y t = y 0 := by
  have h : ∀ s, HasDerivAt (fun u : ℝ => exp ((-u) • a) * y u) 0 s := fun s => by
    have h1 : HasDerivAt (fun u : ℝ => exp ((-u) • a)) (-(exp ((-s) • a) * a)) s := by
      have h2 := (hasDerivAt_exp_smul_const a (-s)).scomp s (hasDerivAt_neg s)
      rw [neg_one_smul] at h2
      exact h2
    refine (h1.mul (hy s)).congr_deriv ?_
    rw [neg_mul, mul_assoc, neg_add_cancel]
  have h3 := is_const_of_deriv_eq_zero (fun s => (h s).differentiableAt) (fun s => (h s).deriv) t 0
  simpa using h3

omit [NormedAlgebra ℝ 𝔸] [CompleteSpace 𝔸] in
/-- П. 4, узагальнення: телескопічна оцінка `‖Fᵐ − Gᵐ‖ ≤ m·qᵐ⁻¹·‖F − G‖`. -/
theorem power_difference {f g : 𝔸} {q : ℝ} (hq : 1 ≤ q) (hf : ‖f‖ ≤ q) (hg : ‖g‖ ≤ q)
    (h1 : ‖(1 : 𝔸)‖ ≤ 1) (m : ℕ) : ‖f ^ m - g ^ m‖ ≤ m * q ^ (m - 1) * ‖f - g‖ := by
  have pow_le : ∀ (x : 𝔸), ‖x‖ ≤ q → ∀ n : ℕ, ‖x ^ n‖ ≤ q ^ n := fun x hx n => by
    induction n with
    | zero => simpa using h1
    | succ n ih =>
      rw [pow_succ, pow_succ]
      exact (norm_mul_le _ _).trans (mul_le_mul ih hx (norm_nonneg _) (by positivity))
  induction m with
  | zero => simp
  | succ m ih =>
    have e : f ^ (m + 1) - g ^ (m + 1) = f ^ m * (f - g) + (f ^ m - g ^ m) * g := by
      rw [pow_succ, pow_succ]; noncomm_ring
    have b1 : ‖f ^ m * (f - g)‖ ≤ q ^ m * ‖f - g‖ :=
      (norm_mul_le _ _).trans (mul_le_mul_of_nonneg_right (pow_le f hf m) (norm_nonneg _))
    have b2 : ‖(f ^ m - g ^ m) * g‖ ≤ m * q ^ m * ‖f - g‖ := by
      refine (norm_mul_le _ _).trans ((mul_le_mul ih hg (norm_nonneg _) (by positivity)).trans ?_)
      rcases m with _ | m
      · simp
      · simp only [Nat.add_sub_cancel]
        apply le_of_eq; ring
    rw [e]
    refine (norm_add_le _ _).trans ((add_le_add b1 b2).trans ?_)
    simp only [Nat.add_sub_cancel]
    push_cast
    apply le_of_eq; ring

end Operators

/-- П. 5: формула Ейлера. -/
theorem euler (u v : ℝ) :
    Complex.exp (u + v * Complex.I) = Real.exp u * (Real.cos v + Real.sin v * Complex.I) := by
  rw [Complex.exp_add, Complex.exp_mul_I]
  push_cast
  ring

/-- П. 1, задача 1: `e^{A+B} ≠ e^A e^B`, уже слід добутку інший: `tr(e^A e^B) = 3`, а
`tr e^{A+B} = 2 ch 1 > 3`. -/
theorem sum_differs : (3 : ℝ) < 2 * Real.cosh 1 := by
  rw [Real.cosh_eq]
  have h1 := Real.exp_one_gt_d9
  have h2 := Real.exp_neg_one_gt_d9
  linarith

/-- Задача 2: фаза, що накопичилася за `τ`, після відбиття зникає в момент `2τ`. -/
theorem echo (d τ : ℝ) :
    Complex.exp (d * τ * Complex.I) * (starRingEnd ℂ) (Complex.exp (d * τ * Complex.I)) = 1 := by
  rw [← Complex.exp_conj, ← Complex.exp_add]
  simp

/-- Задача 4: якщо добуток `P_mᵀP_n` залежить лише від `n − m` і `P₀ = E`, то `P` — група. -/
theorem relative_code {n : ℕ} {P F : ℝ → Matrix (Fin n) (Fin n) ℝ}
    (h : ∀ s t, (P s).transpose * P t = F (t - s)) (h0 : P 0 = 1) (s t : ℝ) :
    P (s + t) = P s * P t := by
  have hF : ∀ t, F t = P t := fun t => by simpa [h0] using (h 0 t).symm
  have ho : (P s).transpose * P s = 1 := by rw [h, sub_self, hF, h0]
  have ho' : P s * (P s).transpose = 1 := mul_eq_one_comm.mp ho
  have h1 : (P s).transpose * P (s + t) = P t := by rw [h, add_sub_cancel_left, hF]
  rw [← h1, ← mul_assoc, ho', one_mul]

end Atlas.De0315
