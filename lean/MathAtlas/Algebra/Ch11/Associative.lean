import Mathlib

/-!
# al.11.03 Скінченновимірні асоціативні алгебри (Вінберг, §11.3, с. 496–504)

* слід нільпотентного оператора (крок теореми 2);
* теореми 3–4: напівпроста алгебра над алгебраїчно замкненим полем — сума матричних;
* задачі: квадрат матриці Дірака, рівноваги зв'язаних осциляторів, подвоєння.
-/

namespace Atlas.Al1103

/-- Крок теореми 2: у нільпотентного оператора нульовий слід. -/
theorem trace_nilpotent {K : Type*} [Field K] {n : ℕ} {M : Matrix (Fin n) (Fin n) K}
    (h : IsNilpotent M) : M.trace = 0 :=
  (Matrix.isNilpotent_trace_of_isNilpotent h).eq_zero

/-- Теорема 4: проста алгебра над алгебраїчно замкненим полем — матрична. -/
theorem simple_algebra (F R : Type*) [Field F] [IsAlgClosed F] [Ring R] [Algebra F R]
    [IsSimpleRing R] [FiniteDimensional F R] :
    ∃ (n : ℕ) (_ : NeZero n), Nonempty (R ≃ₐ[F] Matrix (Fin n) (Fin n) F) :=
  IsSimpleRing.exists_algEquiv_matrix_of_isAlgClosed F R

/-- (17): напівпроста алгебра — пряма сума матричних. -/
theorem semisimple_algebra (F R : Type*) [Field F] [IsAlgClosed F] [Ring R] [Algebra F R]
    [IsSemisimpleRing R] [FiniteDimensional F R] :
    ∃ (n : ℕ) (d : Fin n → ℕ), (∀ i, NeZero (d i)) ∧
      Nonempty (R ≃ₐ[F] Π i, Matrix (Fin (d i)) (Fin (d i)) F) :=
  IsSemisimpleRing.exists_algEquiv_pi_matrix_of_isAlgClosed F R

/-- Задача 1: антикомутовні матриці з квадратом 1 дають `E² = p² + m²`. -/
theorem dirac_square {A : Type*} [Ring A] [Algebra ℝ A] (a b : A) (p m : ℝ) (ha : a * a = 1)
    (hb : b * b = 1) (hab : a * b + b * a = 0) :
    (p • a + m • b) * (p • a + m • b) = (p ^ 2 + m ^ 2) • (1 : A) := by
  have h : (p • a + m • b) * (p • a + m • b) =
      (p * p) • (a * a) + (p * m) • (a * b + b * a) + (m * m) • (b * b) := by
    simp only [add_mul, mul_add, smul_mul_assoc, mul_smul_comm, smul_add, smul_smul]
    rw [mul_comm m p]
    abel
  rw [h, ha, hb, hab, smul_zero, add_zero, ← add_smul]
  ring_nf

/-- Задача 3: несиметричні рівноваги. -/
theorem wells {x y k : ℝ} (h1 : x ^ 3 - x + k * (x - y) = 0) (h2 : y ^ 3 - y + k * (y - x) = 0)
    (hd : x - y ≠ 0) (hs : x + y ≠ 0) : (x + y) ^ 2 = 1 - 3 * k ∧ (x - y) ^ 2 = 1 + k := by
  have a : x ^ 2 - x * y + y ^ 2 = 1 := by
    apply mul_left_cancel₀ hs
    linear_combination h1 + h2
  have b : x ^ 2 + x * y + y ^ 2 = 1 - 2 * k := by
    apply mul_left_cancel₀ hd
    linear_combination h1 - h2
  constructor
  · linear_combination 3 / 2 * b - 1 / 2 * a
  · linear_combination 3 / 2 * a - 1 / 2 * b

/-- Задача 4: три множники замість восьми доданків. -/
theorem doubling {A : Type*} [Ring A] (n : A) (h : n ^ 8 = 0) :
    (1 - n) * ((1 + n) * (1 + n ^ 2) * (1 + n ^ 4)) = 1 := by
  have e : (1 - n) * ((1 + n) * (1 + n ^ 2) * (1 + n ^ 4)) = 1 - n ^ 8 := by noncomm_ring
  rw [e, h, sub_zero]

end Atlas.Al1103
