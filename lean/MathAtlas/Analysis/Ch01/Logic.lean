import Mathlib

/-!
Шварц, т. 1, гл. I §6 — деякі основні поняття логіки.
Нотатка: vault/analysis/01-set-theory/01.06-logic/an.01.06 Some basic notions of logic.md

Теорема 11 (контрапозиція), виключене третє, теорема 12 (заперечення кванторів),
порядок кванторів і сколемізація, (I, 6; 4) ⇒ стала, «з суперечності — все».
Що конструктивне, а що потребує класичної логіки, видно з `#print axioms` наприкінці.
-/

namespace Atlas.An0106

/-- Теорема 11, напрям ⇒: з A → B маємо ¬B → ¬A. Конструктивно: просто композиція. -/
theorem contrapositive {A B : Prop} (h : A → B) : ¬B → ¬A :=
  fun nb a => nb (h a)

/-- Теорема 11 повністю: (A → B) ↔ (¬B → ¬A). Зворотний напрям потребує ¬¬A = A. -/
theorem contrapositive_iff {A B : Prop} : (A → B) ↔ (¬B → ¬A) :=
  not_imp_not.symm

/-- Виключене третє (с. 36): A ∨ ¬A. У Lean — теорема, виведена з аксіоми вибору (Діаконеску). -/
theorem excluded_middle (A : Prop) : A ∨ ¬A :=
  Classical.em A

/-- «Не не A» = A (с. 36). -/
theorem not_not_eq (A : Prop) : ¬¬A ↔ A :=
  Classical.not_not

/-- A ⇒ B ≡ ¬A ∨ B (таблиця істинності імплікації). -/
theorem imp_iff_not_or' {A B : Prop} : (A → B) ↔ (¬A ∨ B) :=
  imp_iff_not_or

/-- Теорема 12 для одного квантора ∃: ¬∃ ↔ ∀¬ — конструктивно. -/
theorem not_exists_iff {α : Type*} (P : α → Prop) : (¬∃ x, P x) ↔ ∀ x, ¬P x :=
  not_exists

/-- Теорема 12 для одного квантора ∀: ¬∀ ↔ ∃¬ — лише класично. -/
theorem not_forall_iff {α : Type*} (P : α → Prop) : (¬∀ x, P x) ↔ ∃ x, ¬P x :=
  not_forall

/-- Обмежений квантор: заперечення «∀x, що задовольняє S: P» — «∃x, що задовольняє S: ¬P».
Обмеження S не заперечується. -/
theorem not_forall_restricted {α : Type*} (S P : α → Prop) :
    (¬∀ x, S x → P x) ↔ ∃ x, S x ∧ ¬P x := by
  push Not
  rfl

/-- Неперервність у кожній точці, (I, 6; 1). -/
def ContinuousEverywhere (f : ℝ → ℝ) : Prop :=
  ∀ a : ℝ, ∀ ε > 0, ∃ η > 0, ∀ x : ℝ, |x - a| ≤ η → |f x - f a| ≤ ε

/-- Рівномірна неперервність, (I, 6; 3): ∃η переставлено перед ∀a. -/
def UniformlyContinuous' (f : ℝ → ℝ) : Prop :=
  ∀ ε > 0, ∃ η > 0, ∀ a : ℝ, ∀ x : ℝ, |x - a| ≤ η → |f x - f a| ≤ ε

/-- (I, 6; 2) — заперечення (I, 6; 1), отримане механічно за теоремою 12. -/
theorem not_continuous_iff (f : ℝ → ℝ) :
    ¬ContinuousEverywhere f ↔
      ∃ a : ℝ, ∃ ε > 0, ∀ η > 0, ∃ x : ℝ, |x - a| ≤ η ∧ ε < |f x - f a| := by
  unfold ContinuousEverywhere
  push Not
  rfl

/-- (I, 6; 3) ⇒ (I, 6; 1): рівномірна неперервність сильніша. -/
theorem uniform_imp_continuous {f : ℝ → ℝ} (h : UniformlyContinuous' f) :
    ContinuousEverywhere f := by
  intro a ε hε
  obtain ⟨η, hη, H⟩ := h ε hε
  exact ⟨η, hη, fun x hx => H a x hx⟩

/-- ∃y ∀x P → ∀x ∃y P: «∃ якомога раніше» — сильніше. -/
theorem exists_forall_imp {α β : Type*} {P : α → β → Prop} (h : ∃ y, ∀ x, P x y) :
    ∀ x, ∃ y, P x y :=
  fun x => let ⟨y, hy⟩ := h; ⟨y, hy x⟩

/-- Зворотне хибне: для «x < y» на ℕ ∀x ∃y є, а ∃y ∀x — ні. -/
theorem forall_exists_not_imp :
    (∀ x : ℕ, ∃ y, x < y) ∧ ¬∃ y : ℕ, ∀ x, x < y :=
  ⟨fun x => ⟨x + 1, Nat.lt_succ_self x⟩, fun ⟨y, hy⟩ => lt_irrefl y (hy y)⟩

/-- Зауваження с. 38 («буква після ∃ — функція попередніх»): сколемізація. Потребує вибору. -/
theorem skolem {α β : Type*} {P : α → β → Prop} : (∀ x, ∃ y, P x y) ↔ ∃ φ : α → β, ∀ x, P x (φ x) :=
  Classical.skolem

/-- Крок 1 до (I, 6; 4): |u| ≤ ε для всіх ε > 0 ⇒ u = 0. -/
theorem eq_zero_of_abs_le_all {u : ℝ} (h : ∀ ε > 0, |u| ≤ ε) : u = 0 := by
  by_contra hu
  have hpos : 0 < |u| := abs_pos.mpr hu
  have := h (|u| / 2) (by linarith)
  linarith

/-- (I, 6; 4) ⇒ f стала: ∃η > 0 ∀a ∀ε > 0 ∀x, |x − a| ≤ η → |f x − f a| ≤ ε. -/
theorem const_of_I64 {f : ℝ → ℝ}
    (h : ∃ η > 0, ∀ a : ℝ, ∀ ε > 0, ∀ x : ℝ, |x - a| ≤ η → |f x - f a| ≤ ε) :
    ∀ x y : ℝ, f x = f y := by
  obtain ⟨η, hη, H⟩ := h
  -- крок 1: на відстані ≤ η значення однакові
  have step : ∀ a x : ℝ, |x - a| ≤ η → f x = f a := fun a x hx =>
    sub_eq_zero.mp (eq_zero_of_abs_le_all fun ε hε => H a ε hε x hx)
  intro x y
  -- крок 2: ланцюг з n кроків довжини |x − y| / n ≤ η
  obtain ⟨n, hn⟩ := exists_nat_ge (|x - y| / η)
  set m : ℕ := n + 1 with hm
  have hm0 : (0 : ℝ) < m := by positivity
  set d : ℝ := (x - y) / m
  have hd : |d| ≤ η := by
    rw [abs_div, abs_of_pos hm0, div_le_iff₀ hm0]
    have : |x - y| ≤ n * η := by rwa [div_le_iff₀ hη] at hn
    have : (n : ℝ) * η ≤ m * η := by
      apply mul_le_mul_of_nonneg_right _ hη.le
      simp [hm]
    linarith
  have chain : ∀ k : ℕ, f (y + k * d) = f y := by
    intro k
    induction k with
    | zero => simp
    | succ k ih =>
      rw [← ih]
      apply step
      have : y + ((k + 1 : ℕ) : ℝ) * d - (y + k * d) = d := by push_cast; ring
      rw [this]
      exact hd
  have hx : y + (m : ℝ) * d = x := by
    simp only [d]
    field_simp
    ring
  rw [← hx]
  exact chain m

/-- N.B. с. 39: з P і ¬P випливає будь-яке Q (ex falso). -/
theorem explosion {P Q : Prop} (hp : P) (hnp : ¬P) : Q :=
  absurd hp hnp

/-- Той самий результат розрахунком Шварца: P ⇒ (P ∨ Q) і ((P ∨ Q) ∧ ¬P) ⇒ Q. -/
theorem explosion_schwartz {P Q : Prop} (hp : P) (hnp : ¬P) : Q :=
  have hpq : P ∨ Q := Or.inl hp
  hpq.resolve_left hnp

end Atlas.An0106

-- Що конструктивне: contrapositive, not_exists_iff, exists_forall_imp, explosion — без аксіом;
-- contrapositive_iff, excluded_middle, not_forall_iff, skolem — Classical.choice.
#print axioms Atlas.An0106.contrapositive
#print axioms Atlas.An0106.not_exists_iff
#print axioms Atlas.An0106.contrapositive_iff
#print axioms Atlas.An0106.not_forall_iff
#print axioms Atlas.An0106.const_of_I64
