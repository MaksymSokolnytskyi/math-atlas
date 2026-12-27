import Mathlib

/-!
# al.11.06 Алгебри з діленням (Вінберг, §11.6, с. 523–536)

* норма узагальнених кватерніонів, матриці `D(1, 1)`, теорема Веддерберна (mathlib);
* задачі: код Аламуті, відстань між рівнями, зерна металу, матриця зоряного датчика.
-/

namespace Atlas.Al1106

/-- Норма в `D(a, b)` мультиплікативна (тотожність чотирьох квадратів при `a = b = −1`). -/
theorem norm_mul (a b x y z u x' y' z' u' : ℚ) :
    (x ^ 2 - a * y ^ 2 - b * z ^ 2 + a * b * u ^ 2) *
      (x' ^ 2 - a * y' ^ 2 - b * z' ^ 2 + a * b * u' ^ 2) =
    (x * x' + a * y * y' + b * z * z' - a * b * u * u') ^ 2
      - a * (x * y' + y * x' - b * z * u' + b * u * z') ^ 2
      - b * (x * z' + z * x' + a * y * u' - a * u * y') ^ 2
      + a * b * (x * u' + u * x' + y * z' - z * y') ^ 2 := by ring

/-- `D(1, 1) ≅ L₂(K)`: матриці `i`, `j`, `k` задовольняють потрібні співвідношення. -/
theorem split_relations :
    (!![1, 0; 0, -1] * !![1, 0; 0, -1] : Matrix (Fin 2) (Fin 2) ℚ) = 1 ∧
      (!![0, 1; 1, 0] * !![0, 1; 1, 0] : Matrix (Fin 2) (Fin 2) ℚ) = 1 ∧
      (!![1, 0; 0, -1] * !![0, 1; 1, 0] : Matrix (Fin 2) (Fin 2) ℚ) =
        -(!![0, 1; 1, 0] * !![1, 0; 0, -1]) := by
  refine ⟨?_, ?_, ?_⟩ <;> ext i j <;> fin_cases i <;> fin_cases j <;>
    simp [Matrix.mul_apply, Fin.sum_univ_two]

/-- Теорема 5 (Веддерберн): скінченне тіло комутативне. -/
theorem wedderburn (D : Type*) [DivisionRing D] [Finite D] (x y : D) : x * y = y * x :=
  (littleWedderburn D).mul_comm x y

/-- Алгебра з діленням без дільників нуля: корені `x² = 1` у тілі — лише `±1` (крок теореми 4). -/
theorem square_one {D : Type*} [DivisionRing D] {j : D} (h : j * j = 1) : j = 1 ∨ j = -1 :=
  mul_self_eq_one_iff.mp h

/-- Задача 1: визначник матриці Аламуті — сума квадратів модулів. -/
theorem alamouti (s t : ℂ) :
    s * (starRingEnd ℂ) s - t * (-(starRingEnd ℂ) t) =
      ((Complex.normSq s + Complex.normSq t : ℝ) : ℂ) := by
  push_cast
  rw [← Complex.mul_conj, ← Complex.mul_conj]
  ring

/-- Задача 2: рівні матриці `[[a, q], [q̄, b]]` збігаються, лише коли `a = b` і `q = 0`. -/
theorem level_gap {a b n : ℝ} (hn : 0 ≤ n) (h : (a - b) ^ 2 + 4 * n = 0) : a = b ∧ n = 0 := by
  have h1 : (a - b) ^ 2 = 0 := by nlinarith [sq_nonneg (a - b)]
  have h2 : a - b = 0 := by simpa using h1
  exact ⟨by linarith, by nlinarith⟩

/-- Задача 3: поворот із кватерніоном `m + nk` має раціональні синус і косинус. -/
theorem rational_turn {m n : ℚ} (h : m ^ 2 + n ^ 2 ≠ 0) :
    ((m ^ 2 - n ^ 2) / (m ^ 2 + n ^ 2)) ^ 2 + (2 * m * n / (m ^ 2 + n ^ 2)) ^ 2 = 1 := by
  field_simp
  ring

/-- Задача 4: ліве й праве множення в асоціативній алгебрі комутують. -/
theorem left_right {R : Type*} [Semigroup R] (a b q : R) : b * (q * a) = b * q * a :=
  (mul_assoc b q a).symm

end Atlas.Al1106
