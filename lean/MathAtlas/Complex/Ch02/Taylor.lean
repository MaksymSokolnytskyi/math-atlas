import Mathlib

/-!
# Шабат, ч. 1, §5. Ряди Тейлора

Розклад ядра Коші; нерівності Коші; теорема Ліувілля; голоморфна функція аналітична, її похідна голоморфна;
порядок нуля; теореми єдиності й Вейєрштрасса; крок доведення теореми Рунге; задачі.
-/

namespace Atlas.Ca0205

open Complex Metric Set Filter Topology

/-- (2) п. 19: ядро Коші — сума геометричної прогресії. -/
theorem kernel {ζ z a : ℂ} (h : ‖z - a‖ < ‖ζ - a‖) :
    HasSum (fun n : ℕ => (z - a) ^ n / (ζ - a) ^ (n + 1)) (1 / (ζ - z)) := by
  have h0 : ζ - a ≠ 0 := norm_pos_iff.1 ((norm_nonneg _).trans_lt h)
  have h1 : ‖(z - a) / (ζ - a)‖ < 1 := by
    rw [norm_div]
    exact (div_lt_one (norm_pos_iff.2 h0)).2 h
  have h2 : ζ - z ≠ 0 := fun e => by
    rw [sub_eq_zero.1 e] at h
    exact lt_irrefl _ h
  have h3 : 1 - (z - a) / (ζ - a) = (ζ - z) / (ζ - a) := by
    rw [eq_div_iff h0, sub_mul, div_mul_cancel₀ _ h0]
    ring
  convert (hasSum_geometric_of_norm_lt_one h1).mul_right (1 / (ζ - a)) using 1
  · ext n
    rw [div_pow, pow_succ, div_mul_div_comm, mul_one]
  · rw [h3, inv_div, div_mul_div_comm, mul_one, mul_comm (ζ - z), ← div_div, div_self h0]

/-- Лема п. 19: обмежені члени в точці `z₀` дають збіжність у крузі. -/
theorem abel (c : ℕ → ℂ) {ρ r M : ℝ} (hr : 0 ≤ r) (hrρ : r < ρ) (h : ∀ n, ‖c n‖ * ρ ^ n ≤ M) {z : ℂ}
    (hz : ‖z‖ ≤ r) : Summable fun n => c n * z ^ n := by
  have hρ : 0 < ρ := hr.trans_lt hrρ
  have hq : r / ρ < 1 := (div_lt_one hρ).2 hrρ
  refine .of_norm_bounded ((summable_geometric_of_lt_one (by positivity) hq).mul_left M) fun n => ?_
  calc ‖c n * z ^ n‖ = ‖c n‖ * ‖z‖ ^ n := by rw [norm_mul, norm_pow]
    _ ≤ ‖c n‖ * r ^ n := by gcongr
    _ = ‖c n‖ * ρ ^ n * (r / ρ) ^ n := by
        rw [div_pow, mul_assoc, mul_div_cancel₀ _ (pow_pos hρ n).ne']
    _ ≤ M * (r / ρ) ^ n := by
        gcongr
        exact h n

/-- (4) п. 19: нерівності Коші. -/
theorem cauchy_inequality {f : ℂ → ℂ} {a : ℂ} {r M : ℝ} (n : ℕ) (hr : 0 < r)
    (hf : DiffContOnCl ℂ f (ball a r)) (h : ∀ z ∈ sphere a r, ‖f z‖ ≤ M) :
    ‖iteratedDeriv n f a‖ ≤ n.factorial * M / r ^ n :=
  norm_iteratedDeriv_le_of_forall_mem_sphere_norm_le n hr hf h

/-- Теорема 2 п. 19 (Ліувілль). -/
theorem liouville {f : ℂ → ℂ} (hf : Differentiable ℂ f) (hb : Bornology.IsBounded (range f)) (z w : ℂ) :
    f z = f w :=
  hf.apply_eq_apply_of_bounded hb z w

/-- Теорема 1 п. 20: похідна голоморфної функції голоморфна. -/
theorem deriv_holomorphic {f : ℂ → ℂ} {D : Set ℂ} (hD : IsOpen D) (hf : DifferentiableOn ℂ f D) :
    DifferentiableOn ℂ (deriv f) D :=
  hf.deriv hD

/-- Теорема 4 п. 20, (R) ⇔ (W). -/
theorem riemann_iff_weierstrass {f : ℂ → ℂ} {a : ℂ} :
    AnalyticAt ℂ f a ↔ ∀ᶠ z in 𝓝 a, DifferentiableAt ℂ f z :=
  analyticAt_iff_eventually_differentiableAt

/-- Теорема 1 п. 21: нуль скінченного порядку. -/
theorem zero_order {f : ℂ → ℂ} {a : ℂ} (hf : AnalyticAt ℂ f a) (h : ¬ ∀ᶠ z in 𝓝 a, f z = 0) :
    ∃ (n : ℕ) (g : ℂ → ℂ), AnalyticAt ℂ g a ∧ g a ≠ 0 ∧ ∀ᶠ z in 𝓝 a, f z = (z - a) ^ n • g z :=
  hf.exists_eventuallyEq_pow_smul_ne_zero_iff.2 h

/-- Теорема 2 п. 21 (єдиності). -/
theorem uniqueness {f g : ℂ → ℂ} {D : Set ℂ} {a : ℂ} (hD : IsPreconnected D) (hf : AnalyticOnNhd ℂ f D)
    (hg : AnalyticOnNhd ℂ g D) (ha : a ∈ D) (h : ∃ᶠ z in 𝓝[≠] a, f z = g z) : EqOn f g D :=
  hf.eqOn_of_preconnected_of_frequently_eq hg hD ha h

/-- Теорема 1 п. 22 (Вейєрштрасс), п. 1. -/
theorem weierstrass {F : ℕ → ℂ → ℂ} {f : ℂ → ℂ} {D : Set ℂ} (hD : IsOpen D)
    (h : TendstoLocallyUniformlyOn F f atTop D) (hF : ∀ n, DifferentiableOn ℂ (F n) D) :
    DifferentiableOn ℂ f D :=
  h.differentiableOn (.of_forall hF) hD

/-- Теорема 2 п. 22 (Рунге), рух полюса: перший крок розкладу із залишком. -/
theorem move_pole (a b z : ℂ) (ha : a - z ≠ 0) (hb : b - z ≠ 0) :
    1 / (b - z) = 1 / (a - z) + (a - b) / (a - z) * (1 / (b - z)) := by
  rw [div_mul_div_comm, mul_one, div_add_div _ _ ha (mul_ne_zero ha hb), div_eq_div_iff hb
    (mul_ne_zero ha (mul_ne_zero ha hb))]
  ring

/-- Задача 1: у точці `cos E = 1/e` відстань до Сонця `1 − e cos E` дорівнює нулю. -/
theorem collision (e c : ℂ) (he : e ≠ 0) (h : c = 1 / e) : 1 - e * c = 0 := by
  rw [h, mul_one_div_cancel he, sub_self]

/-- Задача 3: перевернутий многочлен. -/
theorem reversed (a b z : ℂ) (hz : z ≠ 0) : z ^ 2 * (1 + a * z⁻¹ + b * z⁻¹ ^ 2) = z ^ 2 + a * z + b := by
  field_simp

end Atlas.Ca0205
