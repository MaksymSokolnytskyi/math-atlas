import Mathlib

/-!
# Вінберг, гл. 6 §5 — функції від лінійного оператора

* мінімальний многочлен ділить кожен анулюючий (`annihilating_dvd`);
* наслідок 3 — теорема Гамільтона — Келі (`cayley_hamilton`), її форма для 2 × 2
  (`cayley_hamilton_two`);
* пропозиція 5: `‖𝒜ℬ‖ ≤ ‖𝒜‖‖ℬ‖` (`prop5`); норма оператора не менша за модуль власного значення
  (`norm_ge_eigenvalue`);
* пропозиція 3: абсолютно збіжний ряд збігається (`prop3`);
* теорема 4: `e^{𝒜+ℬ} = e^𝒜 e^ℬ` для комутуючих (`thm4`); однопараметрична група (`group_law`,
  `group_inv`);
* теорема 5: `𝒢′(t) = 𝒢(t)𝒜` (`thm5`).
-/

open Polynomial

namespace Atlas.Al0605

variable {K : Type*} [Field K]

/-- Анулюючий многочлен ділиться на мінімальний (с. 266). -/
theorem annihilating_dvd {n : Type*} [Fintype n] [DecidableEq n] (A : Matrix n n K) {p : K[X]}
    (hp : aeval A p = 0) : minpoly K A ∣ p :=
  minpoly.dvd K A hp

/-- Наслідок 3 (Гамільтон — Келі): `f_A(A) = 0`. -/
theorem cayley_hamilton {n : Type*} [Fintype n] [DecidableEq n] (A : Matrix n n K) :
    aeval A A.charpoly = 0 :=
  Matrix.aeval_self_charpoly A

/-- Гамільтон — Келі для 2 × 2: `A² − (tr A)A + (det A)E = 0`. -/
theorem cayley_hamilton_two (A : Matrix (Fin 2) (Fin 2) K) :
    A * A - A.trace • A + A.det • (1 : Matrix (Fin 2) (Fin 2) K) = 0 := by
  ext i j
  fin_cases i <;> fin_cases j <;>
    simp [Matrix.mul_apply, Fin.sum_univ_two, Matrix.trace_fin_two, Matrix.det_fin_two] <;> ring

/-- Мінімальний многочлен ділить характеристичний. -/
theorem minpoly_dvd_charpoly {n : Type*} [Fintype n] [DecidableEq n] (A : Matrix n n K) :
    minpoly K A ∣ A.charpoly :=
  annihilating_dvd A (cayley_hamilton A)

variable {E : Type*} [NormedAddCommGroup E] [NormedSpace ℝ E]

/-- Пропозиція 5: норма оператора субмультиплікативна. -/
theorem prop5 (A B : E →L[ℝ] E) : ‖A.comp B‖ ≤ ‖A‖ * ‖B‖ :=
  ContinuousLinearMap.opNorm_comp_le A B

/-- Норма оператора не менша за модуль будь-якого власного значення (с. 272). -/
theorem norm_ge_eigenvalue (A : E →L[ℝ] E) {x : E} (hx : x ≠ 0) {c : ℝ} (h : A x = c • x) :
    |c| ≤ ‖A‖ := by
  have h1 : ‖A x‖ ≤ ‖A‖ * ‖x‖ := A.le_opNorm x
  rw [h, norm_smul, Real.norm_eq_abs] at h1
  exact le_of_mul_le_mul_right h1 (norm_pos_iff.2 hx)

omit [NormedSpace ℝ E] in
/-- Пропозиція 3: абсолютно збіжний ряд у повному просторі збігається. -/
theorem prop3 [CompleteSpace E] {x : ℕ → E} (h : Summable fun m => ‖x m‖) : Summable x :=
  h.of_norm

variable {𝔸 : Type*} [NormedRing 𝔸] [NormedAlgebra ℝ 𝔸] [NormedAlgebra ℚ 𝔸] [CompleteSpace 𝔸]

omit [NormedAlgebra ℝ 𝔸] in
/-- Теорема 4: `e^{𝒜+ℬ} = e^𝒜 e^ℬ`, якщо `𝒜ℬ = ℬ𝒜`. -/
theorem thm4 {A B : 𝔸} (h : Commute A B) :
    NormedSpace.exp (A + B) = NormedSpace.exp A * NormedSpace.exp B :=
  NormedSpace.exp_add_of_commute h

/-- Однопараметрична група: `𝒢(t + s) = 𝒢(t)𝒢(s)`. -/
theorem group_law (A : 𝔸) (t s : ℝ) :
    NormedSpace.exp ((t + s) • A) = NormedSpace.exp (t • A) * NormedSpace.exp (s • A) := by
  rw [add_smul]
  exact thm4 ((Commute.refl A).smul_left t |>.smul_right s)

/-- `𝒢(−t) = 𝒢(t)⁻¹`: `𝒢(t)𝒢(−t) = ℰ`. -/
theorem group_inv (A : 𝔸) (t : ℝ) :
    NormedSpace.exp (t • A) * NormedSpace.exp ((-t) • A) = 1 := by
  rw [← group_law, add_neg_cancel, zero_smul, NormedSpace.exp_zero]

omit [NormedAlgebra ℚ 𝔸] in
/-- Теорема 5: `𝒢′(t) = 𝒢(t)𝒜`. -/
theorem thm5 (A : 𝔸) (t : ℝ) :
    HasDerivAt (fun u : ℝ => NormedSpace.exp (u • A)) (NormedSpace.exp (t • A) * A) t :=
  hasDerivAt_exp_smul_const A t

end Atlas.Al0605
