import Mathlib

/-!
# Вінберг, гл. 5 §4 — білінійні й квадратичні функції

* формула (10) (`A′ = CᵀAC`): `change_basis`;
* формула (13) (поляризація): `polarization`;
* пропозиція 1: `finrank_orthogonal`, `orthogonal_orthogonal`;
* пропозиція 2 (`V = U ⊕ U^⊥ ⇔ U невироджений`): `isCompl_iff_nondegenerate`;
* теорема 1 (ортогональний базис): `exists_orthogonal_basis`; діагональний вигляд: `diagonalize`;
* нормальний вигляд над ℂ (над алгебраїчно замкненим полем): `normal_form_alg_closed`;
* нормальний вигляд над ℝ і закон інерції (існування): `normal_form_real`;
* кососиметрична: `α(x, x) = 0`: `alt_self`; ранг парний ⇒ при непарному n `det A = 0`:
  `det_skew_odd`.
-/

namespace Atlas.Al0504

open Module LinearMap Matrix

variable {K V : Type*} [Field K] [AddCommGroup V] [Module K V]

/-- Формула (10): матриця білінійної функції в новому базисі — `CᵀAC`. -/
theorem change_basis {n : Type*} [Fintype n] [DecidableEq n]
    (B : (n → K) →ₗ[K] (n → K) →ₗ[K] K) (C : (n → K) →ₗ[K] n → K) :
    toMatrix₂' K (B.compl₁₂ C C) = (toMatrix' C)ᵀ * toMatrix₂' K B * toMatrix' C :=
  LinearMap.toMatrix₂'_compl₁₂ B C C

/-- Формула (13): симетрична функція відновлюється за квадратичною (char K ≠ 2). -/
theorem polarization [Invertible (2 : K)] (Q : QuadraticForm K V) (x y : V) :
    QuadraticMap.associated Q x y = ⅟(2 : Module.End K K) • (Q (x + y) - Q x - Q y) :=
  rfl

/-- Пропозиція 1: `dim U^⊥ = dim V − dim U` для невиродженої функції. -/
theorem finrank_orthogonal [FiniteDimensional K V] {B : LinearMap.BilinForm K V}
    (hB : B.Nondegenerate) (W : Submodule K V) :
    finrank K (B.orthogonal W) = finrank K V - finrank K W :=
  BilinForm.finrank_orthogonal hB W

/-- Пропозиція 1: `(U^⊥)^⊥ = U`. -/
theorem orthogonal_orthogonal [FiniteDimensional K V] {B : LinearMap.BilinForm K V}
    (hB : B.Nondegenerate) (hS : B.IsSymm) (W : Submodule K V) :
    B.orthogonal (B.orthogonal W) = W :=
  BilinForm.orthogonal_orthogonal hB hS.isRefl W

/-- Пропозиція 2: `V = U ⊕ U^⊥` ⇔ обмеження на `U` невироджене. -/
theorem isCompl_iff_nondegenerate [FiniteDimensional K V] {B : LinearMap.BilinForm K V}
    (hS : B.IsSymm) (W : Submodule K V) :
    (B.restrict W).Nondegenerate ↔ IsCompl W (B.orthogonal W) :=
  BilinForm.restrict_nondegenerate_iff_isCompl_orthogonal hS.isRefl

/-- Теорема 1: для симетричної білінійної функції (char K ≠ 2) існує ортогональний базис. -/
theorem exists_orthogonal_basis [FiniteDimensional K V] [Invertible (2 : K)]
    {B : LinearMap.BilinForm K V} (hS : LinearMap.IsSymm B) :
    ∃ v : Basis (Fin (finrank K V)) K V, B.IsOrthoᵢ v :=
  LinearMap.BilinForm.exists_orthogonal_basis hS

/-- Формула (16): у підходящому базисі `q = a₁x₁² + … + aₙxₙ²`. -/
theorem diagonalize [FiniteDimensional K V] [Invertible (2 : K)] (Q : QuadraticForm K V) :
    ∃ w : Fin (finrank K V) → K, Q.Equivalent (QuadraticMap.weightedSumSquares K w) :=
  Q.equivalent_weightedSumSquares

/-- Нормальний вигляд над ℂ: невироджена `q ∼ x₁² + … + xₙ²`. -/
theorem normal_form_alg_closed [IsAlgClosed K] [FiniteDimensional K V] [Invertible (2 : K)]
    (Q : QuadraticForm K V) (hQ : (QuadraticMap.associated Q).SeparatingLeft) :
    Q.Equivalent (QuadraticMap.weightedSumSquares K (1 : Fin (finrank K V) → K)) :=
  Q.equivalent_weightedSumSquares_of_isAlgClosed hQ

/-- Нормальний вигляд (19) над ℝ: коефіцієнти — `1`, `−1` або `0`. -/
theorem normal_form_real {M : Type*} [AddCommGroup M] [Module ℝ M] [FiniteDimensional ℝ M]
    (Q : QuadraticForm ℝ M) :
    ∃ w : Fin (finrank ℝ M) → SignType,
      Q.Equivalent (QuadraticMap.weightedSumSquares ℝ fun i ↦ (w i : ℝ)) :=
  Q.equivalent_signType_weighted_sum_squared

/-- Кососиметрична (знакозмінна) функція: кожен вектор ортогональний сам собі. -/
theorem alt_self {B : LinearMap.BilinForm K V} (h : B.IsAlt) (x : V) : B x x = 0 :=
  h.self_eq_zero x

/-- Наслідок теореми 6 у матричній формі: кососиметрична матриця непарного порядку вироджена
(char K ≠ 2): `det A = det Aᵀ = det (−A) = −det A`. -/
theorem det_skew_odd [Invertible (2 : K)] {n : ℕ} (hn : Odd n) (A : Matrix (Fin n) (Fin n) K)
    (hA : Aᵀ = -A) : A.det = 0 := by
  have h : A.det = -A.det := by
    conv_lhs => rw [← Matrix.det_transpose, hA, Matrix.det_neg]
    simp [Fintype.card_fin, hn.neg_one_pow]
  have h2 : (2 : K) * A.det = 0 := by linear_combination h
  simpa [mul_eq_zero, two_ne_zero' K] using
    (mul_eq_zero.mp h2).resolve_left (by simpa using (isUnit_of_invertible (2 : K)).ne_zero)

end Atlas.Al0504
