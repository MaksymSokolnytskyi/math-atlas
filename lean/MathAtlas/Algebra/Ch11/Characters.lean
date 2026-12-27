import Mathlib

/-!
# al.11.04 Лінійні представлення скінченних груп (Вінберг, §11.4, с. 504–516)

* теорема 1 (Машке); таблиця характерів `S₄`: ортогональність рядків, розклади прикладів 7, 10, 11;
* задачі: метан, d-рівні, ортоводень.
-/

namespace Atlas.Al1104

/-- Теорема 1: групова алгебра напівпроста, якщо порядок групи не ділиться на характеристику. -/
theorem maschke (K G : Type*) [Field K] [Group G] [Fintype G] [NeZero (Nat.card G : K)] :
    IsSemisimpleRing (MonoidAlgebra K G) :=
  inferInstance

/-- Розміри класів `S₄`: `e`, `(12)`, `(12)(34)`, `(123)`, `(1234)`. -/
def size : Fin 5 → ℤ := ![1, 6, 3, 8, 6]

/-- Таблиця характерів `S₄` (приклад 6): `χ₁, χ₁′, χ₂, χ₃, χ₃′`. -/
def chi : Fin 5 → Fin 5 → ℤ :=
  ![![1, 1, 1, 1, 1], ![1, -1, 1, 1, -1], ![2, 0, 2, -1, 0], ![3, -1, -1, 0, 1], ![3, 1, -1, 0, -1]]

/-- `24·(φ | ψ)`. -/
def pair (f g : Fin 5 → ℤ) : ℤ := ∑ c, size c * f c * g c

/-- Теорема 3 для `S₄`. -/
theorem orthogonality : ∀ i j, pair (chi i) (chi j) = if i = j then 24 else 0 := by decide

/-- Приклад 7: функції на гранях куба. -/
theorem faces : (fun i => pair ![6, 0, 2, 0, 2] (chi i)) = ![24, 0, 24, 24, 0] := by decide

/-- (36): квадрат `R₃`. -/
theorem square : (fun i => pair (fun c => chi 3 c * chi 3 c) (chi i)) = ![24, 0, 24, 24, 24] := by
  decide

/-- (39): симетричний квадрат `R₃` — три пружні сталі солі. -/
theorem salt : (fun i => pair ![6, 2, 2, 0, 0] (chi i)) = ![24, 0, 24, 0, 24] := by decide

/-- Задача 1: зміщення п'яти атомів метану. -/
theorem methane : (fun i => pair ![15, 3, -1, 0, -1] (chi i)) = ![24, 0, 24, 24, 72] := by decide

/-- Задача 2: п'ять d-функцій. -/
theorem d_shell : (fun i => pair ![5, 1, 1, -1, -1] (chi i)) = ![0, 0, 24, 0, 24] := by decide

/-- Задача 3: частка ортоводню задовольняє `ẋ = −k x²`. -/
theorem conversion {a k t : ℝ} (h : 1 + a * k * t ≠ 0) :
    HasDerivAt (fun s => a / (1 + a * k * s)) (-k * (a / (1 + a * k * t)) ^ 2) t := by
  have d : HasDerivAt (fun s => 1 + a * k * s) (a * k) t := by
    simpa using ((hasDerivAt_id t).const_mul (a * k)).const_add 1
  have e := (hasDerivAt_const t a).div d h
  convert e using 1
  field_simp
  ring

end Atlas.Al1104
