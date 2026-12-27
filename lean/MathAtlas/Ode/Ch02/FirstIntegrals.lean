import Mathlib

/-!
# de.02.10 Похідна вздовж поля й перші інтеграли (Арнольд, §10, с. 124–132)

* `L_v f` — похідна `f` уздовж розв'язку; `L_v f = 0` ⇒ `f` стала вздовж розв'язків;
* `[∂ₓ, x∂ₓ] = ∂ₓ`; тотожність Якобі для комутатора матриць;
* у системи з променями немає непостійних перших інтегралів; секторіальна швидкість;
* задачі: дискретний осцилятор, вільне тверде тіло.
-/

namespace Atlas.De0210

section
variable {E : Type*} [NormedAddCommGroup E] [NormedSpace ℝ E] {v : E → E} {f : E → ℝ}
  {f' : E → E →L[ℝ] ℝ} {φ : ℝ → E}

/-- П. 1: похідна `f ∘ φ` дорівнює значенню `df` на векторі поля. -/
theorem lie_along (hf : ∀ x, HasFDerivAt f (f' x) x) (hφ : ∀ t, HasDerivAt φ (v (φ t)) t) (t : ℝ) :
    HasDerivAt (fun s => f (φ s)) (f' (φ t) (v (φ t))) t :=
  (hf (φ t)).comp_hasDerivAt t (hφ t)

/-- П. 5: якщо `L_v f = 0`, то `f` стала вздовж кожного розв'язку. -/
theorem first_integral_constant (hf : ∀ x, HasFDerivAt f (f' x) x)
    (hφ : ∀ t, HasDerivAt φ (v (φ t)) t) (h0 : ∀ x, f' x (v x) = 0) (s t : ℝ) :
    f (φ s) = f (φ t) := by
  refine is_const_of_deriv_eq_zero (f := fun s => f (φ s))
    (fun u => (lie_along hf hφ u).differentiableAt) (fun u => ?_) s t
  rw [(lie_along hf hφ u).deriv, h0]

/-- П. 5, приклад: неперервний перший інтеграл поля `v(x) = x` сталий. -/
theorem no_integral_on_rays (hf : Continuous f) (h : ∀ (s : ℝ) (x : E), f (Real.exp s • x) = f x)
    (x : E) : f x = f 0 := by
  have h1 : Filter.Tendsto (fun s : ℝ => f (Real.exp s • x)) Filter.atBot (nhds (f 0)) := by
    have h2 : Filter.Tendsto (fun s : ℝ => Real.exp s • x) Filter.atBot (nhds ((0 : ℝ) • x)) :=
      Real.tendsto_exp_atBot.smul_const x
    rw [zero_smul] at h2
    exact (hf.tendsto 0).comp h2
  have h3 : Filter.Tendsto (fun s : ℝ => f (Real.exp s • x)) Filter.atBot (nhds (f x)) := by
    simpa only [h] using tendsto_const_nhds
  exact tendsto_nhds_unique h3 h1

end

/-- П. 4: `∂ₓ(x f′) = f′ + x f″`, тобто `[∂ₓ, x∂ₓ] f = f′`. -/
theorem bracket_shift_scale {g : ℝ → ℝ} {g' x : ℝ} (h : HasDerivAt g g' x) :
    HasDerivAt (fun s => s * g s) (g x + x * g') x := by
  exact ((hasDerivAt_id' x).mul h).congr_deriv (by ring)

/-- П. 4, задача 4: тотожність Якобі для матриць. -/
theorem jacobi {n : Type*} [Fintype n] [DecidableEq n] (A B C : Matrix n n ℝ) :
    ((A * B - B * A) * C - C * (A * B - B * A)) + ((B * C - C * B) * A - A * (B * C - C * B)) +
      ((C * A - A * C) * B - B * (C * A - A * C)) = 0 := by
  noncomm_ring

/-- П. 7, задача 2: у центральному полі `r̈ = a·r` величина `xẏ − yẋ` стала. -/
theorem areal_velocity {x y u w : ℝ → ℝ} {a t : ℝ} (hx : HasDerivAt x (u t) t)
    (hy : HasDerivAt y (w t) t) (hu : HasDerivAt u (a * x t) t) (hw : HasDerivAt w (a * y t) t) :
    HasDerivAt (fun s => x s * w s - y s * u s) 0 t :=
  ((hx.mul hw).sub (hy.mul hu)).congr_deriv (by ring)

/-- Задача 3: схема Ейлера множить енергію на `1 + h²` щокроку. -/
theorem euler_gain (h x p : ℝ) :
    (x + h * p) ^ 2 + (p - h * x) ^ 2 = (1 + h ^ 2) * (x ^ 2 + p ^ 2) := by ring

/-- Задача 3: схема «спершу `p`, потім `x`» зберігає `x² + p² − h·x·p`. -/
theorem symplectic_invariant (h x p : ℝ) :
    let p₁ := p - h * x
    let x₁ := x + h * p₁
    x₁ ^ 2 + p₁ ^ 2 - h * x₁ * p₁ = x ^ 2 + p ^ 2 - h * x * p := by
  intro p₁ x₁
  simp only [x₁, p₁]
  ring

/-- Задача 4: енергія та квадрат моменту — перші інтеграли рівнянь Ейлера. -/
theorem euler_top {I J K a b c a' b' c' : ℝ} (h1 : I * a' = (J - K) * b * c)
    (h2 : J * b' = (K - I) * c * a) (h3 : K * c' = (I - J) * a * b) :
    I * a' * a + J * b' * b + K * c' * c = 0 ∧
      I * (I * a') * a + J * (J * b') * b + K * (K * c') * c = 0 := by
  rw [h1, h2, h3]
  constructor <;> ring

end Atlas.De0210
