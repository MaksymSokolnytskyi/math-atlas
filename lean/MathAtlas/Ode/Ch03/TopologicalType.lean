import Mathlib

/-!
# Арнольд, гл. 3, §22. Топологічна класифікація особливих точок

Оцінка логарифма функції Ляпунова; прямі добутки спряжених потоків; стандартне сідло; явне випрямлення
нелінійного сідла; відображення прямої; задачі.
-/

namespace Atlas.De0322

open Filter Topology

/-- Лема 1: прямий добуток еквівалентних потоків. -/
theorem product_equivalence {X X' Y Y' : Type*} {h : X → Y} {k : X' → Y'} {f : X → X} {g : Y → Y}
    {f' : X' → X'} {g' : Y' → Y'} (H : Function.Semiconj h f g) (K : Function.Semiconj k f' g') :
    Function.Semiconj (Prod.map h k) (Prod.map f f') (Prod.map g g') := fun ⟨x, y⟩ => by
  simp [Prod.map, H.eq, K.eq]

/-- П. 8, задача 1: `e^{t}y → 0` при `t → +∞` лише для `y = 0`; тож вхідний вус — `{x₂ = 0}`. -/
theorem incoming_whisker (x y : ℝ) :
    Tendsto (fun t : ℝ => (Real.exp (-t) * x, Real.exp t * y)) atTop (𝓝 (0, 0)) ↔ y = 0 := by
  constructor
  · intro h
    by_contra hy
    have h2 : Tendsto (fun t : ℝ => Real.exp t * y) atTop (𝓝 0) := (Prod.tendsto_iff _ _).1 h |>.2
    have h3 : Tendsto (fun t : ℝ => Real.exp t * y * y⁻¹) atTop (𝓝 (0 * y⁻¹)) := h2.mul_const _
    have h4 : (fun t : ℝ => Real.exp t * y * y⁻¹) = Real.exp := by
      funext t
      field_simp
    rw [h4, zero_mul] at h3
    exact not_tendsto_nhds_of_tendsto_atTop Real.tendsto_exp_atTop 0 h3
  · rintro rfl
    have h1 : Tendsto (fun t : ℝ => Real.exp (-t) * x) atTop (𝓝 (0 * x)) :=
      (Real.tendsto_exp_neg_atTop_nhds_zero).mul_const x
    rw [zero_mul] at h1
    simpa using h1.prodMk_nhds (tendsto_const_nhds (x := (0 : ℝ)))

/-- Рис. 152: заміна `u = y − x²/3` випрямляє сідло `ẋ = x`, `ẏ = −y + x²`: `u̇ = −u`. -/
theorem straightened_saddle {x y : ℝ → ℝ} {t : ℝ} (hx : HasDerivAt x (x t) t)
    (hy : HasDerivAt y (-y t + x t ^ 2) t) :
    HasDerivAt (fun s => y s - x s ^ 2 / 3) (-(y t - x t ^ 2 / 3)) t := by
  have h := hy.sub ((hx.pow 2).div_const 3)
  convert h using 1
  simp
  ring

/-- П. 5, задача 3 (для спільних власних ковекторів): похідна добутку лінійних форм множить його на `λ + μ`. -/
theorem form_eigenvalue {p q : ℝ → ℝ} {a b t : ℝ} (hp : HasDerivAt p (a * p t) t)
    (hq : HasDerivAt q (b * q t) t) : HasDerivAt (fun s => p s * q s) ((a + b) * (p t * q t)) t := by
  convert hp.mul hq using 1
  ring

/-- Лема 6: якщо `α r² ≤ (r²)˙`, то `(ln r²)˙ ≥ α`. -/
theorem log_rate {r r' a b : ℝ} (hr : 0 < r) (h1 : a * r ≤ r') (h2 : r' ≤ b * r) :
    a ≤ r' / r ∧ r' / r ≤ b :=
  ⟨(le_div_iff₀ hr).2 h1, (div_le_iff₀ hr).2 h2⟩

/-- Задача 1: корінь `λ₊` рівняння `λ² + γλ = ω²` задовольняє `1 + γ/λ₊ = (ω/λ₊)²`. -/
theorem kramers {g w l : ℝ} (hl : l ≠ 0) (h : l ^ 2 + g * l = w ^ 2) : 1 + g / l = (w / l) ^ 2 := by
  field_simp
  linarith

/-- Задача 3: на вхідному вусі `w₂ = −w₁` поле двошарової мережі напрямлене вздовж нього. -/
theorem plateau_whisker (w : ℝ) :
    -(w * -w - 1) * -w + -(w * -w - 1) * w = 0 := by ring

end Atlas.De0322
