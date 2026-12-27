import Mathlib

/-!
# an.05.04 Лінійні рівняння зі сталими коефіцієнтами (Шварц, т. 2, гл. V §4, с. 58–77)

* теорема 16: `exp(A + B) = exp A · exp B` для комутуючих (`exp_add`), похідна (`deriv_exp`);
* (V, 4; 40): оператор `d/dx − r` знижує степінь (`lower_degree`);
* межа стійкості кубічного рівняння: корінь `iω` ⇒ `ab = c` (`cubic_boundary`);
* явна схема Ейлера: `|1 − hλ| ≤ 1 ⇔ 0 ≤ hλ ≤ 2` (`euler_stable`).
-/

namespace Atlas.An0504

variable {𝔸 : Type*} [NormedRing 𝔸] [NormedAlgebra ℝ 𝔸] [CompleteSpace 𝔸]

/-- (V, 4; 4): експонента суми комутуючих операторів. -/
theorem exp_add {A B : 𝔸} (h : Commute A B) :
    NormedSpace.exp (A + B) = NormedSpace.exp A * NormedSpace.exp B := by
  let _ := NormedAlgebra.restrictScalars ℚ ℝ 𝔸
  exact NormedSpace.exp_add_of_commute h

/-- (V, 4; 10): `d/dx exp(xA) = exp(xA)·A`. -/
theorem deriv_exp (A : 𝔸) (x : ℝ) :
    HasDerivAt (fun t : ℝ => NormedSpace.exp (t • A)) (NormedSpace.exp (x • A) * A) x :=
  hasDerivAt_exp_smul_const A x

/-- (V, 4; 40): `(d/dx − r)(x^{k+1}/(k+1)! · e^{rx}) = x^k/k! · e^{rx}`. -/
theorem lower_degree (r : ℝ) (k : ℕ) (x : ℝ) :
    HasDerivAt (fun t : ℝ => t ^ (k + 1) / (k + 1).factorial * Real.exp (r * t))
      (r * (x ^ (k + 1) / (k + 1).factorial * Real.exp (r * x)) +
        x ^ k / k.factorial * Real.exp (r * x)) x := by
  have h1 : HasDerivAt (fun t : ℝ => t ^ (k + 1) / ((k + 1).factorial : ℝ))
      (((k + 1 : ℕ) : ℝ) * x ^ k / ((k + 1).factorial : ℝ)) x := by
    simpa using (hasDerivAt_pow (k + 1) x).div_const ((k + 1).factorial : ℝ)
  have h2 : HasDerivAt (fun t : ℝ => Real.exp (r * t)) (Real.exp (r * x) * r) x := by
    simpa using ((hasDerivAt_id x).const_mul r).exp
  have h := h1.mul h2
  have hk : (k.factorial : ℝ) ≠ 0 := by positivity
  have hk1 : ((k : ℝ) + 1) ≠ 0 := by positivity
  convert h using 1
  rw [Nat.factorial_succ]
  push_cast
  field_simp
  ring

/-- Задача 3: якщо `z³ + az² + bz + c` має корінь `iω`, `ω ≠ 0`, то `ab = c`. -/
theorem cubic_boundary {a b c w : ℝ} (hw : w ≠ 0) (hre : c - a * w ^ 2 = 0)
    (him : b * w - w ^ 3 = 0) : a * b = c := by
  have hb : b = w ^ 2 := by
    have h : w * (b - w ^ 2) = 0 := by linarith [him]
    rcases mul_eq_zero.mp h with h | h
    · exact absurd h hw
    · linarith
  rw [hb]
  linarith

/-- Задача 5: явна схема Ейлера для `y' = −λy` стійка рівно при `0 ≤ hλ ≤ 2`. -/
theorem euler_stable (s : ℝ) : |1 - s| ≤ 1 ↔ 0 ≤ s ∧ s ≤ 2 := by
  rw [abs_le]
  constructor
  · rintro ⟨h1, h2⟩
    constructor <;> linarith
  · rintro ⟨h1, h2⟩
    constructor <;> linarith

end Atlas.An0504
