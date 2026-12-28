import Mathlib

/-!
# Арнольд, гл. 5, §34. Дотичне розшарування

Правило ланцюжка як функторіальність; три дотичні поля на `S³`; лінійно поляризована антена не може світити навсібіч;
спуск по групі поворотів; реакція стрижня.
-/

namespace Atlas.De0534

/-- П. 4, задача 1: `(g ∘ f)_* = g_* ∘ f_*`. -/
theorem tangent_functor {E F G : Type*} [NormedAddCommGroup E] [NormedSpace ℝ E] [NormedAddCommGroup F]
    [NormedSpace ℝ F] [NormedAddCommGroup G] [NormedSpace ℝ G] {f : E → F} {g : F → G}
    (hf : Differentiable ℝ f) (hg : Differentiable ℝ g) :
    tangentMap (modelWithCornersSelf ℝ E) (modelWithCornersSelf ℝ G) (g ∘ f) =
      tangentMap (modelWithCornersSelf ℝ F) (modelWithCornersSelf ℝ G) g ∘
        tangentMap (modelWithCornersSelf ℝ E) (modelWithCornersSelf ℝ F) f :=
  tangentMap_comp hg.mdifferentiable hf.mdifferentiable

/-- П. 3: вектори `qi`, `qj`, `qk` перпендикулярні до `q` і між собою — `S³` причесано трьома способами. -/
theorem quaternion_frame (w x y z : ℝ) :
    (w * -x + x * w + y * z + z * -y = 0) ∧ (w * -y + x * -z + y * w + z * x = 0) ∧
      (w * -z + x * y + y * -x + z * w = 0) ∧ ((-x) * -y + w * -z + z * w + (-y) * x = 0) ∧
        ((-x) * -z + w * y + z * -x + (-y) * w = 0) ∧ ((-y) * -z + (-z) * y + w * -x + x * w = 0) := by
  refine ⟨?_, ?_, ?_, ?_, ?_, ?_⟩ <;> ring

/-- Задача 1: середнє арифметичне кутів 23 год і 1 год — полудень, а середній вектор показує північ. -/
theorem noon_is_wrong : (23 + 1 : ℝ) / 2 = 12 ∧
    Real.sin (2 * Real.pi * 23 / 24) + Real.sin (2 * Real.pi * 1 / 24) = 0 := by
  refine ⟨by norm_num, ?_⟩
  have : 2 * Real.pi * 23 / 24 = 2 * Real.pi - 2 * Real.pi * 1 / 24 := by ring
  rw [this, Real.sin_two_pi_sub]
  ring

/-- Задача 4: на сфері `(x, v) = 0`, тож проєкція прискорення на `x` дорівнює `−|v|²`; звідси реакція `λ = x₃ − |v|²`. -/
theorem rod_force {x y z u v w l : ℝ} (hs : x ^ 2 + y ^ 2 + z ^ 2 = 1)
    (h : x * (l * x) + y * (l * y) + z * (l * z - 1) = -(u ^ 2 + v ^ 2 + w ^ 2)) :
    l = z - (u ^ 2 + v ^ 2 + w ^ 2) := by
  have : l * (x ^ 2 + y ^ 2 + z ^ 2) - z = -(u ^ 2 + v ^ 2 + w ^ 2) := by linarith
  rw [hs] at this
  linarith

/-- Задача 2: два блоки з добутками власних чисел `p`, `q`: порівну — найкраще. -/
theorem balance (p q : ℝ) : 2 * √(√p * √q) ≤ √p + √q := by
  have a := Real.sqrt_nonneg p
  have b := Real.sqrt_nonneg q
  rw [Real.sqrt_mul a]
  nlinarith [sq_nonneg (√√p - √√q), Real.sq_sqrt a, Real.sq_sqrt b]

end Atlas.De0534
