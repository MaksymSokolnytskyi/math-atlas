import Mathlib

/-!
# Шабат, ч. 2, §7. Області голоморфності

Оболонка відносно класу функцій; оцінка зі степенями; заміна змінної, поділені різниці.
-/

namespace Atlas.Ca0807

/-- П. 21: оболонка множини `K` відносно класу функцій `F` (супремум записано через верхні межі). -/
def hull {X : Type*} (F : Set (X → ℂ)) (K : Set X) : Set X :=
  {x | ∀ f ∈ F, ∀ M : ℝ, (∀ y ∈ K, ‖f y‖ ≤ M) → ‖f x‖ ≤ M}

theorem subset_hull {X : Type*} (F : Set (X → ℂ)) (K : Set X) : K ⊆ hull F K :=
  fun x hx _ _ _ h => h x hx

/-- Більший клас — менша оболонка. -/
theorem hull_anti {X : Type*} {F G : Set (X → ℂ)} (h : F ⊆ G) (K : Set X) : hull G K ⊆ hull F K :=
  fun _ hx f hf => hx f (h hf)

/-- Оболонка оболонки нічого не додає. -/
theorem hull_idem {X : Type*} (F : Set (X → ℂ)) (K : Set X) : hull F (hull F K) = hull F K := by
  apply Set.Subset.antisymm
  · intro x hx f hf M hM
    exact hx f hf M fun y hy => hy f hf M hM
  · exact subset_hull F _

/-- Контрприклад до теореми 3: для `F = {eᶻ}` оболонка нуля — уся півплощина `Re z ≤ 0`. -/
theorem hull_exp : hull {Complex.exp} {0} = {z : ℂ | z.re ≤ 0} := by
  ext z
  simp only [hull, Set.mem_setOf_eq, Set.mem_singleton_iff, forall_eq, Complex.exp_zero, norm_one,
    Complex.norm_exp]
  constructor
  · intro h
    exact Real.exp_le_one_iff.mp (h 1 le_rfl)
  · intro h M hM
    exact (Real.exp_le_one_iff.mpr h).trans hM

/-- Задача 3: `t = 2w/(1 − w)` обернене до `w = t/(t + 2)`. -/
theorem euler_variable (t : ℝ) (h : t + 2 ≠ 0) : 2 * (t / (t + 2)) / (1 - t / (t + 2)) = t := by
  have h' : 1 - t / (t + 2) = 2 / (t + 2) := by field_simp; ring
  rw [h']
  field_simp

/-- Задача 4: для куба поділена різниця — многочлен, особливість усувна. -/
theorem cube_difference (a b : ℝ) (h : a ≠ b) : (a ^ 3 - b ^ 3) / (a - b) = a ^ 2 + a * b + b ^ 2 := by
  have : a - b ≠ 0 := sub_ne_zero.mpr h
  field_simp
  ring

end Atlas.Ca0807
