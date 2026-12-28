import Mathlib

/-!
# Арнольд, гл. 3, §25. Випадок кратних власних чисел

Подвійний корінь дає `n·λⁿ`; наближення `√2`; похідна `t·e^{λt}`; ортогональність власних векторів;
многочлени Чебишова; задачі: злиття частот, ізотоп, різниці.
-/

namespace Atlas.De0325

open Polynomial

/-- П. 3–4: `x = t·e^{at}` задовольняє рівняння `ẍ − 2aẋ + a²x = 0` з подвійним коренем. -/
theorem double_root_solution (a t : ℝ) :
    HasDerivAt (fun s : ℝ => s * Real.exp (a * s)) ((1 + a * t) * Real.exp (a * t)) t ∧
      HasDerivAt (fun s : ℝ => (1 + a * s) * Real.exp (a * s))
        (2 * a * ((1 + a * t) * Real.exp (a * t)) - a ^ 2 * (t * Real.exp (a * t))) t := by
  have h0 : HasDerivAt (fun s : ℝ => a * s) a t := by simpa using (hasDerivAt_id t).const_mul a
  have he : HasDerivAt (fun s : ℝ => Real.exp (a * s)) (Real.exp (a * t) * a) t := h0.exp
  have h1 : HasDerivAt (fun s : ℝ => 1 + a * s) a t := h0.const_add 1
  constructor
  · have h2 : HasDerivAt (fun s : ℝ => s * Real.exp (a * s))
        (1 * Real.exp (a * t) + t * (Real.exp (a * t) * a)) t := (hasDerivAt_id' t).mul he
    convert h2 using 1
    ring
  · have h3 : HasDerivAt (fun s : ℝ => (1 + a * s) * Real.exp (a * s))
        (a * Real.exp (a * t) + (1 + a * t) * (Real.exp (a * t) * a)) t := h1.mul he
    convert h3 using 1
    ring

/-- П. 5: при подвійному корені `λ` послідовність `(c + dn)λⁿ` задовольняє рекурентне рівняння. -/
theorem double_root_sequence {R : Type*} [CommRing R] (l c d : R) (n : ℕ) :
    (c + d * (n + 2)) * l ^ (n + 2) =
      2 * l * ((c + d * (n + 1)) * l ^ (n + 1)) - l ^ 2 * ((c + d * n) * l ^ n) := by
  ring

/-- П. 5, приклад 1: крок `(p, q) ↦ (p + 2q, p + q)` міняє знак `p² − 2q²`; звідси точність наближень `√2`. -/
theorem pell_step (p q : ℤ) : (p + 2 * q) ^ 2 - 2 * (p + q) ^ 2 = -(p ^ 2 - 2 * q ^ 2) := by
  ring

/-- П. 6: симетричний оператор не має кореневих векторів висоти `2`: з `(A − c)²v = 0` випливає `(A − c)v = 0`. -/
theorem no_jordan_blocks {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E]
    {A : E →ₗ[ℝ] E} (hA : A.IsSymmetric) (c : ℝ) {v : E}
    (h : A (A v - c • v) - c • (A v - c • v) = 0) : A v - c • v = 0 := by
  have key : inner ℝ (A v - c • v) (A v - c • v) = inner ℝ v (A (A v - c • v) - c • (A v - c • v)) := by
    rw [inner_sub_right v, ← hA v, inner_smul_right, inner_sub_left, inner_smul_left]
    simp
  rw [h, inner_zero_right] at key
  exact inner_self_eq_zero.1 key

/-- П. 6, задача 2: `T_n(cos θ) = cos nθ` — крива Лісажу, що є графіком многочлена. -/
theorem chebyshev_cos (n : ℕ) (a : ℝ) : (Chebyshev.T ℝ n).eval (Real.cos a) = Real.cos (n * a) := by
  simp

/-- Задача 1: заміна вуглецю не зачіпає симетричного коливання: середній атом нерухомий. -/
theorem carbon_at_rest (k x : ℝ) : -k * x + 2 * k * 0 - k * (-x) = 0 := by
  ring

/-- Задача 2: для симетричної пари частоти не зіллються: дискримінант `(a − c)² + 4b²` нульовий лише при `a = c`, `b = 0`. -/
theorem no_flutter_without_asymmetry {a b c : ℝ} (h : (a - c) ^ 2 + 4 * b ^ 2 = 0) : a = c ∧ b = 0 := by
  constructor
  · nlinarith [sq_nonneg (a - c), sq_nonneg b]
  · have : b ^ 2 = 0 := by nlinarith [sq_nonneg (a - c), sq_nonneg b]
    exact pow_eq_zero_iff (two_ne_zero) |>.1 this

/-- Задача 3: друга різниця лінійної послідовності — нуль. -/
theorem second_difference (a b : ℤ) (n : ℕ) :
    (a + b * (n + 2)) - 2 * (a + b * (n + 1)) + (a + b * n) = 0 := by
  ring

end Atlas.De0325
