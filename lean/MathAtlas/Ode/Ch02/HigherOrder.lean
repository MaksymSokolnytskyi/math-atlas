import Mathlib

/-!
# de.02.08 Рівняння вищих порядків (Арнольд, §8, с. 107–120)

* різницеве рівняння другого порядку; вплив малого опору на падіння;
* рух відносно станції: рівняння у варіаціях, поштовх угору й поштовх уперед;
* рівняння Клеро, дотична лежить під параболою; нерівність Юнга для перетворення Лежандра;
* задача: похибка інерціальної навігації.
-/

namespace Atlas.De0208

open Real

/-- П. 1: `Δ²φ(t) = φ(t+2) − 2φ(t+1) + φ(t)`. -/
theorem second_difference (φ : ℕ → ℤ) (k : ℕ) :
    (φ (k + 2) - φ (k + 1)) - (φ (k + 1) - φ k) = φ (k + 2) - 2 * φ (k + 1) + φ k := by ring

/-- П. 2, задача 4: `Δ³φ = 0`, `φ(0) = Δφ(0) = 0`, `Δ²φ(0) = 2` ⇒ `φ(k) = k² − k`. -/
theorem third_difference {φ : ℕ → ℤ} (h : ∀ k, φ (k + 3) = 3 * φ (k + 2) - 3 * φ (k + 1) + φ k)
    (h0 : φ 0 = 0) (h1 : φ 1 = 0) (h2 : φ 2 = 2) (k : ℕ) : φ k = k ^ 2 - k := by
  have key : ∀ k : ℕ, φ k = (k : ℤ) ^ 2 - k ∧ φ (k + 1) = ((k : ℤ) + 1) ^ 2 - (k + 1) ∧
      φ (k + 2) = ((k : ℤ) + 2) ^ 2 - (k + 2) := by
    intro k
    induction k with
    | zero => simp [h0, h1, h2]
    | succ n ih =>
      obtain ⟨a, b, c⟩ := ih
      refine ⟨by push_cast; exact b, by push_cast; rw [c]; ring, ?_⟩
      have e := h n
      rw [a, b, c] at e
      rw [show n + 1 + 2 = n + 3 by ring, e]
      push_cast
      ring
  exact (key k).1

/-- П. 4, задача 2, поштовх `r₁(0)˙ = −v`: `r₁ = −v sin t`, `φ₁ = 2v(1 − cos t)`; тут `φ̇₁ = 2v sin t`,
`ṙ₁ = −v cos t`, і виконано `r̈₁ = 3r₁ + 2φ̇₁`, `φ̈₁ = −2ṙ₁`. -/
theorem radial_push (v t : ℝ) :
    HasDerivAt (fun s => 2 * v * (1 - cos s)) (2 * v * sin t) t ∧
    HasDerivAt (fun s => -v * sin s) (-v * cos t) t ∧
    HasDerivAt (fun s => -v * cos s) (3 * (-v * sin t) + 2 * (2 * v * sin t)) t ∧
    HasDerivAt (fun s => 2 * v * sin s) (-2 * (-v * cos t)) t := by
  refine ⟨?_, ?_, ?_, ?_⟩
  · exact (((hasDerivAt_cos t).const_sub 1).const_mul (2 * v)).congr_deriv (by ring)
  · exact ((hasDerivAt_sin t).const_mul (-v)).congr_deriv (by ring)
  · exact ((hasDerivAt_cos t).const_mul (-v)).congr_deriv (by ring)
  · exact ((hasDerivAt_sin t).const_mul (2 * v)).congr_deriv (by ring)

/-- Задача 1, поштовх уперед: `r₁ = 2v(1 − cos t)`, `φ₁ = v(4 sin t − 3t)`. -/
theorem along_push (v t : ℝ) :
    HasDerivAt (fun s => v * (4 * sin s - 3 * s)) (v * (4 * cos t - 3)) t ∧
    HasDerivAt (fun s => 2 * v * sin s)
      (3 * (2 * v * (1 - cos t)) + 2 * (v * (4 * cos t - 3))) t ∧
    HasDerivAt (fun s => v * (4 * cos s - 3)) (-2 * (2 * v * sin t)) t := by
  refine ⟨?_, ?_, ?_⟩
  · exact ((((hasDerivAt_sin t).const_mul 4).sub ((hasDerivAt_id' t).const_mul 3)).const_mul
      v).congr_deriv (by ring)
  · exact ((hasDerivAt_sin t).const_mul (2 * v)).congr_deriv (by ring)
  · exact ((((hasDerivAt_cos t).const_mul 4).sub_const 3).const_mul v).congr_deriv (by ring)

/-- Задача 1: за один виток апарат зсувається на `−6πv`. -/
theorem drift (v : ℝ) : v * (4 * sin (2 * π) - 3 * (2 * π)) = -6 * π * v := by
  rw [sin_two_pi]; ring

/-- П. 5: пряма `x = Ct − C²/2` лежить під параболою `x = t²/2` і торкається її при `t = C`. -/
theorem clairaut_tangent (C t : ℝ) : t ^ 2 / 2 - (C * t - C ^ 2 / 2) = (t - C) ^ 2 / 2 := by ring

/-- П. 5: парабола `x = t²/2` — теж розв'язок рівняння Клеро `x = tẋ − ẋ²/2`. -/
theorem clairaut_envelope (t : ℝ) : HasDerivAt (fun s : ℝ => s ^ 2 / 2) t t ∧
    t ^ 2 / 2 = t * t - t ^ 2 / 2 := by
  refine ⟨?_, by ring⟩
  exact ((hasDerivAt_pow 2 t).div_const 2).congr_deriv (by push_cast; ring)

/-- П. 5, задача 4: нерівність Юнга `pt ≤ |p|^α/α + |t|^β/β`. -/
theorem young (p t : ℝ) {a b : ℝ} (h : a.HolderConjugate b) : p * t ≤ |p| ^ a / a + |t| ^ b / b :=
  Real.young_inequality p t h

/-- Задача 3: `e = (b/ω²)(1 − cos ωt)` задовольняє `ë = b − ω²e`; тут `ė = (b/ω) sin ωt`. -/
theorem navigation_error {b ω t : ℝ} (hω : ω ≠ 0) :
    HasDerivAt (fun s => b / ω ^ 2 * (1 - cos (ω * s))) (b / ω * sin (ω * t)) t ∧
    HasDerivAt (fun s => b / ω * sin (ω * s)) (b - ω ^ 2 * (b / ω ^ 2 * (1 - cos (ω * t)))) t := by
  have h : HasDerivAt (fun s => ω * s) ω t := by simpa using (hasDerivAt_id' t).const_mul ω
  constructor
  · refine ((h.cos.const_sub 1).const_mul (b / ω ^ 2)).congr_deriv ?_
    field_simp
  · refine (h.sin.const_mul (b / ω)).congr_deriv ?_
    field_simp
    ring

end Atlas.De0208
