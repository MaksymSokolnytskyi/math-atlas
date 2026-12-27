import Mathlib

/-!
# de.01.04 Фазові потоки (Арнольд, §4, с. 58–68)

* групова властивість і поле фазової швидкості;
* розтяги, гіперболічний поворот, проєктивний потік `x/(1 − tx)`;
* додавання швидкостей як груповий закон.
-/

namespace Atlas.De0104

/-- Однопараметрична група перетворень множини `M`: `gˢ⁺ᵗ = gˢ ∘ gᵗ`, `g⁰ = id`. -/
structure Flow (M : Type*) where
  g : ℝ → M → M
  add : ∀ s t x, g (s + t) x = g s (g t x)
  zero : ∀ x, g 0 x = x

variable {M : Type*} (F : Flow M)

/-- П. 2: `g⁻ᵗ` обернене до `gᵗ` — друга вимога випливає з першої. -/
theorem neg_cancel (t : ℝ) (x : M) : F.g (-t) (F.g t x) = x := by
  rw [← F.add, neg_add_cancel, F.zero]

/-- Кожне `gᵗ` — взаємно однозначне. -/
theorem bijective (t : ℝ) : Function.Bijective (F.g t) := by
  refine ⟨fun x y h => ?_, fun y => ⟨F.g (-t) y, ?_⟩⟩
  · rw [← neg_cancel F t x, ← neg_cancel F t y, h]
  · rw [← F.add, add_neg_cancel, F.zero]

/-- П. 2, задача 9: дві фазові криві або не перетинаються, або збігаються. -/
theorem orbits_coincide {x y : M} {s t : ℝ} (h : F.g s x = F.g t y) :
    Set.range (fun r => F.g r x) = Set.range (fun r => F.g r y) := by
  have key : ∀ {a b : M} {p q : ℝ}, F.g p a = F.g q b →
      Set.range (fun r => F.g r a) ⊆ Set.range (fun r => F.g r b) := by
    intro a b p q hab
    rintro _ ⟨r, rfl⟩
    refine ⟨r - p + q, ?_⟩
    show F.g (r - p + q) b = F.g r a
    rw [F.add, ← hab, ← F.add]
    congr 1
    ring
  exact Set.Subset.antisymm (key h) (key h.symm)

/-- П. 4, теорема: рух точки в потоці на прямій — розв'язок `ẋ = v(x)`, де `v` — швидкість
у нульовий момент. -/
theorem solves (G : Flow ℝ) (v : ℝ → ℝ) (hv : ∀ x, HasDerivAt (fun e => G.g e x) (v x) 0)
    (x t : ℝ) : HasDerivAt (fun s => G.g s x) (v (G.g t x)) t := by
  have h1 : HasDerivAt (fun e => G.g e (G.g t x)) (v (G.g t x)) (t - t) := by
    rw [sub_self]; exact hv _
  have h2 : HasDerivAt (fun s : ℝ => s - t) 1 t := (hasDerivAt_id' t).sub_const t
  have h3 := HasDerivAt.comp (h₂ := fun e => G.g e (G.g t x)) (h := fun s : ℝ => s - t) t h1 h2
  simp only [mul_one] at h3
  refine h3.congr_of_eventuallyEq (Filter.Eventually.of_forall fun s => ?_)
  show G.g s x = G.g (s - t) (G.g t x)
  rw [← G.add, sub_add_cancel]

/-- П. 4, приклад 2: формула `x/(1 − tx)` має групову властивість там, де визначена. -/
theorem projective_add {s t x : ℝ} (h1 : 1 - t * x ≠ 0) (_h2 : 1 - (s + t) * x ≠ 0) :
    x / (1 - t * x) / (1 - s * (x / (1 - t * x))) = x / (1 - (s + t) * x) := by
  have h3 : 1 - s * (x / (1 - t * x)) = (1 - (s + t) * x) / (1 - t * x) := by
    rw [eq_div_iff h1]
    have h : x / (1 - t * x) * (1 - t * x) = x := div_mul_cancel₀ x h1
    linear_combination (-s) * h
  rw [h3]
  exact div_div_div_cancel_right₀ h1 x _

/-- Гіперболічний поворот зберігає `xy`. -/
theorem hyperbolic (t x y : ℝ) : Real.exp t * x * (Real.exp (-t) * y) = x * y := by
  have h : Real.exp t * Real.exp (-t) = 1 := by rw [← Real.exp_add]; simp
  linear_combination (x * y) * h

/-- Задача 4: релятивістське додавання швидкостей не виводить за швидкість світла. -/
theorem below_light {u v : ℝ} (hu : |u| < 1) (hv : |v| < 1) : (u + v) / (1 + u * v) < 1 := by
  have hu' := abs_lt.mp hu
  have hv' := abs_lt.mp hv
  have p : 0 < (1 - u) * (1 - v) := mul_pos (by linarith) (by linarith)
  have q : 0 < (1 + u) * (1 + v) := mul_pos (by linarith) (by linarith)
  have h : 0 < 1 + u * v := by linarith
  rw [div_lt_one h]
  linarith

end Atlas.De0104
