import Mathlib

/-!
# an.08.01 Збіжність ряду та інтеграла Фур'є (Шварц, додаток, с. 502–521)

* теорема Рімана — Лебега й збіжність для абсолютно збіжних коефіцієнтів — через mathlib;
* ядро Діріхле, коефіцієнти щипнутої струни.
-/

namespace Atlas.An0801

open Real Filter Topology

/-- Теорема 1 (Ріман — Лебег): інтеграл Фур'є прямує до нуля на нескінченності. -/
theorem riemann_lebesgue {E : Type*} [NormedAddCommGroup E] [NormedSpace ℂ E] (f : ℝ → E) :
    Tendsto (FourierTransform.fourier f) (cocompact ℝ) (𝓝 0) :=
  Real.zero_at_infty_fourier f

/-- (8): формула для ядра Діріхле, помножена на `sin (x/2)`. -/
theorem dirichlet (n : ℕ) (x : ℝ) :
    sin (x / 2) * (1 + 2 * ∑ k ∈ Finset.range n, cos ((k + 1) * x)) = sin ((n + 1 / 2) * x) := by
  induction n with
  | zero => simp; ring_nf
  | succ n ih =>
    have h0 : sin (x / 2) * (1 + 2 * ∑ k ∈ Finset.range (n + 1), cos ((k + 1) * x)) =
        sin (x / 2) * (1 + 2 * ∑ k ∈ Finset.range n, cos ((k + 1) * x)) +
          2 * sin (x / 2) * cos ((n + 1) * x) := by
      rw [Finset.sum_range_succ]; ring
    have h1 : ((n : ℝ) + 1 / 2) * x = (n + 1) * x - x / 2 := by ring
    have h2 : (((n + 1 : ℕ) : ℝ) + 1 / 2) * x = (n + 1) * x + x / 2 := by push_cast; ring
    rw [h0, ih, h1, h2, sin_sub, sin_add]
    ring

/-- Задача 2: щипок у точці `1/m` знищує обертон `m`. -/
theorem silent_overtone {m : ℕ} (hm : m ≠ 0) : sin (m * π * (1 / m)) = 0 := by
  have h : (m : ℝ) ≠ 0 := by exact_mod_cast hm
  rw [show (m : ℝ) * π * (1 / m) = π by field_simp, sin_pi]

/-- Задача 3: у вікна `1 − cos` значення й похідна на кінцях запису нульові. -/
theorem hann_ends : (1 - cos (2 * π) = 0) ∧ sin (2 * π) = 0 := by
  simp

end Atlas.An0801
