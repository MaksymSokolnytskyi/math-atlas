import Mathlib

/-!
# al.12.04 Лінійні представлення груп Лі (Вінберг, гл. 12 §4)

* співвідношення (24); леми 1 і 3; приклад 1 (норма кватерніона);
* задача 1: `1 + 3 + ⋯ + (2k + 1) = (k + 1)²`.
-/

namespace Atlas.Al1204

/-- (24): комутатори базису `sl₂`. -/
theorem relations :
    (!![1, 0; 0, -1] * !![0, 1; 0, 0] - !![0, 1; 0, 0] * !![1, 0; 0, -1]
        : Matrix (Fin 2) (Fin 2) ℤ) = 2 • !![0, 1; 0, 0] ∧
      (!![0, 1; 0, 0] * !![0, 0; 1, 0] - !![0, 0; 1, 0] * !![0, 1; 0, 0]
        : Matrix (Fin 2) (Fin 2) ℤ) = !![1, 0; 0, -1] := by
  decide

/-- Лема 1: `ℰ₊` збільшує вагу на `2`. -/
theorem raise {V : Type*} [AddCommGroup V] [Module ℂ V] (H E : V →ₗ[ℂ] V)
    (h : ∀ v, H (E v) = E (H v) + (2 : ℂ) • E v) {v : V} {w : ℂ} (hv : H v = w • v) :
    H (E v) = (w + 2) • E v := by
  rw [h, hv, map_smul, add_smul]

/-- Лема 3: `cₖ = k(λ − k + 1)` задовольняє рекурсію `cₖ₊₁ = cₖ + λ − 2k`. -/
theorem recursion (w k : ℝ) : (k + 1) * (w - (k + 1) + 1) = k * (w - k + 1) + (w - 2 * k) := by
  ring

/-- Скінченновимірність: `cₙ₊₁ = 0` означає, що старша вага дорівнює `n`. -/
theorem top_weight (w : ℝ) (n : ℕ) (h : ((n : ℝ) + 1) * (w - n) = 0) : w = n := by
  have h1 : (n : ℝ) + 1 ≠ 0 := by positivity
  have h2 := (mul_eq_zero.mp h).resolve_left h1
  linarith

/-- Приклад 1: `x ↦ p x q` з одиничними `p`, `q` зберігає норму кватерніона. -/
theorem quaternion_norm (p q x : Quaternion ℝ) (hp : Quaternion.normSq p = 1)
    (hq : Quaternion.normSq q = 1) : Quaternion.normSq (p * x * q) = Quaternion.normSq x := by
  rw [map_mul, map_mul, hp, hq, one_mul, mul_one]

/-- Задача 1: моменти `l = 0, …, k` дають рівно `(k + 1)²` станів. -/
theorem shell (k : ℕ) : ∑ l ∈ Finset.range (k + 1), (2 * l + 1) = (k + 1) ^ 2 := by
  induction k with
  | zero => rfl
  | succ k ih => rw [Finset.sum_range_succ, ih]; ring

end Atlas.Al1204
