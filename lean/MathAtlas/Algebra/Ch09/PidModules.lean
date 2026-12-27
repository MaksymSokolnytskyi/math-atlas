import Mathlib

/-!
# al.09.03 Модулі над кільцями головних ідеалів (Вінберг, гл. 9 §3, с. 395–403)

* теорема 1 про гомоморфізм (`first_iso`);
* теорема 4, загальний крок: `{x, y} → {d, 0}` матрицею з визначником 1 (`quasi_elementary`);
* теорема 5, існування розкладу (`structure_theorem`);
* задача 1: визначник `tI − C` супровідної матриці третього порядку (`companion_charpoly`);
* задача 2: теорема Гамільтона — Келі (`cayley_hamilton`);
* задача 2 нотатки: форма Сміта системи двох маятників (`decouple`, `decouple_unimodular`).
-/

namespace Atlas.Al0903

open scoped DirectSum

universe u v

theorem first_iso {R : Type u} {M N : Type v} [Ring R] [AddCommGroup M] [Module R M]
    [AddCommGroup N] [Module R N] (f : M →ₗ[R] N) :
    Nonempty ((M ⧸ LinearMap.ker f) ≃ₗ[R] LinearMap.range f) :=
  ⟨f.quotKerEquivRange⟩

/-- Стовпець `(x, y) = (d x', d y')` переходить у `(d, 0)`, а визначник матриці дорівнює `1`. -/
theorem quasi_elementary {A : Type u} [CommRing A] [IsDomain A] {d x' y' a b : A} (hd : d ≠ 0)
    (h : a * (d * x') + b * (d * y') = d) :
    a * x' - b * (-y') = 1 ∧ -y' * (d * x') + x' * (d * y') = 0 := by
  refine ⟨mul_left_cancel₀ hd ?_, by ring⟩
  linear_combination h

/-- Теорема 5, існування. -/
theorem structure_theorem (A : Type u) (M : Type v) [CommRing A] [IsDomain A]
    [IsPrincipalIdealRing A] [AddCommGroup M] [Module A M] [Module.Finite A M] :
    ∃ (n : ℕ) (ι : Type u) (_ : Fintype ι) (p : ι → A) (_ : ∀ i, Irreducible (p i)) (e : ι → ℕ),
      Nonempty (M ≃ₗ[A] (Fin n →₀ A) × ⨁ i : ι, A ⧸ Submodule.span A {p i ^ e i}) :=
  Module.equiv_free_prod_directSum A M

/-- Задача 1 для `n = 3`. -/
theorem companion_charpoly {R : Type u} [CommRing R] (t a1 a2 a3 : R) :
    (!![t + a1, -1, 0; a2, t, -1; a3, 0, t] : Matrix (Fin 3) (Fin 3) R).det =
      t ^ 3 + a1 * t ^ 2 + a2 * t + a3 := by
  simp [Matrix.det_fin_three]
  ring

theorem cayley_hamilton {R : Type u} [CommRing R] {n : ℕ} (a : Matrix (Fin n) (Fin n) R) :
    Polynomial.aeval a a.charpoly = 0 :=
  Matrix.aeval_self_charpoly a

/-- Система `x″ + 3x − 2y = 0`, `y″ − x + 2y = 0`; `s` — оператор `d²/dt²`. -/
theorem decouple {R : Type u} [CommRing R] (s : R) :
    (!![0, -1; 1, s + 3] * !![s + 3, -2; -1, s + 2] * !![1, s + 2; 0, 1] :
        Matrix (Fin 2) (Fin 2) R) = !![1, 0; 0, (s + 1) * (s + 4)] := by
  ext i j
  fin_cases i <;> fin_cases j <;> simp [Matrix.mul_apply, Fin.sum_univ_two] <;> ring

theorem decouple_unimodular {R : Type u} [CommRing R] (s : R) :
    (!![0, -1; 1, s + 3] : Matrix (Fin 2) (Fin 2) R).det = 1 ∧
      (!![1, s + 2; 0, 1] : Matrix (Fin 2) (Fin 2) R).det = 1 := by
  constructor <;> simp [Matrix.det_fin_two]

end Atlas.Al0903
