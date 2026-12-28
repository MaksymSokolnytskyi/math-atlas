import Mathlib

/-!
# Арнольд, гл. 3, §16. Визначник експоненти

Слід як лінійний член визначника; незалежність сліду від базису; `det e^A = e^{tr A}` для діагональних
операторів у довільному базисі; матриця маятника; задачі.
-/

namespace Atlas.De0316

open Matrix NormedSpace Polynomial

variable {n : Type*} [Fintype n] [DecidableEq n]

/-- П. 2: слід не залежить від базису. -/
theorem trace_change_of_basis (A : Matrix n n ℝ) (H : (Matrix n n ℝ)ˣ) :
    trace (H.val * A * H⁻¹.val) = trace A := by
  rw [trace_mul_comm, ← Matrix.mul_assoc]
  simp

/-- П. 3: `d/dε det(E + εA)` у нулі дорівнює сліду. -/
theorem trace_is_derivative (A : Matrix n n ℝ) :
    (derivative (det (1 + (X : ℝ[X]) • A.map C))).eval 0 = trace A :=
  derivative_det_one_add_X_smul A

/-- П. 3 для площини: залишок рівно `ε² det A`. -/
theorem det_plane (a b c d e : ℝ) :
    (!![1 + e * a, e * b; e * c, 1 + e * d]).det = 1 + e * (a + d) + e ^ 2 * (a * d - b * c) := by
  rw [det_fin_two_of]
  ring

/-- П. 4 для діагонального оператора. -/
theorem det_exp_diagonal (v : n → ℝ) :
    (exp (diagonal v)).det = Real.exp (trace (diagonal v)) := by
  rw [Matrix.exp_diagonal, det_diagonal, trace_diagonal, Real.exp_sum]
  refine Finset.prod_congr rfl fun i _ => ?_
  rw [Pi.coe_exp, Real.exp_eq_exp_ℝ]

/-- П. 4 для оператора, діагонального в якомусь базисі. -/
theorem det_exp_diagonalizable (v : n → ℝ) (H : (Matrix n n ℝ)ˣ) :
    (exp (H.val * diagonal v * H⁻¹.val)).det = Real.exp (trace (H.val * diagonal v * H⁻¹.val)) := by
  rw [trace_change_of_basis, ← det_exp_diagonal, Matrix.exp_units_conj, det_mul, det_mul, mul_right_comm,
    ← det_mul, Units.mul_inv, det_one, one_mul]

/-- Приклад 1: слід матриці маятника з тертям. -/
theorem pendulum_trace (k : ℝ) : trace !![0, 1; -1, k] = k := by
  simp [trace_fin_two]

/-- Вправа: визначник матриці «одинична плюс ранг один». -/
theorem det_one_add_rank_one (u v : n → ℝ) :
    (1 + replicateCol Unit u * replicateRow Unit v).det = 1 + v ⬝ᵥ u :=
  det_one_add_replicateCol_mul_replicateRow u v

/-- Задача 2: об'єм розтягнутого стрижня; лінійний член зникає лише при `ν = 1/2`. -/
theorem stretched_volume (e ν : ℝ) :
    (1 + e) * (1 - ν * e) ^ 2 - 1 = (1 - 2 * ν) * e + (ν ^ 2 - 2 * ν) * e ^ 2 + ν ^ 2 * e ^ 3 := by
  ring

omit [DecidableEq n] in
/-- Задача 4: слід куба симетричної матриці рахує замкнені шляхи довжини три. -/
theorem trace_cube (A : Matrix n n ℝ) :
    trace (A * A * A) = ∑ i, ∑ k, (∑ j, A i j * A j k) * A k i := by
  simp [trace, Matrix.mul_apply]

end Atlas.De0316
