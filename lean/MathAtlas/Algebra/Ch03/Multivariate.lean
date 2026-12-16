import Mathlib

/-!
Вінберг, «Курс алгебры», гл. 3 §7 — многочлени від кількох змінних.
Нотатка: vault/algebra/03-polynomials/03.07-multivariate/
-/

namespace Atlas.Al0307

open MvPolynomial

/-- (14): `K[x₀, …, xₙ] ≅ K[x₁, …, xₙ][x₀]` як алгебри над K. -/
noncomputable def eq14 (K : Type*) [CommRing K] (n : ℕ) :
    MvPolynomial (Fin (n + 1)) K ≃ₐ[K] Polynomial (MvPolynomial (Fin n) K) :=
  finSuccEquiv K n

/-- Пропозиція 1: алгебра многочленів над полем не має дільників нуля. -/
theorem proposition1 (K σ : Type*) [Field K] : IsDomain (MvPolynomial σ K) := inferInstance

/-- (12): степінь добутку — сума степенів. -/
theorem deg_mul {K σ : Type*} [Field K] {f g : MvPolynomial σ K} (hf : f ≠ 0) (hg : g ≠ 0) :
    (f * g).totalDegree = f.totalDegree + g.totalDegree :=
  totalDegree_mul_of_isDomain hf hg

/-- Добуток однорідних — однорідний степеня d + e. -/
theorem homogeneous_mul {K σ : Type*} [Field K] {f g : MvPolynomial σ K} {d e : ℕ}
    (hf : f.IsHomogeneous d) (hg : g.IsHomogeneous e) : (f * g).IsHomogeneous (d + e) :=
  hf.mul hg

/-- Теорема 1: над нескінченним полем многочлен визначається своєю функцією. -/
theorem theorem1 {K σ : Type*} [Field K] [Infinite K] {f g : MvPolynomial σ K}
    (h : ∀ x : σ → K, eval x f = eval x g) : f = g :=
  MvPolynomial.funext h

/-- Наслідок: f = g поза нулями ненульового h ⇒ f = g. -/
theorem corollary {K σ : Type*} [Field K] [Infinite K] {f g h : MvPolynomial σ K} (hh : h ≠ 0)
    (H : ∀ x : σ → K, eval x h ≠ 0 → eval x f = eval x g) : f = g := by
  have : f * h = g * h := MvPolynomial.funext fun x => by
    by_cases hx : eval x h = 0
    · simp [hx]
    · simp [H x hx]
  exact mul_right_cancel₀ hh this

/-- Зауваження 2: над скінченним полем — якщо степінь за кожною змінною < q. -/
theorem remark2 {K σ : Type u} [Fintype K] [Field K] [Finite σ] (f : MvPolynomial σ K)
    (h : ∀ v : σ → K, eval v f = 0) (hdeg : f ∈ restrictDegree σ K (Fintype.card K - 1)) :
    f = 0 :=
  eq_zero_of_eval_eq_zero σ K f h hdeg

/-- Задача 1: одночленів степеня d від n змінних — C(n + d − 1, d). -/
theorem problem1 (n d : ℕ) : Fintype.card (Sym (Fin n) d) = (n + d - 1).choose d := by
  rw [Sym.card_sym_eq_multichoose, Fintype.card_fin, Nat.multichoose_eq]

/-- Пропозиція 3: старший член добутку — добуток старших (для будь-якого мономіального порядку,
зокрема лексикографічного). -/
theorem proposition3 {σ R : Type*} (m : MonomialOrder σ) [CommRing R] [IsDomain R]
    {f g : MvPolynomial σ R} (hf : f ≠ 0) (hg : g ≠ 0) :
    m.degree (f * g) = m.degree f + m.degree g :=
  m.degree_mul hf hg

/-- Лема Шварца — Зіппеля: ненульовий многочлен степеня d зануляється на частці ≤ d/|S| точок Sⁿ. -/
theorem schwartz_zippel {R : Type*} [CommRing R] [IsDomain R] [DecidableEq R] {n : ℕ}
    {p : MvPolynomial (Fin n) R} (hp : p ≠ 0) (S : Finset R) :
    ({f ∈ Fintype.piFinset fun _ : Fin n => S | eval f p = 0}.card : ℚ) / (S.card : ℚ) ^ n ≤
      (p.totalDegree : ℚ) / S.card :=
  schwartz_zippel_totalDegree hp S

end Atlas.Al0307
