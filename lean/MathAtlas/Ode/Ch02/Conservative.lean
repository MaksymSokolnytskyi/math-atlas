import Mathlib

/-!
# de.02.12 Консервативна система з одним ступенем вільності (Арнольд, §12, с. 142–156)

* збереження енергії; апріорна оцінка швидкості; приклад `U = −x⁴/2`;
* лема Адамара; приріст енергії для рівняння ван дер Поля;
* задачі: молекула, чорна діра, годинник.
-/

namespace Atlas.De0212

/-- П. 2: `E = y²/2 + U(x)` стала вздовж `ẋ = y`, `ẏ = −U′(x)`. -/
theorem energy_derivative {U : ℝ → ℝ} {x y : ℝ → ℝ} {U' t : ℝ} (hU : HasDerivAt U U' (x t))
    (hx : HasDerivAt x (y t) t) (hy : HasDerivAt y (-U') t) :
    HasDerivAt (fun s => y s ^ 2 / 2 + U (x s)) 0 t :=
  (((hy.pow 2).div_const 2).add (hU.comp t hx)).congr_deriv (by push_cast; ring)

/-- П. 5, лема: якщо `U ≥ 0`, то `|ẋ| ≤ √(2E₀)`. -/
theorem speed_bound {v u E₀ : ℝ} (hu : 0 ≤ u) (h : v ^ 2 / 2 + u = E₀) : |v| ≤ √(2 * E₀) := by
  apply Real.le_sqrt_of_sq_le
  rw [sq_abs]
  linarith

/-- П. 5, лема: тоді `|x(t) − x(0)| ≤ √(2E₀)·|t|`. -/
theorem position_bound {x v : ℝ → ℝ} {C : ℝ} (hx : ∀ t, HasDerivAt x (v t) t)
    (hv : ∀ t, |v t| ≤ C) (t : ℝ) : |x t - x 0| ≤ C * |t| := by
  have h := Convex.norm_image_sub_le_of_norm_hasDerivWithin_le (s := Set.univ)
    (fun s _ => (hx s).hasDerivWithinAt) (fun s _ => hv s) convex_univ (Set.mem_univ 0)
    (Set.mem_univ t)
  simpa using h

/-- П. 5, приклад 1: `x = 1/(t − 1)` розв'язує `ẍ = 2x³`, тобто рух у `U = −x⁴/2`. -/
theorem blow_up {t : ℝ} (h : t - 1 ≠ 0) :
    HasDerivAt (fun s : ℝ => (s - 1)⁻¹) (-(t - 1)⁻¹ ^ 2) t ∧
      HasDerivAt (fun s : ℝ => -(s - 1)⁻¹ ^ 2) (2 * (t - 1)⁻¹ ^ 3) t := by
  have h1 : HasDerivAt (fun s : ℝ => (s - 1)⁻¹) (-(t - 1)⁻¹ ^ 2) t :=
    (((hasDerivAt_id' t).sub_const 1).fun_inv h).congr_deriv (by field_simp)
  exact ⟨h1, (h1.fun_pow 2).fun_neg.congr_deriv (by push_cast; ring)⟩

/-- П. 4, лема Адамара: `f(0) = 0` ⇒ `f(x) = x·g(x)`, де `g` — розділена різниця. -/
theorem hadamard {f : ℝ → ℝ} (h0 : f 0 = 0) (x : ℝ) : f x = x * dslope f 0 x := by
  have h := sub_smul_dslope f 0 x
  simp only [sub_zero, smul_eq_mul, h0] at h
  exact h.symm

/-- П. 10: `F(A) = π(A² − A⁴/4)` має єдиний додатний корінь `A = 2`. -/
theorem van_der_pol_root {A : ℝ} (hA : 0 < A) : Real.pi * (A ^ 2 - A ^ 4 / 4) = 0 ↔ A = 2 := by
  constructor
  · intro h
    have h1 : A ^ 2 - A ^ 4 / 4 = 0 := (mul_eq_zero.mp h).resolve_left Real.pi_ne_zero
    have h2 : A ^ 2 * ((2 - A) * (2 + A)) = 0 := by linear_combination 4 * h1
    have h3 := (mul_eq_zero.mp h2).resolve_left (by positivity)
    rcases mul_eq_zero.mp h3 with h4 | h4 <;> linarith
  · rintro rfl; norm_num

/-- П. 10: у цьому корені `F` спадає, тож цикл стійкий. -/
theorem van_der_pol_slope : HasDerivAt (fun A : ℝ => Real.pi * (A ^ 2 - A ^ 4 / 4))
    (-4 * Real.pi) 2 := by
  have h := ((hasDerivAt_pow 2 (2 : ℝ)).sub ((hasDerivAt_pow 4 (2 : ℝ)).div_const 4)).const_mul
    Real.pi
  exact h.congr_deriv (by norm_num; ring)

/-- Задача 1: дві перші лінії визначають третю. -/
theorem third_line {w c : ℚ} (h1 : w - 2 * c = 2886) (h2 : 2 * w - 6 * c = 5668) :
    3 * w - 12 * c = 8346 := by linarith

/-- Задача 2: при `h² < 12` кругових орбіт немає. -/
theorem no_circular_orbit {h x : ℝ} (hh : 0 < h) (h12 : h ^ 2 < 12) :
    x ^ 2 - h ^ 2 * x + 3 * h ^ 2 ≠ 0 := by
  intro e
  nlinarith [sq_nonneg (2 * x - h ^ 2), sq_pos_of_pos hh]

/-- Задача 2: остання орбіта `x = 6`, а `E² = 1 + 2U = 8/9`. -/
theorem last_orbit : (6 : ℚ) ^ 2 - 12 * 6 + 3 * 12 = 0 ∧
    1 + 2 * (-1 / 6 + 12 / (2 * 6 ^ 2) - 12 / 6 ^ 3) = (8 / 9 : ℚ) := by norm_num

/-- Задача 4: рівноважна енергія маятника не залежить від початкової. -/
theorem clock_steady {E W q : ℝ} (hq : q ≠ 0) : E + W - q * E = E ↔ E = W / q := by
  rw [eq_div_iff hq]
  constructor <;> intro h <;> linarith

end Atlas.De0212
