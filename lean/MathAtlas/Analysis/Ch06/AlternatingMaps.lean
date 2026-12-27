import Mathlib

/-!
# an.06.01 Мультилінійні альтернуючі відображення (Шварц, т. 2, гл. VI §1, с. 78–97)

* теорема 1: сигнатура мультиплікативна (`sign_mul`), на транспозиціях `−1` (`sign_swap`);
* теорема 3: альтернуюче ⇒ антисиметричне (`antisymmetric`);
* наслідок 2: `N`-форма — кратне визначника (`top_form`);
* наслідок 1: на залежних векторах форма нульова (`vanishes_on_dependent`);
* задача 1: тотожність Біне — Коші в `ℝ³` (`binet_cauchy`);
* задача 2: `E·B` і `|B|² − |E|²` не залежать від спостерігача (`dot_invariant`, `norm_invariant`);
* задача 3: рівність `C_P − C_V` (`heat_capacities`).
-/

namespace Atlas.An0601

theorem sign_mul {n : ℕ} (σ τ : Equiv.Perm (Fin n)) :
    Equiv.Perm.sign (σ * τ) = Equiv.Perm.sign σ * Equiv.Perm.sign τ :=
  Equiv.Perm.sign_mul σ τ

theorem sign_swap {n : ℕ} {i j : Fin n} (h : i ≠ j) :
    Equiv.Perm.sign (Equiv.swap i j) = -1 :=
  Equiv.Perm.sign_swap h

variable {K E F ι : Type*} [Field K] [AddCommGroup E] [Module K E] [AddCommGroup F] [Module K F]

/-- (VI, 1; 10). -/
theorem antisymmetric [Fintype ι] [DecidableEq ι] (u : E [⋀^ι]→ₗ[K] F) (x : ι → E)
    (σ : Equiv.Perm ι) : u (x ∘ σ) = Equiv.Perm.sign σ • u x :=
  u.map_perm x σ

/-- Наслідок 2 теореми 5. -/
theorem top_form [Fintype ι] [DecidableEq ι] (e : Module.Basis ι K E) (u : E [⋀^ι]→ₗ[K] K) :
    u = u e • e.det :=
  u.eq_smul_basis_det e

/-- Наслідок 1 теореми 5: форма нульова на лінійно залежних векторах. -/
theorem vanishes_on_dependent (u : E [⋀^ι]→ₗ[K] F) (x : ι → E)
    (h : ¬ LinearIndependent K x) : u x = 0 :=
  u.map_linearDependent x h

/-- Задача 1: `(a × b)·(c × d) = (a·c)(b·d) − (a·d)(b·c)`. -/
theorem binet_cauchy (a1 a2 a3 b1 b2 b3 c1 c2 c3 d1 d2 d3 : ℝ) :
    (a2 * b3 - a3 * b2) * (c2 * d3 - c3 * d2) + (a3 * b1 - a1 * b3) * (c3 * d1 - c1 * d3) +
        (a1 * b2 - a2 * b1) * (c1 * d2 - c2 * d1) =
      (a1 * c1 + a2 * c2 + a3 * c3) * (b1 * d1 + b2 * d2 + b3 * d3) -
        (a1 * d1 + a2 * d2 + a3 * d3) * (b1 * c1 + b2 * c2 + b3 * c3) := by
  ring

/-- Задача 2: `E·B` інваріантне; рух уздовж першої осі, `g = 1/√(1 − v²)`. -/
theorem dot_invariant {g v : ℝ} (h : g ^ 2 * (1 - v ^ 2) = 1) (e1 e2 e3 b1 b2 b3 : ℝ) :
    e1 * b1 + g * (e2 - v * b3) * (g * (b2 + v * e3)) + g * (e3 + v * b2) * (g * (b3 - v * e2)) =
      e1 * b1 + e2 * b2 + e3 * b3 := by
  linear_combination (e2 * b2 + e3 * b3) * h

/-- Задача 2: `|B|² − |E|²` інваріантне. -/
theorem norm_invariant {g v : ℝ} (h : g ^ 2 * (1 - v ^ 2) = 1) (e1 e2 e3 b1 b2 b3 : ℝ) :
    b1 ^ 2 + (g * (b2 + v * e3)) ^ 2 + (g * (b3 - v * e2)) ^ 2 -
        (e1 ^ 2 + (g * (e2 - v * b3)) ^ 2 + (g * (e3 + v * b2)) ^ 2) =
      b1 ^ 2 + b2 ^ 2 + b3 ^ 2 - (e1 ^ 2 + e2 ^ 2 + e3 ^ 2) := by
  linear_combination (b2 ^ 2 + b3 ^ 2 - e2 ^ 2 - e3 ^ 2) * h

/-- Задача 3 у координатах `(dT, dV)`: `dS = a dT + b dV`, `dP = b dT + c dV` (Максвелл: той самий `b`).
Тут `(∂S/∂T)_P = a + b·(−b/c)`, `(∂V/∂T)_P = −b/c`. -/
theorem heat_capacities {T a b c : ℝ} (hc : c ≠ 0) :
    T * ((a * c - b * b) / c) - T * a = T * b * (-b / c) := by
  field_simp
  ring

end Atlas.An0601
