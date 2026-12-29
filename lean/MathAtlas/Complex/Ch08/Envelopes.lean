import Mathlib

/-!
# Шабат, ч. 2, §9. Оболонки голоморфності

Тринога, узагальнена труба, найменша мажоранта, спряження як гомоморфізм кільця, запах ґратки.
-/

namespace Atlas.Ca0809

set_option linter.unusedTactic false in
/-- П. 27: точка відрізка між двома точками координатних осей у `ℝ³` має нульову координату. -/
theorem two_legs (i j : Fin 3) (a b t : ℝ) :
    ∃ k, t * (Pi.single i a : Fin 3 → ℝ) k + (1 - t) * (Pi.single j b : Fin 3 → ℝ) k = 0 := by
  fin_cases i <;> fin_cases j <;>
    first
    | (refine ⟨0, ?_⟩; simp; done)
    | (refine ⟨1, ?_⟩; simp; done)
    | (refine ⟨2, ?_⟩; simp; done)

/-- Вправа 2: нулі `z₁² + z₂²` мають `|x| = |y|`, тому в узагальненій трубі їх немає. -/
theorem quadric_zeros (z w : ℂ) (h : z ^ 2 + w ^ 2 = 0) :
    z.re ^ 2 + w.re ^ 2 = z.im ^ 2 + w.im ^ 2 := by
  have := congrArg Complex.re h
  simp [pow_two, Complex.mul_re] at this
  linarith

/-- Теорема 6, задача 2: мінімум двох мажорант, не менших за середнє сусідів, теж така. -/
theorem min_majorant {ι : Type*} (s : Finset ι) (u v : ι → ℝ) (a b : ℝ)
    (ha : ∑ i ∈ s, u i ≤ s.card * a) (hb : ∑ i ∈ s, v i ≤ s.card * b) :
    ∑ i ∈ s, min (u i) (v i) ≤ s.card * min a b := by
  rcases min_choice a b with h | h <;> rw [h]
  · exact (Finset.sum_le_sum fun i _ => min_le_left _ _).trans ha
  · exact (Finset.sum_le_sum fun i _ => min_le_right _ _).trans hb

/-- П. 29: спряження зберігає суми й добутки, але не є лінійним над `ℂ`. -/
theorem conj_not_linear : ∃ h : ℂ →+* ℂ, h (Complex.I * 1) ≠ Complex.I * h 1 := by
  refine ⟨starRingEnd ℂ, ?_⟩
  simp [Complex.ext_iff]
  norm_num

/-- П. 29: функціонал, що зберігає добуток і не є нулем, переводить одиницю в одиницю. -/
theorem character_one {A : Type*} [Ring A] (h : A → ℂ) (hm : ∀ a b, h (a * b) = h a * h b)
    (a : A) (ha : h a ≠ 0) : h 1 = 1 := by
  have := hm a 1
  rw [mul_one] at this
  exact (mul_left_cancel₀ ha (by rw [mul_one]; exact this)).symm

end Atlas.Ca0809
