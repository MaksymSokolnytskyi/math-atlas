import Mathlib

/-!
# al.10.01 Прямі й напівпрямі добутки (Вінберг, гл. 10 §1, с. 441–448)

* лема 1: `normal_commute`; зовнішній добуток: `mul_rule`, `conj_rule`, `card`;
* приклад 16: `twists_7_5`, `twists_7_3`, `twists_12`;
* розширення без доповнення: `no_involution`, `glide`; задача 4: `neuron_flip`.
-/

namespace Atlas.Al1001

theorem normal_commute {G : Type*} [Group G] (H K : Subgroup G) [H.Normal] [K.Normal]
    (h : Disjoint H K) (x y : G) (hx : x ∈ H) (hy : y ∈ K) : x * y = y * x :=
  Subgroup.commute_of_normal_of_disjoint H K inferInstance inferInstance h x y hx hy

theorem mul_rule {N H : Type*} [Group N] [Group H] (φ : H →* MulAut N) (n₁ n₂ : N) (h₁ h₂ : H) :
    (⟨n₁, h₁⟩ * ⟨n₂, h₂⟩ : N ⋊[φ] H) = ⟨n₁ * φ h₁ n₂, h₁ * h₂⟩ :=
  rfl

theorem conj_rule {N H : Type*} [Group N] [Group H] (φ : H →* MulAut N) (n : N) (h : H) :
    (SemidirectProduct.inl (φ h n) : N ⋊[φ] H) =
      SemidirectProduct.inr h * SemidirectProduct.inl n * SemidirectProduct.inr h⁻¹ :=
  SemidirectProduct.inl_aut h n

theorem card {N H : Type*} [Group N] [Group H] (φ : H →* MulAut N) :
    Nat.card (N ⋊[φ] H) = Nat.card N * Nat.card H := by
  rw [← Nat.card_prod]
  exact Nat.card_congr SemidirectProduct.equivProd

theorem twists_7_5 : ∀ k : ZMod 7, k ^ 5 = 1 → k = 1 := by decide

theorem twists_7_3 : ∀ k : ZMod 7, k ^ 3 = 1 ↔ k = 1 ∨ k = 2 ∨ k = 4 := by decide

theorem twists_12 : ∀ k : ZMod 12, k ^ 2 = 1 ↔ k = 1 ∨ k = 5 ∨ k = 7 ∨ k = 11 := by decide

/-- У `ℤ` немає елемента порядку 2, тож `2ℤ` не має доповнення. -/
theorem no_involution (x : ℤ) (h : x + x = 0) : x = 0 := by omega

/-- Квадрат ковзного відбиття — ненульовий зсув. -/
theorem glide (m n : ℤ) (x y : ℚ) :
    ((x + 1 / 2 + m) + 1 / 2 + m = x + (2 * m + 1 : ℤ)) ∧ (-(-y + n) + n = y) ∧
      (2 * m + 1 : ℤ) ≠ 0 := by
  refine ⟨by push_cast; ring, by ring, by omega⟩

theorem neuron_flip (w b v x : ℝ) :
    -v * Real.tanh (-w * x + -b) = v * Real.tanh (w * x + b) := by
  rw [show -w * x + -b = -(w * x + b) by ring, Real.tanh_neg]
  ring

end Atlas.Al1001
