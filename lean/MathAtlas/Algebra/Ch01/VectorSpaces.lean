import Mathlib

/-!
Вінберг, «Курс алгебры», гл. 1 §6 — векторні простори.
Нотатка: vault/algebra/01-structures/01.06-vector-spaces/al.01.06 Vector spaces.md

У mathlib векторний простір над полем `K` — це `Module K V` з `[AddCommGroup V]`; підпростір —
`Submodule K V`; ізоморфізм — `V ≃ₗ[K] U`; базис — `Module.Basis ι K V`.
-/

namespace Atlas.Al0106

section Consequences

variable {K V : Type*} [Field K] [AddCommGroup V] [Module K V]

/-- Наслідок 1): `λ0 = 0`. -/
theorem smul_zero' (c : K) : c • (0 : V) = 0 := smul_zero c

/-- Наслідок 2): `λ(−a) = −λa`. -/
theorem smul_neg' (c : K) (a : V) : c • (-a) = -(c • a) := smul_neg c a

/-- Наслідок 3): `λ(a − b) = λa − λb`. -/
theorem smul_sub' (c : K) (a b : V) : c • (a - b) = c • a - c • b := smul_sub c a b

/-- Наслідок 4): `0a = 0` (зліва — число, справа — вектор). -/
theorem zero_smul' (a : V) : (0 : K) • a = 0 := zero_smul K a

/-- Наслідок 5): `(−1)a = −a`. -/
theorem neg_one_smul' (a : V) : (-1 : K) • a = -a := neg_one_smul K a

/-- Наслідок 6): `(λ − μ)a = λa − μa`. -/
theorem sub_smul' (c d : K) (a : V) : (c - d) • a = c • a - d • a := sub_smul c d a

/-- `λa = 0` ⇒ `λ = 0` або `a = 0` (у полі). -/
theorem smul_eq_zero' {c : K} {a : V} : c • a = 0 ↔ c = 0 ∨ a = 0 := smul_eq_zero

end Consequences

/-- Комутативність додавання випливає з решти аксіом: розкриваємо `(1 + 1)(a + b)` двома
способами. Тут `V` — довільна (не обов'язково комутативна) група з дією, що задовольняє 2, 3, 5. -/
theorem add_comm_of_axioms {K V : Type*} [Ring K] [AddGroup V] [SMul K V]
    (h2 : ∀ (c : K) (a b : V), c • (a + b) = c • a + c • b)
    (h3 : ∀ (c d : K) (a : V), (c + d) • a = c • a + d • a)
    (h5 : ∀ a : V, (1 : K) • a = a) (a b : V) : a + b = b + a := by
  have e1 : (1 + 1 : K) • (a + b) = a + a + (b + b) := by rw [h2, h3, h3, h5, h5]
  have e2 : (1 + 1 : K) • (a + b) = a + b + (a + b) := by rw [h3, h5]
  have e : a + (a + b + b) = a + (b + a + b) := by
    simpa only [add_assoc] using e1.symm.trans e2
  exact add_right_cancel (add_left_cancel e)

/-- Зауваження 1: замкненість щодо множення на `−1` дає протилежні — підпростір є підгрупою. -/
theorem submodule_neg_mem {K V : Type*} [Field K] [AddCommGroup V] [Module K V]
    (U : Submodule K V) {a : V} (h : a ∈ U) : -a ∈ U :=
  U.neg_mem h

/-- Приклад 5: неперервні функції — підпростір у просторі всіх функцій `ℝ → ℝ`. -/
def continuousSubspace : Submodule ℝ (ℝ → ℝ) where
  carrier := {f | Continuous f}
  add_mem' hf hg := hf.add hg
  zero_mem' := continuous_const
  smul_mem' _ _ hf := continuous_const.mul hf

/-- Пропозиція 1: простір з базисом з `n` векторів ізоморфний `Kⁿ` (тут `Fin n → K`). -/
noncomputable def coordIso {K V : Type*} [Field K] [AddCommGroup V] [Module K V] {n : ℕ}
    (b : Module.Basis (Fin n) K V) : V ≃ₗ[K] (Fin n → K) :=
  b.equivFun

/-- Означення 4: координати однозначні — вектор відновлюється з них. -/
theorem coords_reconstruct {K V : Type*} [Field K] [AddCommGroup V] [Module K V] {n : ℕ}
    (b : Module.Basis (Fin n) K V) (a : V) : ∑ i, b.equivFun a i • b i = a :=
  b.sum_equivFun a

/-- Приклад 8: `{1, i}` — базис `ℂ` над `ℝ`; координати — дійсна й уявна частини. -/
theorem complex_coords (z : ℂ) :
    Complex.basisOneI.repr z 0 = z.re ∧ Complex.basisOneI.repr z 1 = z.im := by
  simp [Complex.coe_basisOneI_repr]

end Atlas.Al0106
