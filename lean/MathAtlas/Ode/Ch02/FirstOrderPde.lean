import Mathlib

/-!
# de.02.11 Лінійні та квазілінійні рівняння першого порядку (Арнольд, §11, с. 132–142)

* лінійне рівняння: розв'язок сталий уздовж характеристик;
* `u_t + u u_x = 0`: розв'язок сталий уздовж прямих `x = x₀ + u₀ t`; момент зламу для `arcctg`;
* `u = −x tg t` розв'язує `u_t + u u_x = −x`;
* характеристики нелінійного рівняння не покидають `F = 0`;
* задачі: черга, глікований гемоглобін, фреза.
-/

namespace Atlas.De0211

section
variable {E : Type*} [NormedAddCommGroup E] [NormedSpace ℝ E]

/-- П. 3: уздовж характеристики `L_a u = b` перетворюється на `d/dt u = b`. -/
theorem along_characteristic {a : E → E} {b u : E → ℝ} {u' : E → E →L[ℝ] ℝ} {φ : ℝ → E}
    (hu : ∀ x, HasFDerivAt u (u' x) x) (eq : ∀ x, u' x (a x) = b x)
    (hφ : ∀ t, HasDerivAt φ (a (φ t)) t) (t : ℝ) :
    HasDerivAt (fun s => u (φ s)) (b (φ t)) t := by
  have h := (hu (φ t)).comp_hasDerivAt t (hφ t)
  rwa [eq] at h

/-- П. 4: частинки без взаємодії. Якщо `u_t + u u_x = 0` і `ẋ = u(t, x)`, то `u` стала вздовж руху. -/
theorem free_particles {u : ℝ × ℝ → ℝ} {ut ux : ℝ × ℝ → ℝ} {x : ℝ → ℝ}
    (hu : ∀ z, HasFDerivAt u (ut z • ContinuousLinearMap.fst ℝ ℝ ℝ +
      ux z • ContinuousLinearMap.snd ℝ ℝ ℝ) z)
    (eq : ∀ z, ut z + u z * ux z = 0) (hx : ∀ t, HasDerivAt x (u (t, x t)) t) (s t : ℝ) :
    u (s, x s) = u (t, x t) := by
  have key : ∀ r, HasDerivAt (fun q => u (q, x q)) 0 r := fun r => by
    have h := (hu (r, x r)).comp_hasDerivAt r ((hasDerivAt_id' r).prodMk (hx r))
    refine h.congr_deriv ?_
    have e := eq (r, x r)
    simp only [add_apply, smul_apply,
      ContinuousLinearMap.coe_fst', ContinuousLinearMap.coe_snd', smul_eq_mul]
    linarith
  exact is_const_of_deriv_eq_zero (fun r => (key r).differentiableAt) (fun r => (key r).deriv) s t

end

/-- П. 4, задача 1: до моменту `t = 1` відображення `s ↦ s + t·arcctg s` строго зростає… -/
theorem no_crossing {t s : ℝ} (ht : t < 1) : 0 < 1 - t / (1 + s ^ 2) := by
  have h : 0 < 1 + s ^ 2 := by positivity
  rw [sub_pos, div_lt_one h]
  nlinarith [sq_nonneg s]

/-- …а при `t = 1` його похідна в нулі зникає: злам настає в цей момент, а не при `π/2`. -/
theorem breaking : (1 : ℝ) - 1 / (1 + 0 ^ 2) = 0 := by norm_num

/-- П. 4, задача 3: `u = −x tg t` розв'язує `u_t + u u_x = −x`. -/
theorem tangent_solution {t : ℝ} (x : ℝ) (h : Real.cos t ≠ 0) :
    HasDerivAt (fun s => -x * Real.tan s) (-x - (-x * Real.tan t) * (-Real.tan t)) t := by
  refine ((Real.hasDerivAt_tan h).const_mul (-x)).congr_deriv ?_
  rw [Real.tan_eq_sin_div_cos]
  field_simp
  linear_combination x * Real.sin_sq_add_cos_sq t

/-- П. 7, задача 1: `Ḟ = F_x·ẋ + F_p·ṗ + F_y·ẏ = 0` уздовж характеристики. -/
theorem stays_on_surface {n : ℕ} (Fx Fp p : Fin n → ℝ) (Fy : ℝ) :
    Fx ⬝ᵥ Fp + Fp ⬝ᵥ (-Fx - Fy • p) + Fy * (p ⬝ᵥ Fp) = 0 := by
  simp only [dotProduct_sub, dotProduct_neg, dotProduct_smul, smul_eq_mul]
  rw [dotProduct_comm Fp Fx, dotProduct_comm Fp p]
  ring

/-- Задача 1: за паузи `T` і навантаження `r < 1` черга зникає через `T r / (1 − r)`. -/
theorem recovery {T r G : ℝ} (hr : r < 1) (h : r * (T + G) = G) : G = T * r / (1 - r) := by
  have : 1 - r ≠ 0 := by linarith
  field_simp
  linarith

/-- Задача 2: через 30 днів зі 120 видно `7/16` зміни. -/
theorem seen_after_month : 1 - (1 - (30 : ℚ) / 120) ^ 2 = 7 / 16 := by norm_num

/-- Задача 4: відстань від `(c, 0)` до еліпса не менша за `b √(1 − c²/(a² − b²))` (у квадратах). -/
theorem ellipse_distance {a b c x y : ℝ} (hb : 0 < b) (hab : b < a)
    (h : x ^ 2 / a ^ 2 + y ^ 2 / b ^ 2 = 1) :
    b ^ 2 * (1 - c ^ 2 / (a ^ 2 - b ^ 2)) ≤ (x - c) ^ 2 + y ^ 2 := by
  have ha : 0 < a := hb.trans hab
  have hd : 0 < a ^ 2 - b ^ 2 := by nlinarith
  have hy : y ^ 2 = b ^ 2 * (1 - x ^ 2 / a ^ 2) := by
    have : y ^ 2 / b ^ 2 = 1 - x ^ 2 / a ^ 2 := by linarith
    rw [← this]; field_simp
  have key : (x - c) ^ 2 + y ^ 2 - b ^ 2 * (1 - c ^ 2 / (a ^ 2 - b ^ 2)) =
      ((a ^ 2 - b ^ 2) * x - a ^ 2 * c) ^ 2 / (a ^ 2 * (a ^ 2 - b ^ 2)) := by
    rw [hy]
    field_simp
    ring
  have : 0 ≤ ((a ^ 2 - b ^ 2) * x - a ^ 2 * c) ^ 2 / (a ^ 2 * (a ^ 2 - b ^ 2)) := by positivity
  linarith

end Atlas.De0211
