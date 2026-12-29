import Mathlib

/-!
# Шабат, ч. 1, §12. Відповідність меж і принцип симетрії

Склейка через дійсну вісь, крок теореми Пікара, рівняння ван дер Пау, медіанта Фарея, задача 7 автора.
-/

namespace Atlas.Ca0412

open Complex

/-- П. 40, (6): якщо `f₁` на дійсній осі дійсна, то `f₁` і `conj ∘ f₁ ∘ conj` там збігаються. -/
theorem reflection_agrees (f : ℂ → ℂ) (x : ℝ) (h : (f x).im = 0) : (starRingEnd ℂ) (f ((starRingEnd ℂ) x)) = f x := by
  rw [conj_ofReal, conj_eq_iff_im]
  exact h

/-- П. 41, теорема 1: зведення до значень `0` і `1`. -/
theorem picard_normalised (a b w : ℂ) (hab : a ≠ b) (ha : w ≠ a) (hb : w ≠ b) :
    (w - a) / (b - a) ≠ 0 ∧ (w - a) / (b - a) ≠ 1 := by
  have h : b - a ≠ 0 := sub_ne_zero.2 hab.symm
  refine ⟨div_ne_zero (sub_ne_zero.2 ha) h, fun h1 => hb ?_⟩
  rw [div_eq_one_iff_eq h] at h1
  linear_combination h1

/-- Кінець доведення Пікара: ціла функція зі значеннями в крузі стала. -/
theorem picard_end (f : ℂ → ℂ) (hf : Differentiable ℂ f) (hb : ∀ z, ‖f z‖ < 1) (z w : ℂ) : f z = f w :=
  hf.apply_eq_apply_of_bounded (isBounded_iff_forall_norm_le.2 ⟨1, by rintro _ ⟨x, rfl⟩; exact (hb x).le⟩) z w

/-- Задача 1: подвійні відношення двох вимірів у сумі дають одиницю. -/
theorem van_der_pauw (a b c d : ℂ) (h1 : a - c ≠ 0) (h2 : b - d ≠ 0) :
    (a - d) * (b - c) / ((a - c) * (b - d)) + (a - b) * (c - d) / ((a - c) * (b - d)) = 1 := by
  field_simp
  ring

/-- Задача 4: медіанта сусідів Фарея — сусід обом. -/
theorem mediant (p q r s : ℤ) (h : r * q - p * s = 1) :
    (p + r) * q - p * (q + s) = 1 ∧ r * (q + s) - (p + r) * s = 1 := by
  constructor <;> linear_combination h

/-- Вправа 7: остання нерівність. -/
theorem author_seven (M r d : ℝ) (hM : 1 ≤ M) (hr : 0 ≤ r) (h1 : r * M ≤ 1) (hrM : r < M)
    (h : d * (M - r) ≤ r * (M ^ 2 - 1)) : d ≤ M * r := by
  have h2 : r * (M ^ 2 - 1) ≤ M * r * (M - r) := by nlinarith [mul_nonneg hr (sub_nonneg.2 h1)]
  exact le_of_mul_le_mul_right (h.trans h2) (sub_pos.2 hrM)

end Atlas.Ca0412
