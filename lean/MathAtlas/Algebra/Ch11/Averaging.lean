import Mathlib

/-!
# al.11.02 Повна звідність (Вінберг, §11.2, с. 491–496)

* лема 1 (для лінійної дії): сума за орбітою нерухома;
* теорема 1 (Машке);
* задача 1: усереднена матриця Грама; задача 2: три взаємно перпендикулярні положення.
-/

open Matrix

namespace Atlas.Al1102

/-- Лема 1: середнє за скінченною групою нерухоме. -/
theorem average_fixed {K G V : Type*} [Field K] [Group G] [Fintype G] [AddCommGroup V] [Module K V]
    (ρ : Representation K G V) (h : G) (v : V) :
    ρ h ((Fintype.card G : K)⁻¹ • ∑ g, ρ g v) = (Fintype.card G : K)⁻¹ • ∑ g, ρ g v := by
  rw [map_smul, map_sum]
  congr 1
  refine Fintype.sum_equiv (Equiv.mulLeft h) _ _ fun g => ?_
  simp [map_mul]

/-- Теорема 1 (Машке): інваріантний підпростір має інваріантне доповнення. -/
theorem maschke {K G V : Type*} [Field K] [Group G] [Finite G] [NeZero (Nat.card G : K)]
    [AddCommGroup V] [Module (MonoidAlgebra K G) V] (U : Submodule (MonoidAlgebra K G) V) :
    ∃ W : Submodule (MonoidAlgebra K G) V, IsCompl U W :=
  MonoidAlgebra.Submodule.exists_isCompl U

/-- Задача 1: сума матриці Грама за симетрією третього порядку. -/
theorem lattice (a b c : ℝ) :
    !![a, c; c, b] + !![0, -1; 1, -1]ᵀ * !![a, c; c, b] * !![0, -1; 1, -1] +
        !![-1, 1; -1, 0]ᵀ * !![a, c; c, b] * !![-1, 1; -1, 0] =
      (a + b + (a + 2 * c + b)) • !![1, -1 / 2; -1 / 2, 1] := by
  ext i j
  fin_cases i <;> fin_cases j <;> simp [Matrix.mul_apply, Fin.sum_univ_two] <;> ring

/-- Задача 2: сума `3cos²θ − 1` за трьома взаємно перпендикулярними напрямками — нуль. -/
theorem three_axes (x y z : ℝ) (h : x ^ 2 + y ^ 2 + z ^ 2 = 1) :
    (3 * x ^ 2 - 1) + (3 * y ^ 2 - 1) + (3 * z ^ 2 - 1) = 0 := by
  linear_combination 3 * h

end Atlas.Al1102
