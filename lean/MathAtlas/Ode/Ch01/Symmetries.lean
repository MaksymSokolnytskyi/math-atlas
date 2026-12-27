import Mathlib

/-!
# de.01.06 Симетрії (Арнольд, §6, с. 78–90)

* симетрії ейлерового поля лінійні; тотожність Ейлера;
* однорідне рівняння розділяється; ваги; подібність розв'язків;
* задачі: стискання подвійної системи, рівновага norm / weight decay.
-/

namespace Atlas.De0106

section
variable {E F : Type*} [NormedAddCommGroup E] [NormedSpace ℝ E]
  [NormedAddCommGroup F] [NormedSpace ℝ F]

/-- П. 1, задача 3: відображення, що комутує з розтягами й диференційовне в нулі, — лінійне. -/
theorem euler_symmetry_linear {g : E → F} {g' : E →L[ℝ] F} (hg : HasFDerivAt g g' 0)
    (h : ∀ c : ℝ, 0 < c → ∀ x, g (c • x) = c • g x) (x : E) : g x = g' x := by
  have h1 : HasDerivAt (fun s : ℝ => s • x) x 0 := by
    simpa using (hasDerivAt_id' (0 : ℝ)).smul_const x
  have hg0 : HasFDerivAt g g' ((fun s : ℝ => s • x) 0) := by simpa using hg
  have h2 : HasDerivWithinAt (fun s : ℝ => g (s • x)) (g' x) (Set.Ioi 0) 0 :=
    (hg0.comp_hasDerivAt (0 : ℝ) h1).hasDerivWithinAt
  have h3 : HasDerivWithinAt (fun s : ℝ => s • g x) (g x) (Set.Ioi 0) 0 := by
    have : HasDerivAt (fun s : ℝ => s • g x) (g x) 0 := by
      simpa using (hasDerivAt_id' (0 : ℝ)).smul_const (g x)
    exact this.hasDerivWithinAt
  have g0 : g 0 = 0 := by
    have e := h 2 (by norm_num) 0
    rw [smul_zero, two_smul] at e
    exact left_eq_add.mp e
  have h4 : HasDerivWithinAt (fun s : ℝ => g (s • x)) (g x) (Set.Ioi 0) 0 := by
    refine h3.congr (fun s hs => h s hs x) ?_
    simp [g0]
  exact (uniqueDiffWithinAt_Ioi (0 : ℝ)).eq_deriv _ h4 h2

/-- П. 3, теорема Ейлера: `f(eˢx) = e^{rs} f(x)` ⇒ похідна вздовж ейлерового поля дорівнює `r f`. -/
theorem euler_identity {f : E → ℝ} {f' : E →L[ℝ] ℝ} {x : E} {r : ℝ} (hf : HasFDerivAt f f' x)
    (h : ∀ s : ℝ, f (Real.exp s • x) = Real.exp (r * s) * f x) : f' x = r * f x := by
  have h1 : HasDerivAt (fun s : ℝ => Real.exp s • x) x 0 := by
    simpa using (Real.hasDerivAt_exp 0).smul_const x
  have hf0 : HasFDerivAt f f' ((fun s : ℝ => Real.exp s • x) 0) := by simpa using hf
  have h2 := hf0.comp_hasDerivAt (0 : ℝ) h1
  have h3 : HasDerivAt (fun s : ℝ => Real.exp (r * s) * f x) (r * f x) 0 := by
    have e := (((hasDerivAt_id' (0 : ℝ)).const_mul r).exp).mul_const (f x)
    simpa using e
  exact h2.unique (h3.congr_of_eventuallyEq (Filter.Eventually.of_forall h))

end

/-- П. 3: підстановка `y = vx` розділяє змінні: `v′ = (F(v) − v)/x`. -/
theorem homogeneous_separates {y F : ℝ → ℝ} {x : ℝ} (hx : x ≠ 0)
    (h : HasDerivAt y (F (y x / x)) x) :
    HasDerivAt (fun s => y s / s) ((F (y x / x) - y x / x) / x) x := by
  have h1 := h.div (hasDerivAt_id' x) hx
  convert h1 using 1
  field_simp

/-- П. 4, задача 1: `−x/y³` має вагу `−1` за ваг `2` і `1`. -/
theorem weights_example (s x y : ℝ) :
    -(Real.exp s ^ 2 * x) / (Real.exp s * y) ^ 3 = (Real.exp s)⁻¹ * (-x / y ^ 3) := by
  have h := Real.exp_ne_zero s
  by_cases hy : y = 0
  · simp [hy]
  · field_simp

/-- П. 5, задачі 2–3: поле степеня `m + 1`; розтяг розв'язку в `c` разів — розв'язок, що йде
в `cᵐ` разів швидше. -/
theorem rescaled_solution {φ v : ℝ → ℝ} {c : ℝ} {m : ℕ} (hv : ∀ x, v (c * x) = c ^ (m + 1) * v x)
    (hφ : ∀ t, HasDerivAt φ (v (φ t)) t) (t : ℝ) :
    HasDerivAt (fun s => c * φ (c ^ m * s)) (v (c * φ (c ^ m * t))) t := by
  have h1 : HasDerivAt (fun s : ℝ => c ^ m * s) (c ^ m) t := by
    simpa using (hasDerivAt_id' t).const_mul (c ^ m)
  have h2 := ((hφ (c ^ m * t)).comp t h1).const_mul c
  rw [hv]
  exact h2.congr_deriv (by ring)

/-- Задача 3: з `ȧ = −K/a³` випливає, що `a⁴` спадає рівномірно. -/
theorem inspiral {a : ℝ → ℝ} {K t : ℝ} (h : HasDerivAt a (-K / a t ^ 3) t) (h0 : a t ≠ 0) :
    HasDerivAt (fun s => a s ^ 4) (-4 * K) t := by
  have h1 := h.pow 4
  convert h1 using 1
  field_simp
  norm_num
  left
  ring

/-- Задача 4: рівновага між шумом градієнта і weight decay. -/
theorem norm_balance {w η l_ : ℝ} (hw : w ≠ 0) (hη : η ≠ 0) (hl : l_ ≠ 0)
    (h : 2 * η * l_ * w ^ 2 = η ^ 2 / w ^ 2) : w ^ 4 = η / (2 * l_) := by
  rw [eq_div_iff (pow_ne_zero 2 hw)] at h
  rw [eq_div_iff (mul_ne_zero two_ne_zero hl)]
  apply mul_left_cancel₀ hη
  linear_combination h

end Atlas.De0106
