import Mathlib

/-!
Вінберг, «Курс алгебры», гл. 1 §1 — вступ: операції та ізоморфізми.
Нотатка: vault/algebra/01-structures/01.01-intro/al.01.01 Introduction.md

Операція на `M` — це `Mul M`, тобто відображення `M → M → M`; замкненість вбудована в тип.
Ізоморфізм за означенням 1 — бієкція, що зберігає операцію; у mathlib це `MulEquiv` (`M ≃* N`).
-/

namespace Atlas.Al0101

open Function

section Iso

variable {M N P : Type*} [Mul M] [Mul N] [Mul P]

/-- Означення 1 (с. 11): `f` — ізоморфізм структур `(M, *)` і `(N, *)`. -/
def IsIso (f : M → N) : Prop :=
  Bijective f ∧ ∀ a b, f (a * b) = f a * f b

/-- Ізоморфізм Вінберга — те саме, що `MulEquiv` у mathlib. -/
noncomputable def IsIso.toMulEquiv {f : M → N} (h : IsIso f) : M ≃* N :=
  MulEquiv.ofBijective (MulHom.mk f h.2) h.1

/-! «Бути ізоморфними» — відношення еквівалентності (рефлексивне, симетричне, транзитивне). -/

theorem isIso_id : IsIso (id : M → M) :=
  ⟨bijective_id, fun _ _ ↦ rfl⟩

theorem IsIso.symm {f : M → N} (h : IsIso f) : IsIso h.toMulEquiv.symm :=
  ⟨h.toMulEquiv.symm.bijective, fun a b ↦ map_mul _ a b⟩

theorem IsIso.comp {g : N → P} {f : M → N} (hg : IsIso g) (hf : IsIso f) : IsIso (g ∘ f) := by
  refine ⟨hg.1.comp hf.1, fun a b ↦ ?_⟩
  show g (f (a * b)) = g (f a) * g (f b)
  rw [hf.2, hg.2]

/-! Принцип перенесення (с. 12) на прикладах. Вперед вистачає **сюр'єктивного** гомоморфізму:
беремо прообрази `a', b'`, міняємо множники в `M`, повертаємося через `f`. -/

/-- Комутативність переноситься вздовж сюр'єктивного гомоморфізму. -/
theorem comm_of_surj {f : M → N} (hs : Surjective f) (hf : ∀ a b, f (a * b) = f a * f b)
    (hM : ∀ a b : M, a * b = b * a) : ∀ a' b' : N, a' * b' = b' * a' := by
  intro a' b'
  obtain ⟨a, rfl⟩ := hs a'  -- ① f сюр'єктивне: a' = f a
  obtain ⟨b, rfl⟩ := hs b'
  rw [← hf, ← hf, hM]       -- ② f a * f b = f (a * b) = f (b * a) = f b * f a

/-- Назад — ін'єктивність: для ізоморфізму комутативність `M` і `N` рівносильні. -/
theorem comm_iff {f : M → N} (h : IsIso f) :
    (∀ a b : M, a * b = b * a) ↔ ∀ a b : N, a * b = b * a :=
  ⟨comm_of_surj h.1.2 h.2, fun hN a b ↦ h.1.1 (by rw [h.2, h.2, hN])⟩

/-- Асоціативність теж переноситься (тим самим способом). -/
theorem assoc_of_surj {f : M → N} (hs : Surjective f) (hf : ∀ a b, f (a * b) = f a * f b)
    (hM : ∀ a b c : M, a * b * c = a * (b * c)) : ∀ a b c : N, a * b * c = a * (b * c) := by
  intro a' b' c'
  obtain ⟨a, rfl⟩ := hs a'
  obtain ⟨b, rfl⟩ := hs b'
  obtain ⟨c, rfl⟩ := hs c'
  rw [← hf, ← hf, ← hf, ← hf, hM]

/-- Нейтральний елемент переходить у нейтральний. -/
theorem identity_of_surj {f : M → N} (hs : Surjective f) (hf : ∀ a b, f (a * b) = f a * f b)
    {e : M} (he : ∀ a, e * a = a ∧ a * e = a) : ∀ a' : N, f e * a' = a' ∧ a' * f e = a' := by
  intro a'
  obtain ⟨a, rfl⟩ := hs a'
  exact ⟨by rw [← hf, (he a).1], by rw [← hf, (he a).2]⟩

end Iso

/-! ### Приклад 1: композиція відображень -/

/-- Композиція асоціативна «за означенням». -/
theorem comp_assoc' {A B C D : Type*} (h : C → D) (g : B → C) (f : A → B) :
    h ∘ (g ∘ f) = (h ∘ g) ∘ f :=
  rfl

/-- …але не комутативна: вже на `Bool` два сталих відображення не комутують. -/
theorem comp_not_comm : ∃ f g : Bool → Bool, f ∘ g ≠ g ∘ f :=
  ⟨fun _ ↦ true, fun _ ↦ false, fun h ↦ by simpa using congrFun h true⟩

/-! ### Приклад 3: a ↦ cᵃ — ізоморфізм (ℝ, +) → (ℝ_{>0}, ·) -/

theorem exp_iso (c : ℝ) (hc0 : 0 < c) (hc1 : c ≠ 1) :
    Injective (fun a : ℝ ↦ c ^ a) ∧ Set.range (fun a : ℝ ↦ c ^ a) = Set.Ioi 0 ∧
      ∀ a b : ℝ, c ^ (a + b) = c ^ a * c ^ b := by
  have hlog : Real.log c ≠ 0 := Real.log_ne_zero_of_pos_of_ne_one hc0 hc1
  refine ⟨?_, ?_, fun a b ↦ Real.rpow_add hc0 a b⟩
  · -- ін'єктивність: беремо логарифм і скорочуємо на log c ≠ 0
    intro a b hab
    have := congrArg Real.log hab
    simp only [Real.log_rpow hc0] at this
    exact mul_right_cancel₀ hlog this
  · -- образ — рівно додатні числа; прообраз y — це log y / log c
    ext y
    constructor
    · rintro ⟨a, rfl⟩
      exact Real.rpow_pos_of_pos hc0 a
    · intro hy
      refine ⟨Real.log y / Real.log c, ?_⟩
      show c ^ (Real.log y / Real.log c) = y
      rw [Real.rpow_def_of_pos hc0,
        show Real.log c * (Real.log y / Real.log c) = Real.log y by field_simp]
      exact Real.exp_log hy

/-- З нулем — ні: у `(ℝ₊, ·)` (Вінбергове ℝ₊ містить 0) є поглинальний елемент, у `(ℝ, +)` нема,
тож бієкції, що переводить `+` у `·`, не існує. -/
theorem not_iso_add_nnreal_mul :
    ¬ ∃ f : ℝ → NNReal, Bijective f ∧ ∀ a b, f (a + b) = f a * f b := by
  rintro ⟨f, hf, hmul⟩
  obtain ⟨z, hz⟩ := hf.2 0
  -- f a = f ((a − z) + z) = f (a − z) · 0 = 0 для кожного a
  have h0 : ∀ a, f a = 0 := fun a ↦ by
    have := hmul (a - z) z
    rwa [sub_add_cancel, hz, mul_zero] at this
  exact absurd (hf.1 ((h0 0).trans (h0 1).symm)) zero_ne_one

/-! ### Приклад 4: паралельні перенесення -/

section Translations

variable {V : Type*} [AddCommGroup V]

/-- Паралельне перенесення `t_a : x ↦ x + a`. -/
def translate (a : V) : V → V := fun x ↦ x + a

/-- `t_a ∘ t_b = t_{a+b}`. Тут потрібна комутативність додавання векторів. -/
theorem translate_comp (a b : V) : translate a ∘ translate b = translate (a + b) := by
  funext x
  simp only [translate, comp_apply]
  abel

/-- `a ↦ t_a` ін'єктивне: `a = t_a 0`. -/
theorem translate_injective : Injective (translate : V → V → V) := fun a b h ↦ by
  simpa [translate] using congrFun h 0

end Translations

/-! ### Контрприклад: однаковий розмір, але не ізоморфні -/

/-- `ℤ/4` і група Клейна `(ℤ/2)²`: у Клейна `x + x = 0` для всіх `x`, а ізоморфізм переніс би
це твердження (воно сформульоване лише через операцію) — тоді `1 + 1 = 0` у `ℤ/4`. -/
theorem zmod4_not_iso_klein : IsEmpty (ZMod 4 ≃+ ZMod 2 × ZMod 2) := by
  constructor
  intro e
  have hK : ∀ x : ZMod 2 × ZMod 2, x + x = 0 := by decide
  have : e (1 + 1) = e 0 := by rw [map_add, hK, map_zero]
  exact absurd (e.injective this) (by decide)

end Atlas.Al0101
