import Mathlib

/-!
# an.07.01 Диференційовність над ℝ і над ℂ (Шварц, т. 2, гл. VII §1, с. 325–332)

* теорема 1 і наслідок 1: `ℂ`-лінійність перевіряють на множенні на `i`;
* розклад `αz + βz̄`: визначник; розклад лапласіана на множники;
* наслідок 5: лінійна система з визначником `P² + Q²`;
* задача 3: напрям найшвидшого зростання дійсної функції комплексної змінної.
-/

open Complex ComplexConjugate

namespace Atlas.An0701

variable {E F : Type*} [NormedAddCommGroup E] [NormedSpace ℂ E] [NormedAddCommGroup F]
  [NormedSpace ℂ F]

/-- Теорема 1: `L(iX) = iL(X)` досить для `ℂ`-лінійності. -/
theorem complex_linear (L : E →ₗ[ℝ] F) (h : ∀ x, L (I • x) = I • L x) (c : ℂ) (x : E) :
    L (c • x) = c • L x := by
  have e : ∀ y : E, c • y = c.re • y + c.im • (I • y) := fun y => by
    conv_lhs => rw [← re_add_im c, add_smul, mul_smul]
    simp [Complex.coe_smul]
  have e' : ∀ y : F, c • y = c.re • y + c.im • (I • y) := fun y => by
    conv_lhs => rw [← re_add_im c, add_smul, mul_smul]
    simp [Complex.coe_smul]
  rw [e, map_add, map_smul, map_smul, h, ← e']

/-- Наслідок 1: `ℝ`-диференційовна функція з `ℂ`-лінійною похідною `ℂ`-диференційовна. -/
theorem differentiable_iff (f : E → F) (f' : E →L[ℝ] F) (g : E →L[ℂ] F) (x : E)
    (hf : HasFDerivAt f f' x) (hg : g.restrictScalars ℝ = f') : HasFDerivAt f g x :=
  hasFDerivAt_of_restrictScalars ℝ hf hg

/-- Визначник відображення `αz + βz̄` дорівнює `|α|² − |β|²`. -/
theorem split_det (a b : ℂ) :
    (a + b).re * (a - b).re - (-(a - b).im) * (a + b).im = normSq a - normSq b := by
  simp only [add_re, sub_re, add_im, sub_im, normSq_apply]
  ring

/-- Теорема 3: `(∂ₓ − i∂ᵧ)(∂ₓ + i∂ᵧ) = ∂ₓ² + ∂ᵧ²` для комутуючих операторів. -/
theorem laplace_factor {A : Type*} [Ring A] [Algebra ℂ A] (X Y : A) (h : X * Y = Y * X) :
    (X - I • Y) * (X + I • Y) = X * X + Y * Y := by
  have e : (I • Y) * (I • Y) = -(Y * Y) := by
    rw [smul_mul_smul_comm, I_mul_I, neg_one_smul]
  rw [sub_mul, mul_add, mul_add, e, mul_smul_comm, smul_mul_assoc, h]
  abel

/-- Наслідок 5: якщо `|f| ≠ 0` сталий, обидві похідні дійсної частини нульові. -/
theorem constant_modulus (P Q u v : ℝ) (h1 : P * u - Q * v = 0) (h2 : Q * u + P * v = 0)
    (h : P ^ 2 + Q ^ 2 ≠ 0) : u = 0 ∧ v = 0 := by
  constructor
  · exact (mul_eq_zero.mp (by linear_combination P * h1 + Q * h2 :
      (P ^ 2 + Q ^ 2) * u = 0)).resolve_left h
  · exact (mul_eq_zero.mp (by linear_combination P * h2 - Q * h1 :
      (P ^ 2 + Q ^ 2) * v = 0)).resolve_left h

/-- Задача 3: `2 Re(ḡ·w) ≤ 2|g||w|`, рівність — уздовж самого `g = ∂L/∂z̄`. -/
theorem steepest (g w : ℂ) :
    2 * (conj g * w).re ≤ 2 * (‖g‖ * ‖w‖) ∧ 2 * (conj g * g).re = 2 * (‖g‖ * ‖g‖) := by
  constructor
  · have := (abs_le.mp (abs_re_le_norm (conj g * w))).2
    rw [norm_mul, Complex.norm_conj] at this
    linarith
  · rw [← normSq_eq_conj_mul_self, ofReal_re, normSq_eq_norm_sq]
    ring

end Atlas.An0701
