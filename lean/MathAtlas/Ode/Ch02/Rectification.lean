import Mathlib

/-!
# de.02.07 Теореми про випрямлення (Арнольд, §7, с. 91–106)

* випрямлення `ẋ = x + t` без зміни часу; гілки `ẋ = −2tx²`;
* поле площин `y dx + dz = 0` не дотикається до жодної поверхні;
* композиція перетворень `g_{t₀}^t`; похідна за параметром; випрямлення векторного поля;
* залишок розбіжного ряду Ейлера.
-/

namespace Atlas.De0207

open Real

/-- П. 1, задача 6: уздовж розв'язків `ẋ = x + t` величина `(x + t + 1)e^{−t}` стала. -/
theorem straighten_affine {x : ℝ → ℝ} {t : ℝ} (h : HasDerivAt x (x t + t) t) :
    HasDerivAt (fun s => (x s + s + 1) * exp (-s)) 0 t := by
  have h1 : HasDerivAt (fun s => x s + s + 1) (x t + t + 1) t :=
    (h.add (hasDerivAt_id' t)).add_const 1
  have h2 : HasDerivAt (fun s => exp (-s)) (exp (-t) * -1) t := (hasDerivAt_neg t).exp
  exact (h1.mul h2).congr_deriv (by ring)

/-- П. 1, задача 4: `x = 1/(t² + c)` — розв'язок `ẋ = −2tx²`. -/
theorem two_branches {c t : ℝ} (h : t ^ 2 + c ≠ 0) :
    HasDerivAt (fun s => 1 / (s ^ 2 + c)) (-2 * t * (1 / (t ^ 2 + c)) ^ 2) t := by
  have h1 : HasDerivAt (fun s : ℝ => s ^ 2 + c) (2 * t) t := by
    simpa using (hasDerivAt_pow 2 t).add_const c
  have h2 := (hasDerivAt_const t (1 : ℝ)).div h1 h
  refine h2.congr_deriv ?_
  field_simp
  ring

/-- П. 1, задача 3: немає поверхні `z = z(x, y)`, дотичної до поля площин `y dx + dz = 0`. -/
theorem no_tangent_surface : ¬∃ z : ℝ → ℝ → ℝ,
    (∀ x y, HasDerivAt (fun s => z s y) (-y) x) ∧ ∀ x y, HasDerivAt (fun s => z x s) 0 y := by
  rintro ⟨z, hx, hy⟩
  have h : ∀ x, z x 1 = z x 0 := fun x =>
    is_const_of_deriv_eq_zero (fun y => (hy x y).differentiableAt) (fun y => (hy x y).deriv) 1 0
  have h1 : HasDerivAt (fun s => z s 0) (-1) 0 := by
    have e : (fun s => z s 1) = fun s => z s 0 := funext h
    simpa [e] using hx 0 1
  have h2 := h1.unique (hx 0 0)
  norm_num at h2

/-- П. 4: якщо `g s t` залежать лише від `t − s` і `g_s^t g_r^s = g_r^t`, то це потік. -/
theorem autonomous_flow {M : Type*} {g : ℝ → ℝ → M → M} {f : ℝ → M → M}
    (hc : ∀ r s t x, g s t (g r s x) = g r t x) (ha : ∀ s t, g s t = f (t - s)) (s t : ℝ) (x : M) :
    f (s + t) x = f t (f s x) := by
  have h := hc 0 s (s + t) x
  rw [ha s (s + t), ha 0 s, ha 0 (s + t)] at h
  simpa using h.symm

/-- П. 5, задача 1: похідна розв'язку `ẋ = x(a − x)` за `a` (при `a = 1`, `x ≡ 1`): `v̇ = 1 − v`. -/
theorem logistic_variation (t : ℝ) :
    HasDerivAt (fun s => 1 - exp (-s)) (1 - (1 - exp (-t))) t := by
  have h2 : HasDerivAt (fun s => exp (-s)) (exp (-t) * -1) t := (hasDerivAt_neg t).exp
  exact (h2.const_sub 1).congr_deriv (by ring)

/-- П. 7, задача 2(3): `ξ = x₂ + x₁²/2` росте зі швидкістю `1`. -/
theorem box_time {x y : ℝ → ℝ} {t : ℝ} (hx : HasDerivAt x (x t) t)
    (hy : HasDerivAt y (1 - x t ^ 2) t) : HasDerivAt (fun s => y s + x s ^ 2 / 2) 1 t := by
  have h := hy.add ((hx.pow 2).div_const 2)
  exact h.congr_deriv (by push_cast; ring)

/-- П. 7, задача 2(3): `η = x₁e^{−ξ}` не змінюється. -/
theorem box_label {x y : ℝ → ℝ} {t : ℝ} (hx : HasDerivAt x (x t) t)
    (hy : HasDerivAt y (1 - x t ^ 2) t) :
    HasDerivAt (fun s => x s * exp (-(y s + x s ^ 2 / 2))) 0 t := by
  have h := hx.mul (box_time hx hy).neg.exp
  exact h.congr_deriv (by ring)

/-- Задача 1: похибка часткової суми геометричного ряду не більша за перший відкинутий доданок. -/
theorem euler_remainder {q : ℝ} (hq : 0 ≤ q) (n : ℕ) :
    |1 / (1 + q) - ∑ k ∈ Finset.range n, (-q) ^ k| ≤ q ^ n := by
  have h : 1 / (1 + q) - ∑ k ∈ Finset.range n, (-q) ^ k = (-q) ^ n / (1 + q) := by
    have h0 : (1 + q) ≠ 0 := by positivity
    have e := geom_sum_mul (-q) n
    field_simp
    linarith
  rw [h, abs_div, abs_pow, abs_neg, abs_of_nonneg hq, abs_of_pos (by positivity : 0 < 1 + q)]
  exact div_le_self (by positivity) (by linarith)

end Atlas.De0207
