import Mathlib

/-!
# Вінберг, гл. 4 §1 — групи: означення й приклади

* приклад 1: `card_perm` (|Sₙ| = n!), `example1_product` (добуток підстановок зі с. 155);
* означення 2 і наслідки: `inv_of_mul`, `left_division`, `right_division`;
* задача 3: `problem3_left_inv`, `problem3_left_id` (права одиниця й праві обернені ⇒ група),
  `mixed_counterexample`;
* приклад 7 / вправа: `klein_exp2`, `exponent_two_comm`;
* приклад 9 (O₂): `rot_mul`, `rot_orthogonal`, `det_rot`, `det_refl`, `refl_mul_refl`;
* приклади 11–14 і задача 4: `card_dihedral`, `sl_mul`, `triangular_mul`, `triangular_det`.
-/

namespace Atlas.Al0401

open Matrix

/-- Приклад 1: у групі підстановок n! елементів. -/
theorem card_perm (n : ℕ) : Fintype.card (Equiv.Perm (Fin n)) = n.factorial := by
  simp [Fintype.card_perm]

/-- Приклад 1: (1234/3412)·(1234/4321) = (1234/2143), тобто (13)(24)·(14)(23) = (12)(34);
нумерація з нуля. -/
theorem example1_product :
    (Equiv.swap (0 : Fin 4) 2 * Equiv.swap 1 3) * (Equiv.swap (0 : Fin 4) 3 * Equiv.swap 1 2) =
      Equiv.swap (0 : Fin 4) 1 * Equiv.swap 2 3 := by
  decide

/-- (ab)⁻¹ = b⁻¹a⁻¹ («шкарпетки й черевики»). -/
theorem inv_of_mul {G : Type*} [Group G] (a b : G) : (a * b)⁻¹ = b⁻¹ * a⁻¹ :=
  mul_inv_rev a b

/-- Ліве ділення: ax = b має єдиний розв'язок a⁻¹b. -/
theorem left_division {G : Type*} [Group G] (a b : G) : ∃! x : G, a * x = b :=
  ⟨a⁻¹ * b, by simp, fun x hx => by rw [← hx]; simp⟩

/-- Праве ділення: xa = b має єдиний розв'язок ba⁻¹. -/
theorem right_division {G : Type*} [Group G] (a b : G) : ∃! x : G, x * a = b :=
  ⟨b * a⁻¹, by simp, fun x hx => by rw [← hx]; simp⟩

section Problem3

variable {M : Type*} [Mul M] (e : M) (i : M → M)
  (assoc : ∀ a b c : M, a * b * c = a * (b * c))
  (mul_e : ∀ a, a * e = a) (mul_i : ∀ a, a * i a = e)
include assoc mul_e mul_i

/-- Задача 3: правий обернений є й лівим. Ключ — b = a⁻¹a ідемпотентний. -/
theorem problem3_left_inv (a : M) : i a * a = e := by
  have hbb : i a * a * (i a * a) = i a * a := by
    calc i a * a * (i a * a) = i a * (a * i a) * a := by simp only [assoc]
      _ = i a * a := by rw [mul_i, mul_e]
  calc i a * a = i a * a * (i a * a * i (i a * a)) := by rw [mul_i, mul_e]
    _ = i a * a * (i a * a) * i (i a * a) := by rw [← assoc]
    _ = e := by rw [hbb, mul_i]

/-- Задача 3: права одиниця є й лівою. -/
theorem problem3_left_id (a : M) : e * a = a := by
  calc e * a = a * i a * a := by rw [mul_i]
    _ = a * (i a * a) := by rw [assoc]
    _ = a := by rw [problem3_left_inv e i assoc mul_e mul_i, mul_e]

end Problem3

/-- Мішані аксіоми (права одиниця + ліві обернені) групи не дають: для x·y = x на `Bool` кожен
елемент — права одиниця і 0·a = 0, але лівої одиниці немає. -/
theorem mixed_counterexample :
    (∀ a e : Bool, (fun x (_ : Bool) => x) a e = a) ∧
      ¬ ∃ e : Bool, ∀ a : Bool, (fun x (_ : Bool) => x) e a = a := by
  decide

/-- Приклад 7: група Клейна ≅ ℤ₂ × ℤ₂ — кожен елемент сам собі обернений. -/
theorem klein_exp2 : ∀ x : ZMod 2 × ZMod 2, x + x = 0 := by decide

/-- Вправа: група, де a² = e для всіх a, абелева (звідси комутативність прикладу 7). -/
theorem exponent_two_comm {G : Type*} [Group G] (h : ∀ a : G, a * a = 1) (a b : G) :
    a * b = b * a := by
  have hinv : ∀ x : G, x⁻¹ = x := fun x => inv_eq_of_mul_eq_one_right (h x)
  calc a * b = (a * b)⁻¹ := (hinv _).symm
    _ = b⁻¹ * a⁻¹ := mul_inv_rev a b
    _ = b * a := by rw [hinv, hinv]

/-- (3): поворот на α. -/
noncomputable def rot (α : ℝ) : Matrix (Fin 2) (Fin 2) ℝ :=
  !![Real.cos α, -Real.sin α; Real.sin α, Real.cos α]

/-- (4): відбиття відносно прямої під кутом α/2. -/
noncomputable def refl (α : ℝ) : Matrix (Fin 2) (Fin 2) ℝ :=
  !![Real.cos α, Real.sin α; Real.sin α, -Real.cos α]

theorem rot_mul (α β : ℝ) : rot α * rot β = rot (α + β) := by
  ext i j
  fin_cases i <;> fin_cases j <;>
    simp [rot, Matrix.mul_apply, Fin.sum_univ_two, Real.cos_add, Real.sin_add] <;> ring

theorem rot_orthogonal (α : ℝ) : (rot α)ᵀ * rot α = 1 := by
  ext i j
  fin_cases i <;> fin_cases j <;>
    simp [rot, Matrix.mul_apply, Fin.sum_univ_two] <;> nlinarith [Real.sin_sq_add_cos_sq α]

theorem det_rot (α : ℝ) : (rot α).det = 1 := by
  simp [rot, Matrix.det_fin_two_of]; nlinarith [Real.sin_sq_add_cos_sq α]

theorem det_refl (α : ℝ) : (refl α).det = -1 := by
  simp [refl, Matrix.det_fin_two_of]; nlinarith [Real.sin_sq_add_cos_sq α]

/-- Задача 3 нотатки: добуток двох відбиттів — поворот на подвоєний кут між осями. -/
theorem refl_mul_refl (α β : ℝ) : refl α * refl β = rot (α - β) := by
  ext i j
  fin_cases i <;> fin_cases j <;>
    simp [refl, rot, Matrix.mul_apply, Fin.sum_univ_two, Real.cos_sub, Real.sin_sub] <;> ring

/-- Приклад 11: група діедра Dₙ має 2n елементів. -/
theorem card_dihedral (n : ℕ) [NeZero n] : Fintype.card (DihedralGroup n) = 2 * n :=
  DihedralGroup.card

/-- Приклад 12: матриці з визначником 1 замкнені щодо множення. -/
theorem sl_mul {n : ℕ} {K : Type*} [CommRing K] {A B : Matrix (Fin n) (Fin n) K}
    (hA : A.det = 1) (hB : B.det = 1) : (A * B).det = 1 := by
  rw [Matrix.det_mul, hA, hB, one_mul]

/-- Задача 4: добуток верхніх трикутних — верхній трикутний. -/
theorem triangular_mul {n : ℕ} {K : Type*} [CommRing K] {A B : Matrix (Fin n) (Fin n) K}
    (hA : A.BlockTriangular id) (hB : B.BlockTriangular id) : (A * B).BlockTriangular id :=
  hA.mul hB

/-- Задача 4: трикутна матриця невироджена ⇔ діагональ без нулів (det = добуток діагоналі). -/
theorem triangular_det {n : ℕ} {K : Type*} [CommRing K] {A : Matrix (Fin n) (Fin n) K}
    (hA : A.BlockTriangular id) : A.det = ∏ i, A i i :=
  Matrix.det_of_isUpperTriangular hA

end Atlas.Al0401
