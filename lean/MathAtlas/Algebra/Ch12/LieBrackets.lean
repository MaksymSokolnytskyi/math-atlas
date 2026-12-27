import Mathlib

/-!
# al.12.03 Дотична алгебра Лі і приєднане представлення (Вінберг, гл. 12 §3)

* комутатор: тотожність Якобі, замкненість матриць без сліду і кососиметричних;
* векторний добуток як комутатор; приєднане представлення; `det X` для SU₂;
* задача 4: комутатор двох розгонів — поворот.
-/

namespace Atlas.Al1203

open Matrix

variable {n : Type*} [Fintype n] [DecidableEq n]

/-- (18): тотожність Якобі для матриць. -/
theorem jacobi (A B C : Matrix n n ℝ) :
    ((A * B - B * A) * C - C * (A * B - B * A)) + ((B * C - C * B) * A - A * (B * C - C * B)) +
      ((C * A - A * C) * B - B * (C * A - A * C)) = 0 := by
  noncomm_ring

omit [DecidableEq n] in
/-- Приклад 1: слід комутатора дорівнює нулю. -/
theorem trace_bracket (A B : Matrix n n ℝ) : (A * B - B * A).trace = 0 := by
  rw [trace_sub, trace_mul_comm, sub_self]

omit [DecidableEq n] in
/-- Приклад 2: комутатор кососиметричних матриць кососиметричний. -/
theorem skew_bracket (A B : Matrix n n ℝ) (hA : Aᵀ = -A) (hB : Bᵀ = -B) :
    (A * B - B * A)ᵀ = -(A * B - B * A) := by
  rw [transpose_sub, transpose_mul, transpose_mul, hA, hB]
  noncomm_ring

/-- Кососиметрична матриця вектора. -/
def hat (a b c : ℝ) : Matrix (Fin 3) (Fin 3) ℝ := !![0, -c, b; c, 0, -a; -b, a, 0]

/-- Приклад 3: комутатор відповідає векторному добутку. -/
theorem cross_bracket (a b c x y z : ℝ) :
    hat a b c * hat x y z - hat x y z * hat a b c =
      hat (b * z - c * y) (c * x - a * z) (a * y - b * x) := by
  ext i j
  fin_cases i <;> fin_cases j <;> simp [hat] <;> ring

/-- `Ad(xy) = Ad(x) Ad(y)`. -/
theorem adjoint_mul (g h : (Matrix n n ℝ)ˣ) (X : Matrix n n ℝ) :
    (g * h).val * X * (g * h)⁻¹.val = g.val * (h.val * X * h⁻¹.val) * g⁻¹.val := by
  simp [mul_assoc]

/-- (21): визначник на `T(SU₂)` — сума квадратів. -/
theorem su2_det (x y z : ℂ) :
    (!![Complex.I * x, y + Complex.I * z; -y + Complex.I * z, -(Complex.I * x)]
      : Matrix (Fin 2) (Fin 2) ℂ).det = x ^ 2 + y ^ 2 + z ^ 2 := by
  rw [det_fin_two_of]
  linear_combination (-(x ^ 2) - z ^ 2) * Complex.I_sq

/-- Задача 4: комутатор розгонів уздовж `x` і `y` — поворот (з мінусом). -/
theorem boosts : (!![0, 1, 0; 1, 0, 0; 0, 0, 0] * !![0, 0, 1; 0, 0, 0; 1, 0, 0]
      - !![0, 0, 1; 0, 0, 0; 1, 0, 0] * !![0, 1, 0; 1, 0, 0; 0, 0, 0]
      : Matrix (Fin 3) (Fin 3) ℤ) = -!![0, 0, 0; 0, 0, -1; 0, 1, 0] := by
  decide

end Atlas.Al1203
