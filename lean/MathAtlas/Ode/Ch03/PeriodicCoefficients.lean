import Mathlib

/-!
# Арнольд, гл. 3, §28. Лінійні рівняння з періодичними коефіцієнтами

Періодичні розв'язки — нерухомі точки монодромії; `|tr A| < 2` дає спряжені мультиплікатори на колі, `|tr A| > 2` —
дійсний мультиплікатор, більший за одиницю; задачі: сильне фокусування, гойдалка, мигання основного вузла.
-/

namespace Atlas.De0328

open Matrix

/-- Теорема 1, твердження 1: якщо зсув `g (T + s) = g s ∘ A`, то орбіта точки `x` періодична рівно коли `A x = x`. -/
theorem periodic_iff_fixed {X : Type*} {g : ℝ → X → X} {A : X → X} {T : ℝ} (h0 : ∀ x, g 0 x = x)
    (hg : ∀ s x, g (T + s) x = g s (A x)) (x : X) : (∀ s, g (T + s) x = g s x) ↔ A x = x := by
  constructor
  · intro h
    have := h 0
    rwa [hg, h0, h0] at this
  · intro h s
    rw [hg, h]

/-- П. 1: за `n` періодів — `n`-та ітерація монодромії. -/
theorem iterate_monodromy {X : Type*} {g : ℝ → X → X} {A : X → X} {T : ℝ} (h0 : ∀ x, g 0 x = x)
    (hg : ∀ s x, g (T + s) x = g s (A x)) (n : ℕ) (x : X) : g (n * T) x = A^[n] x := by
  induction n generalizing x with
  | zero => simp [h0]
  | succ n ih =>
    have : ((n + 1 : ℕ) : ℝ) * T = T + n * T := by push_cast; ring
    rw [this, hg, ih, Function.iterate_succ_apply]

/-- П. 2: якщо `|tr A| < 2`, `det A = 1`, то дійсних мультиплікаторів немає. -/
theorem elliptic_no_real {τ x : ℝ} (h : |τ| < 2) : x ^ 2 - τ * x + 1 ≠ 0 := by
  have h2 : τ ^ 2 < 4 := by nlinarith [abs_lt.1 h, sq_abs τ, abs_nonneg τ]
  intro hx
  nlinarith [sq_nonneg (2 * x - τ)]

/-- П. 2: якщо `|tr A| < 2`, то є додатно визначена форма, яку `A` зберігає: `c x² + (d − a) x y − b y²`. -/
theorem invariant_form {a b c d : ℝ} (h : a * d - b * c = 1) (x y : ℝ) :
    c * (a * x + b * y) ^ 2 + (d - a) * (a * x + b * y) * (c * x + d * y) - b * (c * x + d * y) ^ 2 =
      c * x ^ 2 + (d - a) * x * y - b * y ^ 2 := by
  linear_combination (c * x ^ 2 + (d - a) * x * y - b * y ^ 2) * h

/-- …її дискримінант — `(tr A)² − 4`, тож при `|tr A| < 2` лінії рівня — еліпси. -/
theorem form_discriminant {a b c d : ℝ} (h : a * d - b * c = 1) :
    (d - a) ^ 2 - 4 * c * (-b) = (a + d) ^ 2 - 4 := by
  linear_combination -4 * h

/-- П. 2: якщо `tr A > 2`, то є мультиплікатор, більший за одиницю. -/
theorem hyperbolic_root {τ : ℝ} (h : 2 < τ) : ∃ x : ℝ, 1 < x ∧ x ^ 2 - τ * x + 1 = 0 := by
  have h4 : 0 ≤ τ ^ 2 - 4 := by nlinarith
  refine ⟨(τ + √(τ ^ 2 - 4)) / 2, ?_, ?_⟩
  · have := Real.sqrt_nonneg (τ ^ 2 - 4)
    linarith
  · have := Real.sq_sqrt h4
    linear_combination this / 4

/-- Задача 2: слід комірки «збиральна — проліт — розсіювальна — проліт». -/
theorem cell_trace (d f : ℝ) (hf : f ≠ 0) :
    (!![1, d; 0, 1] * !![1, 0; 1 / f, 1] * !![1, d; 0, 1] * !![1, 0; -1 / f, 1] :
      Matrix (Fin 2) (Fin 2) ℝ).trace = 2 - d ^ 2 / f ^ 2 := by
  simp [Matrix.trace_fin_two]
  field_simp
  ring

/-- Задача 3: чверть присівши й чверть стоячи — це розтяг `−k₁/k₂`, `−k₂/k₁`. -/
theorem pump_map (k₁ k₂ : ℝ) :
    (!![0, 1 / k₂; -k₂, 0] * !![0, 1 / k₁; -k₁, 0] : Matrix (Fin 2) (Fin 2) ℝ) =
      !![-(k₁ / k₂), 0; 0, -(k₂ / k₁)] := by
  ext i j
  fin_cases i <;> fin_cases j <;> simp <;> ring

/-- Задача 4: кожен режим стійкий (спектр `−1`), а їх середнє росте зі швидкістю `r/2 − 1` уздовж `(1, 1)`. -/
theorem average_grows (r : ℝ) :
    (!![-1, r / 2; r / 2, -1] : Matrix (Fin 2) (Fin 2) ℝ) *ᵥ ![1, 1] = (r / 2 - 1) • ![1, 1] := by
  ext i
  fin_cases i <;> simp [Matrix.mulVec, dotProduct, Fin.sum_univ_two] <;> ring

end Atlas.De0328
