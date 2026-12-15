import Mathlib

/-!
Шварц, т. 1, гл. I §3 — відношення еквівалентності, фактормножина.
Нотатка: vault/analysis/01-set-theory/01.03-equivalence-quotient/an.01.03 Equivalence relations. Quotient set.md
-/

namespace Atlas.An0103

variable {E : Type*} {r : E → E → Prop}

/-- Клас еквівалентності ẋ = {y; x ~ y}. -/
def cls (r : E → E → Prop) (x : E) : Set E := {y | r x y}

theorem mem_cls_self (hr : Equivalence r) (x : E) : x ∈ cls r x := hr.refl x

/-- Теорема с. 18: два класи або збігаються, або не перетинаються. -/
theorem classes_eq_or_disjoint (hr : Equivalence r) (a b : E) :
    cls r a = cls r b ∨ Disjoint (cls r a) (cls r b) := by
  by_cases h : ∃ x, r a x ∧ r b x
  · left
    obtain ⟨x, hax, hbx⟩ := h
    ext y
    constructor
    · -- a ~ y; b ~ x і x ~ a (симетричність), отже b ~ y (транзитивність двічі)
      intro hay
      exact hr.trans hbx (hr.trans (hr.symm hax) hay)
    · intro hby
      exact hr.trans hax (hr.trans (hr.symm hbx) hby)
  · right
    rw [Set.disjoint_left]
    intro y hay hby
    exact h ⟨y, hay, hby⟩

/-! Перехід до фактормножини. У Lean це `Quotient.lift`; `#print axioms` для `descend_comp`
показує лише `Quot.sound` — аксіома вибору не потрібна, як і сказано в нотатці. -/

variable (s : Setoid E) {F : Sort*}

/-- ḡ : E/R → F для g, сталого на класах. -/
def descend (g : E → F) (hg : ∀ a b, a ≈ b → g a = g b) : Quotient s → F :=
  Quotient.lift g hg

theorem descend_comp (g : E → F) (hg : ∀ a b, a ≈ b → g a = g b) :
    descend s g hg ∘ Quotient.mk s = g := rfl

/-- Єдиність ḡ: π сюр'єктивне. -/
theorem descend_unique (g : E → F) (hg : ∀ a b, a ≈ b → g a = g b) (g' : Quotient s → F)
    (h : ∀ x, g' (Quotient.mk s x) = g x) : g' = descend s g hg := by
  funext q
  induction q using Quotient.inductionOn with
  | h x => exact h x

/-- Необхідність: будь-яке g' ∘ π стале на класах. -/
theorem const_on_classes (g' : Quotient s → F) {x y : E} (hxy : x ≈ y) :
    g' (Quotient.mk s x) = g' (Quotient.mk s y) :=
  congrArg g' (Quotient.sound hxy)

/-! Фактогрупа: коректність множення класів ⟺ інваріантність підгрупи.
Класи — праві суміжні класи: x' ≡ x ⟺ x' x⁻¹ ∈ Γ. -/

variable {G : Type*} [Group G] (Γ : Subgroup G)

/-- Достатність (Шварц, с. 20): для інваріантної Γ клас добутку не залежить від представників. -/
theorem mul_welldef (hΓ : Γ.Normal) {x x' y y' : G} (hx : x' * x⁻¹ ∈ Γ) (hy : y' * y⁻¹ ∈ Γ) :
    x' * y' * (x * y)⁻¹ ∈ Γ := by
  -- x'y'(xy)⁻¹ = (x'x⁻¹) · x (y'y⁻¹) x⁻¹
  have e : x' * y' * (x * y)⁻¹ = x' * x⁻¹ * (x * (y' * y⁻¹) * x⁻¹) := by group
  rw [e]
  exact Γ.mul_mem hx (hΓ.conj_mem _ hy x)

/-- Необхідність (вправа 4): якщо множення класів коректне, Γ інваріантна. -/
theorem normal_of_mul_welldef
    (h : ∀ x x' y y' : G, x' * x⁻¹ ∈ Γ → y' * y⁻¹ ∈ Γ → x' * y' * (x * y)⁻¹ ∈ Γ) :
    Γ.Normal := by
  constructor
  intro a ha g
  -- a ≡ 1, отже g a ≡ g · 1 = g, тобто g a g⁻¹ ∈ Γ
  have := h g g 1 a (by simp [Γ.one_mem]) (by simpa using ha)
  simpa [mul_assoc] using this

/-! Фактопростір і доповнення (с. 20–21). -/

/-- Доповнення — модель фактопростору: E/F ≃ G лінійно, якщо F ⊕ G = E. -/
noncomputable def complementModel {K V : Type*} [Field K] [AddCommGroup V] [Module K V]
    (F G : Submodule K V) (h : IsCompl F G) : (V ⧸ F) ≃ₗ[K] G :=
  Submodule.quotientEquivOfIsCompl F G h

/-- Існування доповнення (виноска с. 21) — через аксіому вибору (базис Гамеля). -/
theorem exists_complement {K V : Type*} [Field K] [AddCommGroup V] [Module K V]
    (F : Submodule K V) : ∃ G : Submodule K V, IsCompl F G :=
  Submodule.exists_isCompl F

end Atlas.An0103
