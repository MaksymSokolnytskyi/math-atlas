import Mathlib

/-!
Вінберг, «Курс алгебры», гл. 3 §3 — основна теорема алгебри комплексних чисел.
Нотатка: vault/algebra/03-polynomials/03.03-fundamental-theorem/
-/

namespace Atlas.Al0303

open Polynomial Filter

/-- Теорема 1: многочлен додатного степеня над ℂ має корінь. -/
theorem fta {f : ℂ[X]} (hf : 0 < f.degree) : ∃ z, f.IsRoot z :=
  Complex.exists_root hf

/-- ℂ алгебраїчно замкнене. -/
theorem alg_closed : IsAlgClosed ℂ :=
  Complex.isAlgClosed

/-- Наслідок 1: кожен многочлен над ℂ розкладається на лінійні множники. -/
theorem splits (f : ℂ[X]) : f.Splits :=
  IsAlgClosed.splits f

/-- Наслідок 2: многочлен степеня n має n коренів з урахуванням кратностей. -/
theorem card_roots (f : ℂ[X]) : f.roots.card = f.natDegree :=
  IsAlgClosed.card_roots_eq_natDegree

/-- Лема 2: `||z| − |w|| ≤ |z − w|` (одна половина). -/
theorem abs_sub_abs (z w : ℂ) : ‖z‖ - ‖w‖ ≤ ‖z - w‖ :=
  norm_sub_norm_le z w

/-- Лема 5: якщо `|zₖ| → ∞` і `deg f > 0`, то `|f(zₖ)| → ∞`. -/
theorem lemma5 {f : ℂ[X]} (hf : 0 < f.degree) {z : ℕ → ℂ}
    (hz : Tendsto (fun k => ‖z k‖) atTop atTop) :
    Tendsto (fun k => ‖f.eval (z k)‖) atTop atTop :=
  Polynomial.tendsto_norm_atTop f hf hz

/-- Лема 6, ключова оцінка: при `0 < t < 1/A` маємо `1 − tᵖ + A tᵖ⁺¹ < 1`. -/
theorem dalembert_estimate (p : ℕ) {A t : ℝ} (hA : 0 < A) (ht : 0 < t) (htA : t < 1 / A) :
    1 - t ^ p + A * t ^ (p + 1) < 1 := by
  have h1 : A * t < 1 := by rwa [lt_div_iff₀ hA, mul_comm] at htA
  have h2 : 0 < t ^ p := pow_pos ht p
  have : A * t ^ (p + 1) = t ^ p * (A * t) := by ring
  nlinarith

/-- Контрприклад: ℝ не алгебраїчно замкнене — `x² + 1` без коренів. -/
theorem real_no_root (x : ℝ) : x ^ 2 + 1 ≠ 0 := by positivity

/-- Контрприклад: 𝔽₂ не алгебраїчно замкнене — `x² + x + 1` без коренів. -/
theorem f2_no_root : ∀ x : ZMod 2, x ^ 2 + x + 1 ≠ 0 := by decide

end Atlas.Al0303
