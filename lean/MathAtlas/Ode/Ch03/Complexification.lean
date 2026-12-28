import Mathlib

/-!
# Арнольд, гл. 3, §18. Комплексифікація й оречевлення

Блокова матриця `ᴿA`; множення на `i`; розклад дійсного оператора площини на `az + b z̄`; похідна кривої;
обертове поле трьох котушок; усунення дзеркальної частоти.
-/

namespace Atlas.De0318

open Matrix Complex

variable {n : Type*} [Fintype n] [DecidableEq n]

/-- П. 1: матриця оречевленого оператора. -/
def realify (a b : Matrix n n ℝ) : Matrix (n ⊕ n) (n ⊕ n) ℝ := fromBlocks a (-b) b a

omit [DecidableEq n] in
/-- П. 1, задача 2: оречевлення добутку — добуток оречевлень. -/
theorem realify_mul (a b c d : Matrix n n ℝ) :
    realify a b * realify c d = realify (a * c - b * d) (a * d + b * c) := by
  simp only [realify, fromBlocks_multiply, fromBlocks_inj]
  refine ⟨?_, ?_, ?_, ?_⟩
  · rw [neg_mul, sub_eq_add_neg]
  · rw [mul_neg, neg_mul, ← neg_add]
  · abel
  · rw [mul_neg]
    abel

/-- П. 3: квадрат множення на `i` — мінус одиничний. -/
theorem structure_sq : realify (0 : Matrix n n ℝ) 1 * realify 0 1 = -1 := by
  rw [realify_mul]
  simp [realify, ← fromBlocks_one, fromBlocks_neg]

/-- П. 3: спряження антикомутує з множенням на `i`. -/
theorem conj_antilinear (z : ℂ) : (starRingEnd ℂ) (I * z) = -(I * (starRingEnd ℂ) z) := by
  simp

/-- П. 5: похідна `e^{it}` дорівнює `i e^{it}`. -/
theorem circle_velocity (t : ℝ) : HasDerivAt (fun s : ℝ => cexp (s * I)) (I * cexp (t * I)) t := by
  have h : HasDerivAt (fun s : ℝ => (s : ℂ) * I) I t := by
    simpa using (Complex.ofRealCLM.hasDerivAt (x := t)).mul_const I
  simpa [mul_comm] using h.cexp

/-- Кожний дійсний лінійний оператор площини має вигляд `az + b z̄`. -/
theorem split_real_linear (f : ℂ →ₗ[ℝ] ℂ) :
    ∃ a b : ℂ, ∀ z, f z = a * z + b * (starRingEnd ℂ) z := by
  refine ⟨(f 1 - I * f I) / 2, (f 1 + I * f I) / 2, fun z => ?_⟩
  have hz : z = z.re • (1 : ℂ) + z.im • I := by
    simp [Complex.re_add_im]
  have hf : f z = z.re * f 1 + z.im * f I := by
    conv_lhs => rw [hz]
    rw [map_add, map_smul, map_smul]
    simp
  have hc : (starRingEnd ℂ) z = z.re - z.im * I := by
    apply Complex.ext <;> simp
  have hz' : z = z.re + z.im * I := (Complex.re_add_im z).symm
  rw [hf, hc]
  nth_rewrite 3 [hz']
  ring_nf
  rw [Complex.I_sq]
  ring

/-- Задача 1: сума трьох котушок (через `ω³ = 1`, `1 + ω + ω² = 0`). -/
theorem three_coils {w u v : ℂ} (h : 1 + w + w ^ 2 = 0) (h3 : w ^ 3 = 1) :
    (u + v) / 2 + (u * w ^ 2 + v * w) / 2 * w + (u * w + v * w ^ 2) / 2 * w ^ 2 = 3 / 2 * u := by
  linear_combination (u + v * w / 2) * h3 + v / 2 * h

/-- Задача 4: дзеркальний складник усувається комбінацією `y` і `ȳ`. -/
theorem remove_image (a b z : ℂ) :
    (starRingEnd ℂ) a * (a * z + b * (starRingEnd ℂ) z) - b * (starRingEnd ℂ) (a * z + b * (starRingEnd ℂ) z) =
      ((starRingEnd ℂ) a * a - b * (starRingEnd ℂ) b) * z := by
  simp only [map_add, map_mul, Complex.conj_conj]
  ring

end Atlas.De0318
