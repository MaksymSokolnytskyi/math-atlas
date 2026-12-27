import Mathlib

/-!
# al.11.05 Інваріанти (Вінберг, §11.5, с. 516–523)

* приклади 1, 4 і 5: характеристичний многочлен, симетричні многочлени, група `{±E}`;
* задачі: точка переходу рідкого кристала, код Ґолея, дві фігури з однаковими відстанями.
-/

namespace Atlas.Al1105

/-- Приклад 1: характеристичний многочлен — інваріант спряження. -/
theorem charpoly_invariant {K : Type*} [Field K] {n : ℕ} (A : (Matrix (Fin n) (Fin n) K)ˣ)
    (X : Matrix (Fin n) (Fin n) K) :
    (A.val * X * (A.val)⁻¹).charpoly = X.charpoly :=
  Matrix.charpoly_units_conj A X

/-- Приклад 4: симетричні многочлени — це многочлени від елементарних. -/
theorem symmetric_generated (K : Type*) [Field K] (n : ℕ) :
    Function.Bijective (MvPolynomial.esymmAlgHom (Fin n) K n) :=
  (MvPolynomial.esymmAlgEquiv (Fin n) K (Fintype.card_fin n)).bijective

/-- Приклад 5: співвідношення між `x²`, `y²`, `xy` для групи `{±E}`. -/
theorem cone (x y : ℝ) : (x * x) * (y * y) = (x * y) * (x * y) := by ring

/-- Задача 1: у точці переходу `a = 2b²/(9c)` енергія — повний квадрат. -/
theorem nematic {b c s : ℝ} (hc : c ≠ 0) :
    2 * b ^ 2 / (9 * c) * s ^ 2 / 2 - b * s ^ 3 / 3 + c * s ^ 4 / 4 =
      c / 4 * s ^ 2 * (s - 2 * b / (3 * c)) ^ 2 := by
  field_simp
  ring

/-- Задача 3: коефіцієнти `f₈³ − 42 f₂₄` при `y⁴`, `y⁸`, `y¹²`. -/
theorem golay : 3 * 14 - 42 * 1 = (0 : ℤ) ∧ 3 * 1 + 3 * 14 ^ 2 - 42 * (-4) = (759 : ℤ) ∧
    14 ^ 3 + 6 * 14 - 42 * 6 = (2576 : ℤ) := by norm_num

/-- Чотири точки першої фігури. -/
def first : Fin 4 → ℤ × ℤ := ![(0, 0), (0, 1), (0, 2), (1, 3)]

/-- Чотири точки другої фігури. -/
def second : Fin 4 → ℤ × ℤ := ![(0, 0), (0, 1), (1, 1), (1, 3)]

/-- Квадрат відстані. -/
def gap (p : Fin 4 → ℤ × ℤ) (i j : Fin 4) : ℤ :=
  ((p i).1 - (p j).1) ^ 2 + ((p i).2 - (p j).2) ^ 2

/-- Шість пар різних точок. -/
def pairs : List (Fin 4 × Fin 4) := [(0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3)]

/-- Задача 4: набори відстаней збігаються. -/
theorem same_distances :
    (pairs.map fun e => gap first e.1 e.2).Perm (pairs.map fun e => gap second e.1 e.2) := by
  decide

/-- Задача 4: жодне перенумерування не суміщає матриці відстаней. -/
theorem not_congruent :
    ¬ ∃ σ : Equiv.Perm (Fin 4), ∀ i j, gap second (σ i) (σ j) = gap first i j := by
  decide

end Atlas.Al1105
