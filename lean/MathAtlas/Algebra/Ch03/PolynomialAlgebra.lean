import Mathlib

/-!
Вінберг, «Курс алгебры», гл. 3 §1 — побудова й основні властивості алгебри многочленів.
Нотатка: vault/algebra/03-polynomials/03.01-polynomial-algebra/

`K[X]` у mathlib — це `AddMonoidAlgebra K ℕ`: фінітні функції ℕ → K з множенням-згорткою, тобто
рівно конструкція Вінберга (`e_k e_l = e_{k+l}`).
-/

namespace Atlas.Al0301

open Polynomial

variable {K : Type*} [Field K]

/-- (1): `deg (f + g) ≤ max (deg f) (deg g)`. -/
theorem deg_add (f g : K[X]) : (f + g).degree ≤ max f.degree g.degree :=
  degree_add_le f g

/-- (2): `deg fg = deg f + deg g` (поле — без дільників нуля). -/
theorem deg_mul (f g : K[X]) : (f * g).degree = f.degree + g.degree :=
  degree_mul

/-- Оборотні елементи `K[X]` — ненульові константи. -/
theorem units (f : K[X]) : IsUnit f ↔ ∃ c : K, c ≠ 0 ∧ C c = f := by
  rw [Polynomial.isUnit_iff]
  simp only [isUnit_iff_ne_zero]

/-- Теорема 1: над нескінченним полем многочлен визначається своєю функцією. -/
theorem eq_of_eval_eq [Infinite K] {f g : K[X]} (h : ∀ c, f.eval c = g.eval c) : f = g :=
  Polynomial.funext h

/-- Контрприклад до теореми 1 над скінченним полем: `x` і `x²` над `𝔽₂`. -/
theorem f2_counterexample :
    (X : (ZMod 2)[X]) ≠ X ^ 2 ∧ ∀ c : ZMod 2, (X : (ZMod 2)[X]).eval c = (X ^ 2).eval c := by
  refine ⟨fun h => ?_, fun c => ?_⟩
  · have := congrArg natDegree h
    simp at this
  · simp only [eval_X, eval_pow]
    revert c; decide

/-- Задача 1 (єдиність інтерполяції): многочлени, що збігаються в `n` точках і мають
різницю степеня `< n`, рівні. -/
theorem interpolation_unique {f g : K[X]} (s : Finset K) (hdeg : (f - g).degree < s.card)
    (h : ∀ x ∈ s, f.eval x = g.eval x) : f = g :=
  eq_of_degree_sub_lt_of_eval_finset_eq s hdeg h

/-- Теорема 2: ділення з остачею. -/
theorem division (f g : K[X]) (hg : g ≠ 0) : g * (f / g) + f % g = f ∧ (f % g).degree < g.degree :=
  ⟨EuclideanDomain.div_add_mod f g, degree_mod_lt f hg⟩

/-- Теорема Безу: остача від ділення на `x − c` дорівнює `f(c)`. -/
theorem bezout (f : K[X]) (c : K) : f %ₘ (X - C c) = C (f.eval c) :=
  modByMonic_X_sub_C_eq_C_eval f c

/-- Приклад 1 (схема Горнера): `f(3) = 20`. -/
theorem example1 :
    (2 * X ^ 6 - 11 * X ^ 4 - 19 * X ^ 3 - 7 * X ^ 2 + 8 * X + 5 : ℚ[X]).eval 3 = 20 := by
  simp only [eval_add, eval_sub, eval_mul, eval_pow, eval_X, eval_ofNat]
  norm_num

/-- Зауваження 4: ряд оборотний у `K[[x]]` ⇔ вільний член ненульовий. -/
theorem series_unit (φ : PowerSeries K) : IsUnit φ ↔ PowerSeries.constantCoeff φ ≠ 0 := by
  rw [PowerSeries.isUnit_iff_constantCoeff, isUnit_iff_ne_zero]

end Atlas.Al0301
