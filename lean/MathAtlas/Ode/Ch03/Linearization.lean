import Mathlib

/-!
# de.03.13 Лінійні задачі (Арнольд, §13, с. 157–160)

* лінеаризація не залежить від координат;
* однопараметрична група лінійних перетворень розв'язує `ẋ = Ax`; ізометрії мають кососиметричний `A`;
* задачі: тектонічна плита, акселерометр, траулер, час до зіткнення.
-/

namespace Atlas.De0313

variable {E F : Type*} [NormedAddCommGroup E] [NormedSpace ℝ E] [NormedAddCommGroup F]
  [NormedSpace ℝ F]

/-- П. 1, задача 1: нове поле в старій точці — `H(x)·v(x)`, де `H = h′`. Якщо `v(0) = 0`, то його
похідна в нулі `H(0) ∘ A`: друга похідна заміни випадає. -/
theorem pushforward_derivative {v : E → E} {A : E →L[ℝ] E} {H : E → E →L[ℝ] F}
    {H' : E →L[ℝ] E →L[ℝ] F} (hv : HasFDerivAt v A 0) (h0 : v 0 = 0) (hH : HasFDerivAt H H' 0) :
    HasFDerivAt (fun x => H x (v x)) ((H 0).comp A) 0 := by
  have h := hH.clm_apply hv
  refine h.congr_fderiv ?_
  ext x
  simp [h0]

/-- П. 1: без `v(0) = 0` це хибно: `v = 1`, заміна з `h′ = 1 + x` дає похідну `1`, а не `0`. -/
theorem no_linearization : HasDerivAt (fun x : ℝ => (1 + x) * 1) 1 0 := by
  simpa using (hasDerivAt_id' (0 : ℝ)).const_add 1

/-- П. 2, задача 1: рух точки під дією лінійної однопараметричної групи розв'язує `ẋ = Ax`. -/
theorem group_solves {g : ℝ → E →L[ℝ] E} {A : E →L[ℝ] E} (hadd : ∀ s t, g (s + t) = (g s).comp (g t))
    (hA : HasDerivAt g A 0) (x : E) (t : ℝ) : HasDerivAt (fun s => g s x) (A (g t x)) t := by
  have h1 : HasDerivAt (fun s => g (s - t)) A t := by
    have h := HasDerivAt.comp_sub_const t t (f := g) (f' := A) (by simpa using hA)
    simpa using h
  have h2 := h1.clm_apply (hasDerivAt_const t (g t x))
  simp only [map_zero, add_zero] at h2
  refine h2.congr_of_eventuallyEq (Filter.Eventually.of_forall fun s => ?_)
  change g s x = g (s - t) (g t x)
  rw [← ContinuousLinearMap.comp_apply, ← hadd, sub_add_cancel]

/-- П. 2, задача 2: якщо `g^t` зберігає довжини, то `(Ax, x) = 0`. -/
theorem skew_of_isometry {V : Type*} [NormedAddCommGroup V] [InnerProductSpace ℝ V]
    {φ : ℝ → V} {v : V} {t : ℝ} (hφ : HasDerivAt φ v t) (hc : ∀ s, ‖φ s‖ = ‖φ t‖) :
    inner ℝ (φ t) v = 0 := by
  have h1 := hφ.norm_sq
  have h2 : HasDerivAt (fun s => ‖φ s‖ ^ 2) 0 t := by
    simp_rw [hc]
    exact hasDerivAt_const t _
  have h3 := h1.unique h2
  linarith

/-- П. 2, задача 2: `[ω, x]` перпендикулярний і до `x`, і до `ω`. -/
theorem cross_orthogonal (w x : Fin 3 → ℝ) :
    x ⬝ᵥ crossProduct w x = 0 ∧ w ⬝ᵥ crossProduct w x = 0 :=
  ⟨dot_cross_self w x, dot_self_cross w x⟩

/-- Задача 2: рівновага `u = x/d` вимагає напруги `V² ∝ u(1 − u)²`, а це не більше за `4/27`. -/
theorem pull_in {u : ℝ} (h1 : u ≤ 1) : u * (1 - u) ^ 2 ≤ 4 / 27 := by
  nlinarith [mul_nonneg (sub_nonneg.mpr h1) (sq_nonneg (3 * u - 1)), sq_nonneg (3 * u - 1)]

/-- Задача 2: жорсткість лінеаризованого рівняння додатна рівно до третини зазору. -/
theorem stiffness_pos {u : ℝ} (h1 : u < 1) : 0 < (1 - 3 * u) / (1 - u) ↔ u < 1 / 3 := by
  rw [div_pos_iff_of_pos_right (by linarith)]
  constructor <;> intro h <;> linarith

/-- Задача 3: `1/T² = a − bm`; за `T(0) = 8`, `T(20) = 14` нуль — при `m = 980/33 ≈ 29,7`. -/
theorem trawler {a b m : ℝ} (h0 : a = 1 / 8 ^ 2) (h1 : a - b * 20 = 1 / 14 ^ 2)
    (hm : a - b * m = 0) : m = 980 / 33 := by
  have hb : b = 33 / 62720 := by linarith
  rw [h0, hb] at hm
  linarith

/-- Задача 4: при зближенні зі сталою швидкістю розмір `s = c/(T − t)` росте за законом
`ṡ = s/(T − t)`: множник і є оберненим часом до зіткнення. -/
theorem looming {c T t : ℝ} (h : T - t ≠ 0) :
    HasDerivAt (fun s => c / (T - s)) (c / (T - t) / (T - t)) t := by
  have h1 := ((hasDerivAt_id' t).const_sub T).fun_inv h
  exact (h1.const_mul c).congr_deriv (by field_simp) |>.congr_of_eventuallyEq
    (Filter.Eventually.of_forall fun s => by simp [div_eq_mul_inv])

end Atlas.De0313
