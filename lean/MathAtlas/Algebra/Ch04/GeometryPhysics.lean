import Mathlib

/-!
# Вінберг, гл. 4 §2 — групи в геометрії й фізиці

* рівність фігур щодо групи перетворень — еквівалентність: `figure_equivalence`;
* приклад 1 (Trans транзитивна): `translations_transitive`;
* формула (5): `conj_translation`;
* пропозиція 1 (Trans·G — група): `affine_comp`, `affine_inv_left`;
* задача 2 (афінні перетворення зберігають відношення поділу): `affine_lineMap`;
* група Галілея: `galilei_conj`, `galilei_time_difference`;
* група Пуанкаре: `lorentz_interval`, `lorentz_comp`, `add_velocities_lt_one`.
-/

namespace Atlas.Al0402

/-- Рівність фігур щодо групи підстановок G: F₁ ~ F₂ ⟺ ∃ g ∈ G, g(F₁) = F₂ — еквівалентність. -/
theorem figure_equivalence {X : Type*} (G : Subgroup (Equiv.Perm X)) :
    Equivalence (fun F₁ F₂ : Set X => ∃ g ∈ G, (g : X → X) '' F₁ = F₂) where
  refl F := ⟨1, G.one_mem, by simp⟩
  symm := by
    rintro F₁ F₂ ⟨g, hg, rfl⟩
    exact ⟨g⁻¹, G.inv_mem hg, by simp [Set.image_image]⟩
  trans := by
    rintro F₁ F₂ F₃ ⟨g, hg, rfl⟩ ⟨h, hh, rfl⟩
    exact ⟨h * g, G.mul_mem hh hg, by simp [Set.image_image]⟩

/-- Приклад 1: група перенесень транзитивна, y = t_{y−x}(x). -/
theorem translations_transitive {V : Type*} [AddCommGroup V] (x y : V) : ∃ a : V, x + a = y :=
  ⟨y - x, add_sub_cancel x y⟩

variable {K V : Type*} [Field K] [AddCommGroup V] [Module K V]

/-- Формула (5): φ t_a φ⁻¹ = t_{φ(a)}. -/
theorem conj_translation (φ : V ≃ₗ[K] V) (a x : V) : φ (φ.symm x + a) = x + φ a := by
  simp [map_add]

/-- Пропозиція 1: (t_a φ)(t_b ψ) = t_{a+φ(b)} φψ. -/
theorem affine_comp (φ ψ : V →ₗ[K] V) (a b x : V) :
    φ (ψ x + b) + a = (φ ∘ₗ ψ) x + (a + φ b) := by
  simp [map_add]
  abel

/-- Пропозиція 1: (t_a φ)⁻¹ = t_{−φ⁻¹(a)} φ⁻¹ — лівий обернений. -/
theorem affine_inv_left (φ : V ≃ₗ[K] V) (a x : V) :
    φ.symm (φ x + a) + -φ.symm a = x := by
  simp [map_add]

/-- Задача 2: x ↦ φx + a переводить (1−λ)p + λq у (1−λ)f(p) + λf(q),
тож відношення, в якому точка ділить відрізок, зберігається. -/
theorem affine_lineMap {W : Type*} [AddCommGroup W] [Module K W] (φ : V →ₗ[K] W) (a : W)
    (p q : V) (t : K) :
    φ ((1 - t) • p + t • q) + a = (1 - t) • (φ p + a) + t • (φ q + a) := by
  simp only [map_add, map_smul, smul_add]
  module

/-- Група Галілея: R B_v R⁻¹ = B_{Rv} — O₃ нормалізує H, тож H·O₃ — група. -/
theorem galilei_conj {E : Type*} [AddCommGroup E] [Module ℝ E] (R : E ≃ₗ[ℝ] E) (v x : E)
    (t : ℝ) : R (R.symm x + t • v) = x + t • R v := by
  simp [map_add, map_smul]

/-- Група Галілея: різниця часів двох подій не змінюється (час абсолютний). -/
theorem galilei_time_difference (t₁ t₂ s : ℝ) : (t₂ + s) - (t₁ + s) = t₂ - t₁ := by ring

open Real in
/-- Перетворення Лоренца зберігає z² − t² (тож і x² + y² + z² − t²). -/
theorem lorentz_interval (a z t : ℝ) :
    (z * cosh a + t * sinh a) ^ 2 - (z * sinh a + t * cosh a) ^ 2 = z ^ 2 - t ^ 2 := by
  linear_combination (z ^ 2 - t ^ 2) * cosh_sq_sub_sinh_sq a

open Real in
/-- Бусти складаються додаванням параметрів: L(a) ∘ L(b) = L(a + b) (координата z). -/
theorem lorentz_comp (a b z t : ℝ) :
    (z * cosh b + t * sinh b) * cosh a + (z * sinh b + t * cosh b) * sinh a =
      z * cosh (a + b) + t * sinh (a + b) := by
  rw [cosh_add, sinh_add]
  ring

/-- Релятивістське додавання швидкостей не виводить за швидкість світла. -/
theorem add_velocities_lt_one {u v : ℝ} (hu : |u| < 1) (hv : |v| < 1) :
    |(u + v) / (1 + u * v)| < 1 := by
  obtain ⟨hu1, hu2⟩ := abs_lt.mp hu
  obtain ⟨hv1, hv2⟩ := abs_lt.mp hv
  have h1 : 0 < (1 + u) * (1 + v) := mul_pos (by linarith) (by linarith)
  have h2 : 0 < (1 - u) * (1 - v) := mul_pos (by linarith) (by linarith)
  have hpos : 0 < 1 + u * v := by nlinarith
  rw [abs_div, abs_of_pos hpos, div_lt_one hpos, abs_lt]
  constructor <;> nlinarith

end Atlas.Al0402
