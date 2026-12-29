import Mathlib

/-!
# Шабат, ч. 1, §7. Аналітичне продовження

Знак кореня після оберту; єдиність продовження; нерівність для радіусів; гамма-функція; `ζ(−3)`; задачі.
-/

namespace Atlas.Ca0307

open Complex Metric Set Filter Topology
open scoped Real

/-- (5) п. 26: після повного оберту `√z` міняє знак. -/
theorem root_turn (φ : ℂ) : exp (I * (φ + 2 * π) / 2) = -exp (I * φ / 2) := by
  have h : I * (φ + 2 * π) / 2 = I * φ / 2 + π * I := by ring
  rw [h, exp_add, exp_pi_mul_I, mul_neg_one]

/-- Єдиність безпосереднього продовження: голоморфні на зв'язній множині функції, рівні біля точки, рівні скрізь. -/
theorem unique {f g : ℂ → ℂ} {U : Set ℂ} (hf : AnalyticOnNhd ℂ f U) (hg : AnalyticOnNhd ℂ g U)
    (hU : IsPreconnected U) {a : ℂ} (ha : a ∈ U) (h : f =ᶠ[𝓝 a] g) : EqOn f g U :=
  hf.eqOn_of_preconnected_of_eventuallyEq hg hU ha h

/-- (4) п. 27: якщо жоден із двох кругів не лежить у другому разом із межею, то `|R − r| ≤ |b − a|`. -/
theorem radius_diff {a b : ℂ} {R r : ℝ} (h1 : ¬ closedBall b r ⊆ ball a R) (h2 : ¬ closedBall a R ⊆ ball b r) :
    |R - r| ≤ dist b a := by
  rw [abs_le]
  constructor
  · by_contra h
    refine h2 fun z hz => ?_
    rw [mem_closedBall] at hz
    rw [mem_ball]
    have := dist_triangle z a b
    rw [dist_comm a b] at this
    linarith [not_le.1 h]
  · by_contra h
    refine h1 fun z hz => ?_
    rw [mem_closedBall] at hz
    rw [mem_ball]
    have := dist_triangle z b a
    linarith [not_le.1 h]

/-- Функціональне рівняння гамма-функції, вже для продовженої функції. -/
theorem gamma_step (z : ℂ) (h : z ≠ 0) : Gamma (z + 1) = z * Gamma z := Gamma_add_one z h

/-- Лишок гамма-функції в нулі дорівнює одиниці. -/
theorem gamma_residue : Tendsto (fun z : ℂ => z * Gamma z) (𝓝[≠] 0) (𝓝 1) := tendsto_self_mul_Gamma_nhds_zero

/-- Задача 1: дійсна крива — сума двох простих полюсів, спряжених один до одного. -/
theorem cavity_poles (x d : ℂ) (h1 : x - d * I ≠ 0) (h2 : x + d * I ≠ 0) :
    2 * d / (x ^ 2 + d ^ 2) = I / (x + d * I) - I / (x - d * I) := by
  have h : x ^ 2 + d ^ 2 = (x + d * I) * (x - d * I) := by linear_combination d ^ 2 * I_sq
  rw [h, div_sub_div _ _ h2 h1]
  congr 1
  linear_combination 2 * d * I_sq

/-- Задача 2: заміна `h = 4w/(1 − w)²` робить `1 + h` повним квадратом. -/
theorem disc_change (w : ℂ) (h : 1 - w ≠ 0) : 1 + 4 * w / (1 - w) ^ 2 = ((1 + w) / (1 - w)) ^ 2 := by
  rw [div_pow, eq_div_iff (pow_ne_zero 2 h), add_mul, div_mul_cancel₀ _ (pow_ne_zero 2 h)]
  ring

/-- Задача 4: `1³ + 2³ + 3³ + …` після продовження дорівнює `1/120`. -/
theorem zeta_cubes : riemannZeta (-3) = 1 / 120 := by
  have h := riemannZeta_neg_nat_eq_bernoulli 3
  have b : bernoulli 4 = -1 / 30 := by
    rw [bernoulli, bernoulli'_four]
    norm_num
  norm_num [b] at h ⊢
  exact h

end Atlas.Ca0307
