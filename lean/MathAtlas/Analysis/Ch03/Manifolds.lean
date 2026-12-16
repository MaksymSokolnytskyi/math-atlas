import Mathlib

/-!
# Шварц, гл. III §9: диференційовні многовиди

Сфера як C^∞-многовид (приклад 4°) і її стереографічна карта (III, 9; 10) — у mathlib.
Тотожності для параметризацій лемніскати (III, 9; 29) і конуса (III, 9; 30), відкритість
відображення з сюр'єктивною похідною (теорема 33₅, 2° / теорема 30).
-/

namespace Atlas.An0309

open Metric

/-- Приклад 4° (с. 328): одинична сфера евклідового простору розмірності n + 1 —
C^∞-многовид розмірності n. -/
theorem sphere_smooth_manifold {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E] {n : ℕ}
    [Fact (Module.finrank ℝ E = n + 1)] :
    IsManifold (modelWithCornersSelf ℝ (EuclideanSpace ℝ (Fin n))) ⊤ (sphere (0 : E) 1) :=
  inferInstance

/-- Наслідок 2 теореми 33₃: канонічне вкладення многовиду в об'ємлючий простір — C^∞. -/
theorem sphere_inclusion_smooth {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E]
    {n : ℕ} [Fact (Module.finrank ℝ E = n + 1)] :
    ContMDiff (modelWithCornersSelf ℝ (EuclideanSpace ℝ (Fin n))) (modelWithCornersSelf ℝ E) ⊤
      (Subtype.val : sphere (0 : E) 1 → E) :=
  contMDiff_coe_sphere

/-- (III, 9; 10) при N = 2: обернена стереографічна проєкція лягає на коло. -/
theorem stereo_on_circle (u : ℝ) :
    (2 * u / (u ^ 2 + 1)) ^ 2 + ((u ^ 2 - 1) / (u ^ 2 + 1)) ^ 2 = 1 := by
  have h : u ^ 2 + 1 ≠ 0 := by positivity
  field_simp
  ring

/-- Перехідне відображення між двома стереографічними картами: u ↦ 1/u (на ℝ \ {0}). -/
theorem stereo_transition (u : ℝ) (hu : u ≠ 0) :
    2 * u / (u ^ 2 + 1) = 2 * u⁻¹ / (u⁻¹ ^ 2 + 1) ∧
      (u ^ 2 - 1) / (u ^ 2 + 1) = -((u⁻¹ ^ 2 - 1) / (u⁻¹ ^ 2 + 1)) := by
  have h : u ^ 2 + 1 ≠ 0 := by positivity
  constructor <;> field_simp <;> ring

/-- (III, 9; 29): параметризація лежить на лемніскаті Бернуллі (x² + y²)² = x² − y². -/
theorem lemniscate_param (u : ℝ) :
    let x := u * (1 + u ^ 2) / (1 + u ^ 4)
    let y := u * (1 - u ^ 2) / (1 + u ^ 4)
    (x ^ 2 + y ^ 2) ^ 2 = x ^ 2 - y ^ 2 := by
  intro x y
  have h : 1 + u ^ 4 ≠ 0 := by positivity
  simp only [x, y]
  field_simp
  ring

/-- (III, 9; 30): образ (r, φ) ↦ (r cos φ, r sin φ, r) лежить на конусі x² + y² − z² = 0. -/
theorem cone_param (r φ : ℝ) : (r * Real.cos φ) ^ 2 + (r * Real.sin φ) ^ 2 - r ^ 2 = 0 := by
  have := Real.cos_sq_add_sin_sq φ
  linear_combination r ^ 2 * this

/-- Теорема 33₅, 2° (і теорема 30): сюр'єктивна строга похідна ⇒ образ околу — окіл. -/
theorem open_of_surjective {E F : Type*} [NormedAddCommGroup E] [NormedSpace ℝ E]
    [CompleteSpace E] [NormedAddCommGroup F] [NormedSpace ℝ F] [CompleteSpace F]
    {f : E → F} {f' : E →L[ℝ] F} {a : E} (hf : HasStrictFDerivAt f f' a)
    (h : LinearMap.range (f' : E →ₗ[ℝ] F) = ⊤) : Filter.map f (nhds a) = nhds (f a) :=
  hf.map_nhds_eq_of_surj h

end Atlas.An0309
