import Mathlib

/-!
# Шабат, ч. 1, §6. Ряди Лорана й особливі точки

Ядро Коші зовні; усувна точка; теорема Сохоцького для експоненти; лишок простого полюса; повна сума лишків;
лема Жордана; задачі.
-/

namespace Atlas.Ca0206

open Complex Metric Set Filter Topology
open scoped Real

/-- П. 23: друга геометрична прогресія, `|ζ − a| < |z − a|`. -/
theorem outer_kernel {ζ z a : ℂ} (h : ‖ζ - a‖ < ‖z - a‖) :
    HasSum (fun n : ℕ => (ζ - a) ^ n / (z - a) ^ (n + 1)) (1 / (z - ζ)) := by
  have h0 : z - a ≠ 0 := norm_pos_iff.1 ((norm_nonneg _).trans_lt h)
  have h1 : ‖(ζ - a) / (z - a)‖ < 1 := by
    rw [norm_div]
    exact (div_lt_one (norm_pos_iff.2 h0)).2 h
  have h3 : 1 - (ζ - a) / (z - a) = (z - ζ) / (z - a) := by
    rw [eq_div_iff h0, sub_mul, div_mul_cancel₀ _ h0]
    ring
  convert (hasSum_geometric_of_norm_lt_one h1).mul_right (1 / (z - a)) using 1
  · ext n
    rw [div_pow, pow_succ, div_mul_div_comm, mul_one]
  · rw [h3, inv_div, div_mul_div_comm, mul_one, mul_comm (z - ζ), ← div_div, div_self h0]

/-- Приклад п. 23: розклад на прості дроби. -/
theorem example_split (z : ℂ) (h1 : z - 1 ≠ 0) (h2 : z - 2 ≠ 0) :
    1 / ((z - 1) * (z - 2)) = 1 / (z - 2) - 1 / (z - 1) := by
  rw [div_sub_div _ _ h2 h1, div_eq_div_iff (mul_ne_zero h1 h2) (mul_ne_zero h2 h1)]
  ring

/-- Теорема 1' п. 24: обмежена біля точки функція продовжується голоморфно. -/
theorem removable {f : ℂ → ℂ} {a : ℂ} {D : Set ℂ} (hD : D ∈ 𝓝 a) (hf : DifferentiableOn ℂ f (D \ {a}))
    (hb : BddAbove (norm ∘ f '' (D \ {a}))) :
    DifferentiableOn ℂ (Function.update f a (limUnder (𝓝[≠] a) f)) D :=
  differentiableOn_update_limUnder_of_bddAbove hD hf hb

/-- Теорема Сохоцького для `e^{1/z}`: кожне значення `A ≠ 0` набувається як завгодно близько до нуля. -/
theorem sokhotski_exp (A : ℂ) (hA : A ≠ 0) (k : ℤ) : exp (log A + k * (2 * π * I)) = A := by
  rw [exp_add, exp_int_mul_two_pi_mul_I, mul_one, exp_log hA]

/-- (6') п. 25: лишок простого полюса — границя `(z − a) φ/ψ = φ(a)/ψ'(a)`. -/
theorem simple_pole {φ ψ : ℂ → ℂ} {a d : ℂ} (hφ : ContinuousAt φ a) (hψ : HasDerivAt ψ d a) (h0 : ψ a = 0)
    (hd : d ≠ 0) : Tendsto (fun z => (z - a) * φ z / ψ z) (𝓝[≠] a) (𝓝 (φ a / d)) := by
  have h1 : Tendsto (fun z => φ z / slope ψ a z) (𝓝[≠] a) (𝓝 (φ a / d)) :=
    (hφ.tendsto.mono_left nhdsWithin_le_nhds).div hψ.tendsto_slope hd
  refine h1.congr' ?_
  filter_upwards [self_mem_nhdsWithin] with z hz
  have hz' : z - a ≠ 0 := sub_ne_zero.2 hz
  rw [slope_def_field, h0, sub_zero, div_div_eq_mul_div, mul_comm]

/-- Теорема 3 п. 25 для трьох простих полюсів: лишки функції `1/((z−a)(z−b)(z−c))` в сумі дають нуль. -/
theorem total_residue (a b c : ℂ) (hab : a - b ≠ 0) (hac : a - c ≠ 0) (hbc : b - c ≠ 0) :
    1 / ((a - b) * (a - c)) - 1 / ((a - b) * (b - c)) + 1 / ((a - c) * (b - c)) = 0 := by
  field_simp
  ring

/-- Лема Жордана: `sin φ ≥ 2φ/π` на `[0, π/2]`. -/
theorem jordan (φ : ℝ) (h0 : 0 ≤ φ) (h1 : φ ≤ π / 2) : 2 / π * φ ≤ Real.sin φ :=
  Real.mul_le_sin h0 h1

/-- Задача 1: корені `1 + (5/2)w + w²`. -/
theorem echo_roots (w : ℂ) : 1 + 5 / 2 * w + w ^ 2 = (w + 2) * (w + 1 / 2) := by ring

/-- Задача 2: при `z₀ + 1/z₀ = E` і `1/z₀ − z₀ = V` маємо `E² = 4 + V²`. -/
theorem level (z E V : ℂ) (hz : z ≠ 0) (h1 : z + 1 / z = E) (h2 : 1 / z - z = V) : E ^ 2 = 4 + V ^ 2 := by
  have h : z * (1 / z) = 1 := mul_one_div_cancel hz
  rw [← h1, ← h2]
  linear_combination 4 * h

end Atlas.Ca0206
