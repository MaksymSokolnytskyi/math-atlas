import Mathlib

/-!
# de.01.03 Лінійні рівняння (Арнольд, §3, с. 49–58)

* однорідне рівняння: формула й єдиність; варіація сталої;
* степені мультиплікатора; єдина нерухома точка відображення за період;
* приклад `y' = −y + sin x`.
-/

namespace Atlas.De0103

/-- П. 1: `y = c·exp F`, де `F' = f`, задовольняє `y' = f y`. -/
theorem homogeneous {F : ℝ → ℝ} {f x : ℝ} (c : ℝ) (hF : HasDerivAt F f x) :
    HasDerivAt (fun s => c * Real.exp (F s)) (f * (c * Real.exp (F x))) x := by
  have h := hF.exp.const_mul c
  convert h using 1
  ring

/-- П. 1: інших розв'язків немає — `y·exp(−F)` має нульову похідну. -/
theorem homogeneous_unique {F f y : ℝ → ℝ} (hF : ∀ x, HasDerivAt F (f x) x)
    (hy : ∀ x, HasDerivAt y (f x * y x) x) (x x₀ : ℝ) :
    y x = y x₀ * Real.exp (F x - F x₀) := by
  have h : ∀ s, HasDerivAt (fun s => y s * Real.exp (-F s)) 0 s := by
    intro s
    have h1 := (hy s).mul (hF s).neg.exp
    convert h1 using 1
    ring
  have h2 := is_const_of_deriv_eq_zero (fun s => (h s).differentiableAt) (fun s => (h s).deriv) x x₀
  have h3 : y x * Real.exp (-F x) = y x₀ * Real.exp (-F x₀) := h2
  calc y x = y x * Real.exp (-F x) * Real.exp (F x) := by
        rw [mul_assoc, ← Real.exp_add]; simp
    _ = y x₀ * Real.exp (F x - F x₀) := by
        rw [h3, mul_assoc, ← Real.exp_add]; congr 2; ring

/-- П. 3: варіація сталої — якщо `φ' = fφ` і `c' = g/φ`, то `(cφ)' = f·cφ + g`. -/
theorem variation {φ c : ℝ → ℝ} {f g x : ℝ} (h0 : φ x ≠ 0) (hφ : HasDerivAt φ (f * φ x) x)
    (hc : HasDerivAt c (g / φ x) x) :
    HasDerivAt (fun s => c s * φ s) (f * (c x * φ x) + g) x := by
  have h := hc.mul hφ
  convert h using 1
  field_simp
  ring

/-- П. 4, принцип суперпозиції. -/
theorem superposition {y z : ℝ → ℝ} {f g h x : ℝ} (hy : HasDerivAt y (f * y x + g) x)
    (hz : HasDerivAt z (f * z x + h) x) :
    HasDerivAt (fun s => y s + z s) (f * (y x + z x) + (g + h)) x := by
  have k := hy.add hz
  convert k using 1
  ring

/-- П. 5: при `λ ≠ 1` відображення за період `y ↦ λy + C` має рівно одну нерухому точку. -/
theorem periodic_unique {q c : ℝ} (hq : q ≠ 1) : ∃! y : ℝ, q * y + c = y := by
  have h : 1 - q ≠ 0 := sub_ne_zero.mpr (Ne.symm hq)
  refine ⟨c / (1 - q), ?_, ?_⟩
  · show q * (c / (1 - q)) + c = c / (1 - q)
    field_simp
    ring
  · intro y hy
    have hy' : q * y + c = y := hy
    rw [eq_div_iff h]
    linear_combination -hy'

/-- П. 2: при `0 ≤ λ < 1` значення `λⁿY` прямують до нуля. -/
theorem forgets {q : ℝ} (h0 : 0 ≤ q) (h1 : q < 1) (y : ℝ) :
    Filter.Tendsto (fun n : ℕ => q ^ n * y) Filter.atTop (nhds 0) := by
  simpa using (tendsto_pow_atTop_nhds_zero_of_lt_one h0 h1).mul_const y

/-- П. 5, задача 1: `(sin x − cos x)/2` — періодичний розв'язок `y' = −y + sin x`. -/
theorem forced_sine (x : ℝ) :
    HasDerivAt (fun s => (Real.sin s - Real.cos s) / 2)
      (-((Real.sin x - Real.cos x) / 2) + Real.sin x) x := by
  have h := ((Real.hasDerivAt_sin x).sub (Real.hasDerivAt_cos x)).div_const 2
  convert h using 1
  ring

end Atlas.De0103
