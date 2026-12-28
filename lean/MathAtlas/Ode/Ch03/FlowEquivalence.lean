import Mathlib

/-!
# Арнольд, гл. 3, §21. Класифікація особливих точок лінійних систем

Лінійна еквівалентність потоків — подібність операторів; одиничний оператор подібний лише собі; ті самі фазові
криві, але різні потоки; тотожність для інваріантів градієнта швидкості; два алгоритми обмеження запитів.
-/

namespace Atlas.De0321

open NormedSpace

variable {𝔸 : Type*} [NormedRing 𝔸] [NormedAlgebra ℝ 𝔸] [CompleteSpace 𝔸]

/-- П. 3–4: якщо `H e^{tA} = e^{tB} H` для всіх `t`, то `HA = BH`: диференціюємо в нулі. -/
theorem generator_of_conjugacy {A B H : 𝔸}
    (h : ∀ t : ℝ, H * exp (t • A) = exp (t • B) * H) : H * A = B * H := by
  have hA := (hasDerivAt_exp_smul_const (𝕂 := ℝ) A 0).const_mul H
  have hB := (hasDerivAt_exp_smul_const (𝕂 := ℝ) B 0).mul_const H
  have heq : (fun t : ℝ => H * exp (t • A)) = fun t : ℝ => exp (t • B) * H := funext h
  rw [heq] at hA
  have := hA.unique hB
  simpa using this

/-- П. 3: оператор, подібний до одиничного, сам одиничний; отже, `E` і жорданова клітка не еквівалентні. -/
theorem identity_alone {G : Type*} [Group G] (h : G) : h * 1 * h⁻¹ = 1 := by
  rw [mul_one, mul_inv_cancel]

/-- П. 2, задача 3: відношення «є бієкція, що переводить потік у потік» симетричне. -/
theorem equivalence_symm {X Y : Type*} (h : X ≃ Y) {f : X → X} {g : Y → Y}
    (H : Function.Semiconj h f g) : Function.Semiconj h.symm g f :=
  fun y => by
    apply h.injective
    rw [h.apply_symm_apply, H.eq, h.apply_symm_apply]

/-- П. 2, задача 3: транзитивність. -/
theorem equivalence_trans {X Y Z : Type*} {h : X → Y} {k : Y → Z} {f : X → X} {g : Y → Y} {r : Z → Z}
    (H : Function.Semiconj h f g) (K : Function.Semiconj k g r) : Function.Semiconj (k ∘ h) f r :=
  K.comp_left H

/-- П. 2, задача 2: `x ↦ cx`, `c ≠ 0`, не переводить потік `e^t x` у потік `e^{2t} x`. -/
theorem not_linearly_equivalent {c : ℝ} (h : ∀ t : ℝ, c * Real.exp t = Real.exp (2 * t) * c) :
    c = 0 := by
  have h1 := h (Real.log 2)
  rw [two_mul, Real.exp_add, Real.exp_log two_pos] at h1
  linarith

/-- Задача 1: для власних чисел `a ± iω`, `−2a` дискримінант — повний квадрат, помножений на `ω²`. -/
theorem vortex_identity (a w : ℝ) :
    (w ^ 2 - 3 * a ^ 2) ^ 3 + 27 / 4 * (2 * a * (a ^ 2 + w ^ 2)) ^ 2 =
      w ^ 2 * (9 * a ^ 2 + w ^ 2) ^ 2 := by ring

/-- Задача 2: рівень води `max(T − t, 0)` меншає так само, як його описує один момент `T`. -/
theorem bucket_conjugacy (T t s : ℝ) (hs : 0 ≤ s) :
    max (max (T - t) 0 - s) 0 = max (T - (t + s)) 0 := by
  rcases le_total (T - t) 0 with h | h
  · rw [max_eq_right h, max_eq_right (by linarith), max_eq_right (by linarith)]
  · rw [max_eq_left h]
    congr 1
    ring

/-- Задача 4: заміна прихованих координат не міняє виходів `c Aᵏ b`. -/
theorem hidden_change {R : Type*} [Ring R] (T : Rˣ) (A : R) (k : ℕ) :
    (↑T * A * ↑T⁻¹ : R) ^ k = ↑T * A ^ k * ↑T⁻¹ := by
  exact (Units.conj_pow T A k)

end Atlas.De0321
