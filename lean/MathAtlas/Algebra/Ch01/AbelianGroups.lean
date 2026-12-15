import Mathlib

/-!
Вінберг, «Курс алгебры», гл. 1 §2 — абелеві групи й підгрупи.
Нотатка: vault/algebra/01-structures/01.02-abelian-groups/al.01.02 Abelian groups.md

Означення 1 Вінберга вимагає нуль і протилежний лише з одного боку: `a + 0 = a`, `a + (-a) = 0`.
У mathlib `AddCommGroup` має більше полів; `IsVinbergAbelian.toAddCommGroup` показує, що чотирьох
аксіом Вінберга досить. Наслідки 1–3 доводимо саме з цих аксіом, крок у крок як у книзі.
-/

namespace Atlas.Al0102

section Axioms

/-- Означення 1 (с. 14): чотири аксіоми адитивної абелевої групи, як у Вінберга. -/
structure IsVinbergAbelian (A : Type*) [Add A] [Zero A] [Neg A] : Prop where
  comm : ∀ a b : A, a + b = b + a
  assoc : ∀ a b c : A, a + b + c = a + (b + c)
  add_zero : ∀ a : A, a + 0 = a
  add_neg : ∀ a : A, a + -a = 0

variable {A : Type*} [Add A] [Zero A] [Neg A] (h : IsVinbergAbelian A)
include h

/-- Наслідок 1: нуль єдиний. Вінберг: `0₁ = 0₁ + 0₂ = 0₂`. -/
theorem zero_unique {z : A} (hz : ∀ a : A, a + z = a) : z = 0 :=
  calc z = z + 0 := (h.add_zero z).symm
    _ = 0 + z := h.comm z 0
    _ = 0 := hz 0

/-- Наслідок 2: протилежний єдиний. Вінберг: `(−a)₁ = (−a)₁ + (a + (−a)₂) = ((−a)₁ + a) + (−a)₂`. -/
theorem neg_unique {a b : A} (hb : a + b = 0) : b = -a :=
  calc b = b + 0 := (h.add_zero b).symm
    _ = b + (a + -a) := by rw [h.add_neg]
    _ = b + a + -a := (h.assoc b a (-a)).symm
    _ = a + b + -a := by rw [h.comm b a]
    _ = 0 + -a := by rw [hb]
    _ = -a + 0 := h.comm 0 (-a)
    _ = -a := h.add_zero (-a)

/-- Розв'язок `x + a = b` існує: `x = b + (−a)` (с. 13, підстановка). -/
theorem sub_spec (a b : A) : b + -a + a = b :=
  calc b + -a + a = b + (-a + a) := h.assoc b (-a) a
    _ = b + (a + -a) := by rw [h.comm (-a) a]
    _ = b + 0 := by rw [h.add_neg]
    _ = b := h.add_zero b

/-- …і він єдиний: з `c + a = b` випливає `c = b + (−a)` (с. 12–13). -/
theorem sub_unique {a b c : A} (hc : c + a = b) : c = b + -a :=
  calc c = c + 0 := (h.add_zero c).symm
    _ = c + (a + -a) := by rw [h.add_neg]
    _ = c + a + -a := (h.assoc c a (-a)).symm
    _ = b + -a := by rw [hc]

/-- Наслідок 3: рівняння `x + a = b` має єдиний розв'язок. -/
theorem existsUnique_add_eq (a b : A) : ∃! x : A, x + a = b :=
  ⟨b + -a, sub_spec h a b, fun _ hc => sub_unique h hc⟩

omit h in
/-- Чотирьох аксіом Вінберга досить для `AddCommGroup` mathlib (двобічні аксіоми — наслідок). -/
abbrev IsVinbergAbelian.toAddCommGroup (h : IsVinbergAbelian A) : AddCommGroup A :=
  { AddGroup.ofRightAxioms h.assoc h.add_zero h.add_neg with add_comm := h.comm }

end Axioms

section OneSided

/-- Ліва нульова операція `a ∘ b = a`. -/
def leftZero (a _ : Bool) : Bool := a

/-- Без комутативності однобічних аксіом мало: `a ∘ b = a` асоціативна, `true` — правий нуль,
у кожного елемента є лівий обернений (`true ∘ a = true`), але ліве скорочення не діє. -/
theorem leftZero_axioms :
    (∀ a b c, leftZero (leftZero a b) c = leftZero a (leftZero b c)) ∧
      (∀ a, leftZero a true = a) ∧ (∀ a, leftZero true a = true) ∧
      leftZero true false = leftZero true true := by
  simp [leftZero]

/-- Група з множенням `a * b = a` тривіальна: тому ліва нульова напівгрупа з ≥ 2 елементами — не
група, хоч і має правий нуль і ліві обернені. -/
theorem subsingleton_of_mul_eq_left {G : Type*} [Group G] (h : ∀ a b : G, a * b = a) :
    Subsingleton G :=
  ⟨fun x y => by
    have hx : x = 1 := by simpa using h 1 x
    have hy : y = 1 := by simpa using h 1 y
    rw [hx, hy]⟩

end OneSided

section Subgroups

/-- Зауваження 1: для непорожньої `B` умова `0 ∈ B` випливає із замкненості й протилежних. -/
theorem zero_mem_of_nonempty {A : Type*} [AddGroup A] (B : Set A)
    (h₁ : ∀ a ∈ B, ∀ b ∈ B, a + b ∈ B) (h₂ : ∀ a ∈ B, -a ∈ B) (hne : B.Nonempty) : (0 : A) ∈ B := by
  obtain ⟨a, ha⟩ := hne
  simpa using h₁ a ha (-a) (h₂ a ha)

/-- ℤ₊ замкнена щодо додавання, але не є підгрупою ℤ (с. 16). -/
theorem nonneg_not_subgroup : ¬ ∃ H : AddSubgroup ℤ, (H : Set ℤ) = Set.Ici 0 := by
  rintro ⟨H, hH⟩
  have h1 : (1 : ℤ) ∈ H := by rw [← SetLike.mem_coe, hH]; simp
  have h2 := H.neg_mem h1
  rw [← SetLike.mem_coe, hH] at h2
  simp at h2

/-- Задача 1 Вінберга (с. 17): кожна підгрупа ℤ має вигляд `nℤ`, `n ∈ ℤ₊`. -/
theorem subgroup_int (H : AddSubgroup ℤ) : ∃ n : ℕ, H = AddSubgroup.zmultiples (n : ℤ) := by
  obtain ⟨a, rfl⟩ := H.isAddCyclic_iff_exists_zmultiples_eq.mp (AddSubgroup.isAddCyclic H)
  exact ⟨a.natAbs, (Int.zmultiples_natAbs a).symm⟩

/-- Підгрупа ℝ або щільна, або циклічна `aℤ`. -/
theorem subgroup_real (H : AddSubgroup ℝ) :
    Dense (H : Set ℝ) ∨ ∃ a : ℝ, H = AddSubgroup.zmultiples a :=
  (AddSubgroup.dense_or_isCyclic H).imp_right fun h =>
    (H.isAddCyclic_iff_exists_zmultiples_eq.mp h).imp fun _ e => e.symm

/-- Періоди функції утворюють підгрупу ℝ (задача 4). -/
def periods (f : ℝ → ℝ) : AddSubgroup ℝ where
  carrier := {T | ∀ x, f (x + T) = f x}
  zero_mem' := by simp
  add_mem' {S T} hS hT x := by
    change f (x + (S + T)) = f x
    rw [← add_assoc, hT, hS]
  neg_mem' {T} hT x := by
    change f (x + -T) = f x
    have := hT (x + -T)
    rwa [neg_add_cancel_right, eq_comm] at this

/-- Задача 2: третій твірний зайвий: `(5, 7) = (3, 1) + 2·(1, 3)`. -/
theorem gen_redundant : ((5 : ℤ), (7 : ℤ)) = (3, 1) + (2 : ℤ) • (1, 3) := by
  ext <;> simp

end Subgroups

section Units

/-- Задача 6: у `(ℤ/8)*` кожен квадрат — одиниця. -/
theorem units_zmod8_sq (x : (ZMod 8)ˣ) : x * x = 1 := by
  revert x; decide

/-- …тому `(ℤ/8)*` не циклічна, тобто не ізоморфна `ℤ/4` (принцип перенесення). -/
theorem units_zmod8_not_cyclic : ¬ IsCyclic (ZMod 8)ˣ := by
  intro hc
  have hexp : Monoid.exponent (ZMod 8)ˣ ∣ 2 :=
    Monoid.exponent_dvd_of_forall_pow_eq_one fun x => by rw [pow_two, units_zmod8_sq]
  rw [IsCyclic.exponent_eq_card, Nat.card_eq_fintype_card, ZMod.card_units_eq_totient] at hexp
  revert hexp; decide

/-- А `(ℤ/5)*` циклічна: мультиплікативна група скінченного поля. -/
theorem units_zmod5_cyclic : IsCyclic (ZMod 5)ˣ := by
  have : Fact (Nat.Prime 5) := ⟨by norm_num⟩
  infer_instance

end Units

end Atlas.Al0102
