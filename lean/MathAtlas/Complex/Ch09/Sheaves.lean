import Mathlib

/-!
# Шабат, ч. 2, §11. Методи теорії пучків

`δδ = 0`, незалежність від вибору `ρ`, замкнений ланцюг, сеанси, множина збігу.
-/

namespace Atlas.Ca0911

/-- Кограниця нульового коланцюга — коцикл. -/
theorem delta_delta {ι G : Type*} [AddCommGroup G] (h : ι → G) (a b c : ι) :
    (h c - h b) - (h c - h a) + (h b - h a) = 0 := by abel

/-- (11) при `p = 1`: `σδh + δσh = ρ'h - ρh`. -/
theorem homotopy {ι G : Type*} [AddCommGroup G] (h : ι → ι → G) (a b a' b' : ι) :
    ((h a' b' - h a b' + h a a') - (h b b' - h a b' + h a b)) + (h b b' - h a a')
      = h a' b' - h a b := by abel

/-- Глибини вздовж замкненого ланцюга дають у сумі нуль. -/
theorem closed_chain {G : Type*} [AddCommGroup G] (z : ℕ → G) (n : ℕ) (h : z n = z 0) :
    ∑ k ∈ Finset.range n, (z (k + 1) - z k) = 0 := by
  rw [Finset.sum_range_sub, h, sub_self]

/-- Сеанс, активний у дні `a, …, b`, дає днів на один більше, ніж сусідніх пар. -/
theorem one_session (a b : ℕ) (h : a ≤ b) :
    (Finset.Icc a b).card = (Finset.Ico a b).card + 1 := by
  simp; omega

/-- Лема, на якій стоїть єдиність: у гаусдорфовому просторі множина збігу замкнена. -/
theorem coincide_closed {X Y : Type*} [TopologicalSpace X] [TopologicalSpace Y] [T2Space Y]
    (f g : X → Y) (hf : Continuous f) (hg : Continuous g) : IsClosed {x | f x = g x} :=
  isClosed_eq hf hg

end Atlas.Ca0911
