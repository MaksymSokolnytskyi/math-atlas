import Mathlib

/-!
# Арнольд, гл. 3, §24. Випадок суто уявних власних чисел

Замкненість траєкторій при залежних частотах; суми Вейля; супремум, що не досягається; сімка частіша за вісімку;
задачі: точка `L₄`, розклад завдань.
-/

namespace Atlas.De0324

/-- П. 3: якщо `k₁ω₁ + k₂ω₂ = 0`, `ω₁ ≠ 0`, то `T = 2πk₂/ω₁` — спільний період обох кутів. -/
theorem closed_winding {a b : ℝ} {k m : ℤ} (ha : a ≠ 0) (h : k * a + m * b = 0) (hm : (m : ℝ) ≠ 0) :
    a * (2 * Real.pi * m / a) = 2 * Real.pi * m ∧
      b * (2 * Real.pi * m / a) = 2 * Real.pi * ((-k : ℤ) : ℝ) := by
  constructor
  · field_simp
  · have hb : b = -(k * a) / m := by
      field_simp
      linarith
    rw [hb]
    push_cast
    field_simp

/-- П. 6, задача 1: сума Вейля обмежена: `|Σ_{j<n} zʲ| ≤ 2/|z − 1|`, якщо `|z| = 1`, `z ≠ 1`. -/
theorem weyl_sum {z : ℂ} (hz : ‖z‖ = 1) (h : z ≠ 1) (n : ℕ) :
    ‖∑ j ∈ Finset.range n, z ^ j‖ ≤ 2 / ‖z - 1‖ := by
  rw [geom_sum_eq h, norm_div]
  gcongr
  calc ‖z ^ n - 1‖ ≤ ‖z ^ n‖ + ‖(1 : ℂ)‖ := norm_sub_le _ _
    _ = 2 := by rw [norm_pow, hz, one_pow, norm_one]; norm_num

/-- П. 4, задача 2: значення `2` функція `cos t + sin √2 t` не набуває (хоча підходить як завгодно близько). -/
theorem supremum_not_attained (t : ℝ) : Real.cos t + Real.sin (√2 * t) ≠ 2 := by
  intro h
  have h1 : Real.cos t = 1 := by linarith [Real.cos_le_one t, Real.sin_le_one (√2 * t)]
  have h2 : Real.sin (√2 * t) = 1 := by linarith [Real.cos_le_one t, Real.sin_le_one (√2 * t)]
  obtain ⟨m, hm⟩ := (Real.cos_eq_one_iff t).1 h1
  obtain ⟨n, hn⟩ := Real.sin_eq_one_iff.1 h2
  have hpi := Real.pi_pos
  have h3 : √2 * (4 * m) = 1 + 4 * n := by
    have : √2 * (4 * m) * Real.pi = (1 + 4 * n) * Real.pi := by
      rw [← hm] at hn
      linarith
    exact mul_right_cancel₀ hpi.ne' this
  by_cases hm0 : m = 0
  · subst hm0
    have h4 : (1 + 4 * n : ℤ) = 0 := by
      have : ((1 + 4 * n : ℤ) : ℝ) = 0 := by
        push_cast
        simpa using h3.symm
      exact_mod_cast this
    omega
  · have hq : (4 * (m : ℝ)) ≠ 0 := by
      have : (m : ℝ) ≠ 0 := by exact_mod_cast hm0
      positivity
    apply irrational_sqrt_two
    refine ⟨(1 + 4 * n : ℚ) / (4 * m), ?_⟩
    push_cast
    rw [div_eq_iff hq, h3]

/-- П. 6, задача 2: `lg(8/7) > lg(9/8)` — степені двійки частіше починаються з 7, ніж з 8. -/
theorem seven_beats_eight : Real.log (9 / 8) < Real.log (8 / 7) :=
  Real.log_lt_log (by norm_num) (by norm_num)

/-- Задача 1: у точці `L₄` вільний член многочлена `λ⁴ + λ² + q` дорівнює `27μ(1 − μ)/4`. -/
theorem trojan_constant (m : ℝ) :
    3 / 4 * (9 / 4) - (3 * √3 / 4 * (1 - 2 * m)) ^ 2 = 27 / 4 * (m * (1 - m)) := by
  have h : (√3 : ℝ) ^ 2 = 3 := Real.sq_sqrt (by norm_num)
  linear_combination (-(9 / 16) * (1 - 2 * m) ^ 2) * h

/-- Задача 2: періоди кратні `g`, тривалості `d₁ + d₂ ≤ g` — зі стартами `0` і `d₁` завдання не перетинаються. -/
theorem no_overlap {p q g d e : ℤ} (hp : g ∣ p) (hq : g ∣ q) (hg : 0 < g) (hd : 0 ≤ d)
    (h : d + e ≤ g) (hp0 : 0 < p) (hq0 : 0 < q) {t : ℤ} (h1 : t % p < d) : e ≤ (t - d) % q := by
  by_contra h2
  push Not at h2
  have a1 : t % p % g = t % g := Int.emod_emod_of_dvd t hp
  have a2 : (t - d) % q % g = (t - d) % g := Int.emod_emod_of_dvd _ hq
  have b1 := Int.emod_nonneg t hp0.ne'
  have b2 := Int.emod_nonneg (t - d) hq0.ne'
  rw [Int.emod_eq_of_lt b1 (by omega)] at a1
  rw [Int.emod_eq_of_lt b2 (by omega)] at a2
  have c1 := Int.emod_add_mul_ediv t g
  have c2 := Int.emod_add_mul_ediv (t - d) g
  have c3 : g * (t / g - (t - d) / g) = d + (t - d) % q - t % p := by
    rw [mul_sub, a1, a2]
    omega
  have hpos : 0 < t / g - (t - d) / g := by
    by_contra hn
    push Not at hn
    have := mul_nonpos_of_nonneg_of_nonpos hg.le hn
    omega
  nlinarith

end Atlas.De0324
