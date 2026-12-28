import Mathlib

/-!
# Арнольд, гл. 4, §31. Існування й неперервна залежність

Дві оцінки, на яких стоїть доведення: конус `|Ah| ≤ C|t − t₀|` і стиск `|Ah₁ − Ah₂| ≤ La'‖h₁ − h₂‖`; приклад `ẋ = x²`;
задачі: порядок міток часу, дисторсія камери.
-/

namespace Atlas.De0431

open MeasureTheory

/-- П. 7, крок 1: `Ah` лишається в конусі. -/
theorem stays_in_cone {E : Type*} [NormedAddCommGroup E] [NormedSpace ℝ E] {v : ℝ → E} {C t₀ t : ℝ}
    (h : ∀ s, ‖v s‖ ≤ C) : ‖∫ s in t₀..t, v s‖ ≤ C * |t - t₀| :=
  intervalIntegral.norm_integral_le_of_norm_le_const fun s _ => h s

/-- П. 7, крок 2: різниця образів — не більша за `L·a'·δ`. -/
theorem picard_contracts {E : Type*} [NormedAddCommGroup E] [NormedSpace ℝ E] {v : ℝ → E → E}
    {h₁ h₂ : ℝ → E} {L δ a t₀ t : ℝ} (hL : 0 ≤ L) (hv : ∀ s x y, ‖v s x - v s y‖ ≤ L * ‖x - y‖)
    (hδ : ∀ s, ‖h₁ s - h₂ s‖ ≤ δ) (hδ0 : 0 ≤ δ) (ht : |t - t₀| ≤ a)
    (i₁ : IntervalIntegrable (fun s => v s (h₁ s)) volume t₀ t)
    (i₂ : IntervalIntegrable (fun s => v s (h₂ s)) volume t₀ t) :
    ‖(∫ s in t₀..t, v s (h₁ s)) - ∫ s in t₀..t, v s (h₂ s)‖ ≤ L * a * δ := by
  rw [← intervalIntegral.integral_sub i₁ i₂]
  have h : ∀ s, ‖v s (h₁ s) - v s (h₂ s)‖ ≤ L * δ := fun s =>
    (hv s _ _).trans (mul_le_mul_of_nonneg_left (hδ s) hL)
  calc _ ≤ L * δ * |t - t₀| := intervalIntegral.norm_integral_le_of_norm_le_const fun s _ => h s
    _ ≤ L * δ * a := mul_le_mul_of_nonneg_left ht (mul_nonneg hL hδ0)
    _ = L * a * δ := by ring

/-- П. 5 для `ẋ = x²`, `x(0) = 1`: циліндр висоти `b` дає час `b/(1 + b)² ≤ 1/4`. -/
theorem cautious_time {b : ℝ} (h : 0 ≤ b) : b / (1 + b) ^ 2 ≤ 1 / 4 := by
  rw [div_le_iff₀ (by positivity)]
  nlinarith [sq_nonneg (b - 1)]

/-- Задача 1: годинники в конусі `±ε`, мітка — верхня межа, відповідь — коли нижня межа перейшла мітку;
тоді пізніша подія дістає більшу мітку. -/
theorem commit_wait {ε c₁ done c' t₂ c₂ : ℝ} (hw : c₁ + ε < c' - ε) (h' : |c' - done| ≤ ε)
    (hlt : done ≤ t₂) (h2 : |c₂ - t₂| ≤ ε) : c₁ + ε < c₂ + ε := by
  have := abs_le.1 h'
  have := abs_le.1 h2
  linarith

/-- Задача 3: радіальна дисторсія `k r³` — ліпшицева зі сталою `3|k|R²` на `|r| ≤ R`. -/
theorem lens_lipschitz {k R x y : ℝ} (hx : |x| ≤ R) (hy : |y| ≤ R) :
    |k * x ^ 3 - k * y ^ 3| ≤ 3 * |k| * R ^ 2 * |x - y| := by
  have e : k * x ^ 3 - k * y ^ 3 = k * ((x ^ 2 + x * y + y ^ 2) * (x - y)) := by ring
  have hR : 0 ≤ R := (abs_nonneg x).trans hx
  have h1 : |x ^ 2 + x * y + y ^ 2| ≤ 3 * R ^ 2 := by
    have a := abs_le.1 hx
    have b := abs_le.1 hy
    rw [abs_le]
    constructor <;> nlinarith [sq_nonneg (x + y), sq_nonneg (x - y), sq_nonneg x, sq_nonneg y]
  rw [e, abs_mul, abs_mul]
  calc _ ≤ |k| * (3 * R ^ 2 * |x - y|) :=
        mul_le_mul_of_nonneg_left (mul_le_mul_of_nonneg_right h1 (abs_nonneg _)) (abs_nonneg _)
    _ = _ := by ring

end Atlas.De0431
