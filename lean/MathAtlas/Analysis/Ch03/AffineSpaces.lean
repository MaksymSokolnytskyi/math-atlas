import Mathlib

/-!
Шварц, «Анализ», т. 1, гл. III §1 — афінні простори.
Нотатка: vault/analysis/03-differential-calculus/03.01-affine-spaces/an.03.01 Affine spaces.md

Афінний простір у mathlib — `AddTorsor V P`: група векторів `V` діє на точки `P`; `b -ᵥ a` — вектор
`ab⃗`, `h +ᵥ a` — точка `a + h⃗`. Афінне відображення — `P →ᵃ[k] Q` з лінійною частиною `f.linear`;
афінний підпростір — `AffineSubspace k P` з напрямком `direction`.
-/

set_option linter.unusedSectionVars false

namespace Atlas.An0301

section Torsor

variable {V P : Type*} [AddCommGroup V] [AddTorsor V P]

/-- Співвідношення Шаля (III, 1; 1): `ab⃗ + bc⃗ = ac⃗` (у mathlib `(c -ᵥ b) + (b -ᵥ a) = c -ᵥ a`). -/
theorem chasles (a b c : P) : (c -ᵥ b) + (b -ᵥ a) = c -ᵥ a := vsub_add_vsub_cancel c b a

/-- Наслідки: `aa⃗ = 0`, `ba⃗ = −ab⃗`. -/
theorem vsub_self' (a : P) : a -ᵥ a = (0 : V) := vsub_self a

theorem vsub_rev (a b : P) : -(b -ᵥ a) = a -ᵥ b := neg_vsub_eq_vsub_rev b a

/-- Аксіома 2°: `b = a + h⃗` — єдина точка з `b − a = h⃗`. -/
theorem vadd_vsub' (h : V) (a : P) : (h +ᵥ a) -ᵥ a = h := vadd_vsub h a

end Torsor

/-- (III, 1; 3): лінійна частина афінного відображення, `u(b) − u(a) = u⃗(b − a)`. -/
theorem affine_linear {k V₁ P₁ V₂ P₂ : Type*} [Ring k] [AddCommGroup V₁] [Module k V₁]
    [AddTorsor V₁ P₁] [AddCommGroup V₂] [Module k V₂] [AddTorsor V₂ P₂] (u : P₁ →ᵃ[k] P₂)
    (a b : P₁) : u b -ᵥ u a = u.linear (b -ᵥ a) :=
  (u.linear_apply_vsub b a).symm

section Normed

variable {E : Type*} [NormedAddCommGroup E] [NormedSpace ℝ E]

/-- Теорема 1, 3°: афінне відображення неперервне ⟺ неперервна його лінійна частина. -/
theorem affine_continuous_iff {F : Type*} [NormedAddCommGroup F] [NormedSpace ℝ F]
    (u : E →ᵃ[ℝ] F) : Continuous u.linear ↔ Continuous u :=
  AffineMap.continuous_linear_iff

/-- Теорема 1, 2°: афінний підпростір замкнений ⟺ замкнений його напрямок. -/
theorem affine_closed_iff (s : AffineSubspace ℝ E) : IsClosed (s.direction : Set E) ↔ IsClosed (s : Set E) :=
  AffineSubspace.isClosed_direction_iff s

/-- … зокрема, скінченновимірний афінний підпростір завжди замкнений. -/
theorem affine_closed_of_fd (s : AffineSubspace ℝ E) [FiniteDimensional ℝ s.direction] :
    IsClosed (s : Set E) :=
  s.isClosed_of_finiteDimensional

/-- Теорема 2: ядро лінійної форми (векторна гіперплощина) або замкнене, або щільне. -/
theorem ker_closed_or_dense (f : E →ₗ[ℝ] ℝ) : IsClosed (f.ker : Set E) ∨ Dense (f.ker : Set E) :=
  f.isClosed_or_dense_ker

/-- У скінченній розмірності кожне лінійне (а отже, афінне) відображення неперервне. -/
theorem affine_continuous_fd [FiniteDimensional ℝ E] {F : Type*} [NormedAddCommGroup F]
    [NormedSpace ℝ F] (u : E →ᵃ[ℝ] F) : Continuous u :=
  u.continuous_of_finiteDimensional

/-- Опуклі множини: кулі опуклі; перетин, внутрішність і замикання опуклої — опуклі. -/
theorem convex_facts (a : E) (r : ℝ) {A B : Set E} (hA : Convex ℝ A) (hB : Convex ℝ B) :
    Convex ℝ (Metric.ball a r) ∧ Convex ℝ (A ∩ B) ∧ Convex ℝ (interior A) ∧ Convex ℝ (closure A) :=
  ⟨convex_ball a r, hA.inter hB, hA.interior, hA.closure⟩

end Normed

section Euclid

variable {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E]

/-- Теорема 2₂: нерівність Коші — Шварца (III, 1; 9). -/
theorem cauchy_schwarz (x y : E) : |inner ℝ x y| ≤ ‖x‖ * ‖y‖ := abs_real_inner_le_norm x y

/-- … і випадок рівності: лише для пропорційних векторів. -/
theorem cauchy_schwarz_eq (x y : E) :
    |inner ℝ x y / (‖x‖ * ‖y‖)| = 1 ↔ x ≠ 0 ∧ ∃ r : ℝ, r ≠ 0 ∧ y = r • x :=
  abs_real_inner_div_norm_mul_norm_eq_one_iff x y

/-- Нерівність Мінковського (III, 1; 10) — нерівність трикутника для `‖·‖ = √(X|X)`. -/
theorem minkowski (x y : E) : ‖x + y‖ ≤ ‖x‖ + ‖y‖ := norm_add_le x y

/-- Додатна визначеність: `(X|X) = 0 ⟺ X = 0`. -/
theorem inner_self_zero {x : E} : inner ℝ x x = 0 ↔ x = 0 := inner_self_eq_zero

end Euclid

section Hermite

variable {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℂ E]

/-- Теорема 2₃: Коші — Шварц в ермітовому просторі. -/
theorem cauchy_schwarz_herm (x y : E) : ‖inner ℂ x y‖ ≤ ‖x‖ * ‖y‖ := norm_inner_le_norm x y

/-- Теорема 2₄ (Ріс): кожна неперервна лінійна форма — скалярний добуток з єдиним вектором.
У скінченній розмірності неперервність автоматична; mathlib доводить це для будь-якого гільбертового. -/
theorem riesz [CompleteSpace E] (α : StrongDual ℂ E) (x : E) :
    inner ℂ ((InnerProductSpace.toDual ℂ E).symm α) x = α x :=
  InnerProductSpace.toDual_symm_apply

/-- Теорема 2₅: скінченновимірний ермітовий простір має ортонормований базис. -/
theorem exists_onb [FiniteDimensional ℂ E] :
    ∃ (w : Finset E) (b : OrthonormalBasis w ℂ E), ⇑b = ((↑) : w → E) :=
  exists_orthonormalBasis ℂ E

end Hermite

end Atlas.An0301
