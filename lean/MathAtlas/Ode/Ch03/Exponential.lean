import Mathlib

/-!
# de.03.14 Показникова функція (Арнольд, §14, с. 160–167)

* зсув многочлена; експоненти діагональної матриці й оператора з `A² = 0`; єдиність квазімногочлена;
* задачі: ліфт, градієнтний стрижень, похідна на краю, ланцюжок етапів.
-/

namespace Atlas.De0314

open Matrix

/-- П. 6: зсунутий многочлен — сума Тейлора `Σ tᵏ/k!·p⁽ᵏ⁾(x)`. -/
theorem taylor_shift (p : Polynomial ℝ) (x t : ℝ) :
    p.eval (x + t) =
      ∑ k ∈ Finset.range (p.natDegree + 1), t ^ k / k.factorial * (Polynomial.derivative^[k] p).eval x := by
  have h := Polynomial.taylor_eval x p t
  rw [add_comm t x] at h
  rw [← h, Polynomial.eval_eq_sum_range, Polynomial.natDegree_taylor]
  refine Finset.sum_congr rfl fun k _ => ?_
  rw [Polynomial.taylor_coeff]
  have h2 : (k.factorial : ℝ) * (Polynomial.hasseDeriv k p).eval x =
      (Polynomial.derivative^[k] p).eval x := by
    rw [← Polynomial.factorial_smul_hasseDeriv]
    simp
  have h3 : (k.factorial : ℝ) ≠ 0 := by exact_mod_cast k.factorial_ne_zero
  rw [← h2]
  field_simp

/-- П. 7: експонента діагональної матриці діагональна. -/
theorem exp_diagonal {n : ℕ} (d : Fin n → ℝ) :
    NormedSpace.exp (diagonal d) = diagonal (NormedSpace.exp d) :=
  Matrix.exp_diagonal d

/-- П. 8: якщо `A² = 0`, то `e^A = E + A`. -/
theorem exp_square_zero {E : Type*} [NormedRing E] [NormedAlgebra ℚ E] [CompleteSpace E] {a : E}
    (h : a ^ 2 = 0) : NormedSpace.exp a = 1 + a := by
  rw [NormedSpace.exp_eq_tsum ℚ]
  change ∑' n : ℕ, ((n.factorial : ℚ)⁻¹) • a ^ n = 1 + a
  rw [tsum_eq_sum (s := Finset.range 2)]
  · simp [Finset.sum_range_succ]
  · intro k hk
    obtain ⟨j, rfl⟩ := Nat.exists_eq_add_of_le (by simp at hk; omega : 2 ≤ k)
    rw [pow_add, h, zero_mul, smul_zero]

/-- П. 9, задача 2: нульовий як функція квазімногочлен має нульові коефіцієнти. -/
theorem quasi_unique {r : ℝ} {p : Polynomial ℝ} (h : ∀ x, Real.exp (r * x) * p.eval x = 0) :
    p = 0 :=
  Polynomial.funext fun x => by
    simpa using (mul_eq_zero.mp (h x)).resolve_left (Real.exp_pos _).ne'

/-- Задача 1: `(1 + T)(2 + T) = 100`, `T ≥ 0` дає повний час `4 + 2T = 1 + √401`. -/
theorem lift_time {T : ℝ} (hT : 0 ≤ T) (h : (1 + T) * (2 + T) = 100) :
    4 + 2 * T = 1 + √401 := by
  have h1 : (3 + 2 * T) ^ 2 = 401 := by nlinarith
  have h2 : √401 = 3 + 2 * T := by rw [← h1, Real.sqrt_sq (by linarith)]
  rw [h2]; ring

/-- Задача 2: матриці стрижня утворюють однопараметричну групу. -/
theorem rod_group {c s t : ℝ} (hc : c ≠ 0) :
    !![Real.cos s, Real.sin s / c; -c * Real.sin s, Real.cos s] *
        !![Real.cos t, Real.sin t / c; -c * Real.sin t, Real.cos t] =
      !![Real.cos (s + t), Real.sin (s + t) / c; -c * Real.sin (s + t), Real.cos (s + t)] := by
  ext i j
  fin_cases i <;> fin_cases j <;> simp [Matrix.mul_apply, Fin.sum_univ_two, Real.cos_add,
    Real.sin_add] <;> field_simp <;> ring

/-- Задача 3: формула точна для всіх многочленів степеня до 4. -/
theorem edge_formula (f : ℝ → ℝ) {a b c d e : ℝ}
    (h : ∀ x, f x = a + b * x + c * x ^ 2 + d * x ^ 3 + e * x ^ 4) :
    -(25 / 12) * f 0 + 4 * f 1 - 3 * f 2 + 4 / 3 * f 3 - 1 / 4 * f 4 = b := by
  simp only [h]; ring

/-- Задача 4: `p_j = e^{−λt}(λt)ʲ/j!` розв'язує `ṗ_{j+1} = λp_j − λp_{j+1}`. -/
theorem chain_stage (r t : ℝ) (j : ℕ) :
    HasDerivAt (fun s => Real.exp (-r * s) * (r * s) ^ (j + 1) / (j + 1).factorial)
      (r * (Real.exp (-r * t) * (r * t) ^ j / j.factorial) -
        r * (Real.exp (-r * t) * (r * t) ^ (j + 1) / (j + 1).factorial)) t := by
  have h1 : HasDerivAt (fun s => Real.exp (-r * s)) (Real.exp (-r * t) * (-r)) t := by
    simpa using ((hasDerivAt_id' t).const_mul (-r)).exp
  have h2 : HasDerivAt (fun s => (r * s) ^ (j + 1)) ((j + 1 : ℕ) * (r * t) ^ j * r) t := by
    simpa using ((hasDerivAt_id' t).const_mul r).fun_pow (j + 1)
  refine ((h1.mul h2).div_const _).congr_deriv ?_
  have h3 : ((j + 1).factorial : ℝ) = (j + 1) * j.factorial := by
    rw [Nat.factorial_succ]; push_cast; ring
  have h4 : (j.factorial : ℝ) ≠ 0 := by exact_mod_cast j.factorial_ne_zero
  have h5 : (j + 1 : ℝ) ≠ 0 := by positivity
  rw [h3]
  push_cast
  field_simp
  ring

end Atlas.De0314
