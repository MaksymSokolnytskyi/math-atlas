import Mathlib

/-!
# Шварц, гл. III §8: теорема про неявну функцію

Похідна обернення в банаховій алгебрі (теорема 27), друга оцінка (III, 8; 27), відкритість
множини оборотних (теорема 27, 2°), теорема про обернену функцію (теорема 29), неявна функція
(теорема 28) у формі mathlib, (1/f)' = −f'/f² (III, 8; 35) і приклади до відкритих відображень.
-/

namespace Atlas.An0308

open NormedRing

/-- Теорема 27, 2°: u ↦ u⁻¹ диференційовне в оборотному x з похідною du ↦ −x⁻¹ du x⁻¹
(III, 8; 25) — у повній нормованій алгебрі. -/
theorem inverse_deriv {R : Type*} [NormedRing R] [NormedAlgebra ℝ R] [CompleteSpace R] (x : Rˣ) :
    HasFDerivAt Ring.inverse (-((ContinuousLinearMap.mulLeftRight ℝ R) ↑x⁻¹) ↑x⁻¹) (x : R) :=
  hasFDerivAt_ringInverse x

/-- (III, 8; 27): (x + t)⁻¹ − x⁻¹ + x⁻¹ t x⁻¹ = O(‖t‖²). -/
theorem inverse_second_order {R : Type*} [NormedRing R] [HasSummableGeomSeries R] (x : Rˣ) :
    (fun t : R => Ring.inverse ((x : R) + t) - ((x⁻¹ : Rˣ) : R) + ((x⁻¹ : Rˣ) : R) * t * ((x⁻¹ : Rˣ) : R))
      =O[nhds 0] fun t => ‖t‖ ^ 2 :=
  inverse_add_norm_diff_second_order x

/-- Теорема 27, 2°: множина оборотних елементів повної алгебри відкрита. -/
theorem units_open {R : Type*} [NormedRing R] [HasSummableGeomSeries R] :
    IsOpen {x : R | IsUnit x} :=
  Units.isOpen

/-- (III, 8; 35): (1/f)' = −f'/f². -/
theorem inv_deriv {f : ℝ → ℝ} {f' x : ℝ} (hf : HasDerivAt f f' x) (h0 : f x ≠ 0) :
    HasDerivAt (fun y => (f y)⁻¹) (-f' / f x ^ 2) x :=
  hf.inv h0

section Inverse

variable {E F : Type*} [NormedAddCommGroup E] [NormedSpace ℝ E] [CompleteSpace E]
  [NormedAddCommGroup F] [NormedSpace ℝ F]

/-- Теорема 29, 1°: локальна обернена має похідну (f'(a))⁻¹ у f(a) (III, 8; 43). -/
theorem inverse_function {f : E → F} {f' : E ≃L[ℝ] F} {a : E}
    (hf : HasStrictFDerivAt f (f' : E →L[ℝ] F) a) :
    HasStrictFDerivAt (hf.localInverse f f' a) (f'.symm : F →L[ℝ] E) (f a) :=
  hf.to_localInverse

/-- Теорема 29, 1°: образ околу a — окіл f(a) (відкритість). -/
theorem image_nhds {f : E → F} {f' : E ≃L[ℝ] F} {a : E}
    (hf : HasStrictFDerivAt f (f' : E →L[ℝ] F) a) : Filter.map f (nhds a) = nhds (f a) :=
  hf.map_nhds_eq_of_equiv

/-- Теорема 29: f ∘ g = id біля f(a) і g ∘ f = id біля a. -/
theorem local_inverse_both {f : E → F} {f' : E ≃L[ℝ] F} {a : E}
    (hf : HasStrictFDerivAt f (f' : E →L[ℝ] F) a) :
    (∀ᶠ y in nhds (f a), f (hf.localInverse f f' a y) = y) ∧
      ∀ᶠ x in nhds a, hf.localInverse f f' a (f x) = x :=
  ⟨hf.eventually_right_inverse, hf.eventually_left_inverse⟩

end Inverse

/-- Теорема 28 у формі mathlib (f : E → F, F скінченновимірний, f'(a) сюр'єктивне):
неявна функція задовольняє f(φ(y, k)) = y біля (f(a), 0). -/
theorem implicit_function {E F : Type*} [NormedAddCommGroup E] [NormedSpace ℝ E]
    [CompleteSpace E] [NormedAddCommGroup F] [NormedSpace ℝ F] [FiniteDimensional ℝ F]
    {f : E → F} {f' : E →L[ℝ] F} {a : E} (hf : HasStrictFDerivAt f f' a)
    (hf' : LinearMap.range (f' : E →ₗ[ℝ] F) = ⊤) :
    ∀ᶠ p : F × LinearMap.ker (f' : E →ₗ[ℝ] F) in nhds (f a, 0),
      f (hf.implicitFunction f f' hf' p.1 p.2) = p.1 :=
  hf.map_implicitFunction_eq hf'

/-- Зауваження до C) (с. 313): x ↦ x³ — гомеоморфізм ℝ, але похідна в нулі нуль. -/
theorem cube_deriv_zero : deriv (fun x : ℝ => x ^ 3) 0 = 0 := by
  simp

/-- Зауваження до D): z ↦ z² на ℂ \ {0} не ін'єктивне. -/
theorem square_not_injective : (1 : ℂ) ^ 2 = (-1 : ℂ) ^ 2 ∧ (1 : ℂ) ≠ -1 := by
  constructor
  · norm_num
  · norm_num

end Atlas.An0308
