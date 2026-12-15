import Mathlib

/-!
Шварц, т. 1, гл. I §4 — відношення порядку.
Нотатка: vault/analysis/01-set-theory/01.04-order/an.01.04 Order relations.md

У mathlib частковий порядок — клас `PartialOrder` (рефлексивність, транзитивність,
антисиметричність — рівно (I, 4; 1)); мажоранти — `upperBounds`, максимум — `IsGreatest`,
точна верхня грань — `IsLUB`.
-/

namespace Atlas.An0104

variable {α : Type*}

/-- Максимум єдиний (с. 23): два максимуми мажорують один одного, далі — антисиметричність. -/
theorem max_unique [PartialOrder α] {s : Set α} {a b : α}
    (ha : IsGreatest s a) (hb : IsGreatest s b) : a = b :=
  le_antisymm (hb.2 ha.1) (ha.2 hb.1)

/-- Точна верхня грань єдина (с. 24): це мінімум множини мажорант. -/
theorem lub_unique [PartialOrder α] {s : Set α} {a b : α}
    (ha : IsLUB s a) (hb : IsLUB s b) : a = b :=
  le_antisymm (ha.2 hb.1) (hb.2 ha.1)

/-- Максимум є точною верхньою гранню. -/
theorem lub_of_max [Preorder α] {s : Set α} {a : α} (h : IsGreatest s a) : IsLUB s a :=
  ⟨h.2, fun _ hb ↦ hb h.1⟩

/-- … і навпаки: точна верхня грань, що належить частині, — її максимум. -/
theorem max_of_lub_mem [Preorder α] {s : Set α} {a : α} (h : IsLUB s a) (ha : a ∈ s) :
    IsGreatest s a :=
  ⟨ha, h.1⟩

/-- Теорема 2 (с. 24): непорожня мажорована частина ℝ має точну верхню грань.
Це аксіома повноти ℝ; у mathlib вона виводиться з побудови ℝ через послідовності Коші. -/
theorem real_exists_lub {s : Set ℝ} (hne : s.Nonempty) (hbdd : BddAbove s) : ∃ b, IsLUB s b :=
  ⟨sSup s, isLUB_csSup hne hbdd⟩

/-- Теорема 2, характеризація a)–b) у формі Шварца: `b₁ ≤ x ≤ b`. -/
theorem lub_iff_approx {s : Set ℝ} {b : ℝ} :
    IsLUB s b ↔ (∀ x ∈ s, x ≤ b) ∧ ∀ b₁ < b, ∃ x ∈ s, b₁ ≤ x ∧ x ≤ b := by
  constructor
  · intro h
    refine ⟨fun x hx ↦ h.1 hx, fun b₁ hb₁ ↦ ?_⟩
    by_contra hne
    push Not at hne
    -- якщо у вікні [b₁, b] точок немає, то b₁ — мажоранта, менша за b
    have hub : b₁ ∈ upperBounds s := fun x hx ↦ by
      by_contra hlt
      push Not at hlt
      exact absurd (h.1 hx) (not_le.mpr (hne x hx hlt.le))
    exact absurd (h.2 hub) (not_le.mpr hb₁)
  · rintro ⟨hub, happ⟩
    refine ⟨hub, fun c hc ↦ ?_⟩
    by_contra hlt
    push Not at hlt
    -- мажоранта c < b: візьмемо b₁ = (c + b)/2 — у вікні знайдеться x > c, суперечність
    obtain ⟨x, hx, h1, -⟩ := happ ((c + b) / 2) (by linarith)
    have := hc hx
    linarith

/-- Без щільності форма «`b₁ ≤ x`» не характеризує sup: у ℤ для A = {0} число 1 її задовольняє,
але sup A = 0. У ℝ рятує середина `(c + b)/2` з доведення вище. -/
theorem approx_needs_density :
    ¬ IsLUB ({0} : Set ℤ) 1 ∧ (∀ x ∈ ({0} : Set ℤ), x ≤ 1) ∧
      ∀ b₁ < (1 : ℤ), ∃ x ∈ ({0} : Set ℤ), b₁ ≤ x ∧ x ≤ 1 := by
  refine ⟨fun h ↦ ?_, fun x hx ↦ ?_, fun b₁ hb ↦ ⟨0, Set.mem_singleton 0, by omega, by norm_num⟩⟩
  · have h0 : (0 : ℤ) ∈ upperBounds ({0} : Set ℤ) := fun x hx ↦ le_of_eq (Set.mem_singleton_iff.mp hx)
    have := h.2 h0
    omega
  · rw [Set.mem_singleton_iff.mp hx]
    norm_num

/-- Приклад 3° (с. 24): у 𝔓(F) sup будь-якої сім'ї — об'єднання… -/
theorem powerset_lub (S : Set (Set α)) : IsLUB S (⋃₀ S) :=
  ⟨fun _ hA ↦ Set.subset_sUnion_of_mem hA, fun _ hB ↦ Set.sUnion_subset hB⟩

/-- … а inf — перетин. Для порожньої сім'ї це ∅ і вся множина. -/
theorem powerset_glb (S : Set (Set α)) : IsGLB S (⋂₀ S) :=
  ⟨fun _ hA ↦ Set.sInter_subset_of_mem hA, fun _ hB ↦ Set.subset_sInter hB⟩

/-- (I, 4; 2): у ℝ^F sup мажорованої сім'ї — верхня обвідна f₀(x) = sup_{f∈A} f(x). -/
theorem envelope_lub {F : Type*} (A : Set (F → ℝ)) (hne : A.Nonempty)
    (hA : ∀ x, BddAbove (Set.range fun f : A ↦ (f : F → ℝ) x)) :
    IsLUB A (fun x ↦ ⨆ f : A, (f : F → ℝ) x) := by
  have : Nonempty A := hne.to_subtype
  refine ⟨fun f hf ↦ ?_, fun g hg ↦ ?_⟩
  · intro x
    exact le_ciSup (hA x) ⟨f, hf⟩
  · intro x
    exact ciSup_le fun f ↦ hg f.2 x

/-- Приклад 5° (с. 25): у (ℕ, ∣) sup двох чисел — НСК. -/
theorem lcm_is_sup (a b : ℕ) :
    a ∣ Nat.lcm a b ∧ b ∣ Nat.lcm a b ∧ ∀ c, a ∣ c → b ∣ c → Nat.lcm a b ∣ c :=
  ⟨Nat.dvd_lcm_left a b, Nat.dvd_lcm_right a b, fun _ ha hb ↦ Nat.lcm_dvd ha hb⟩

/-- Функція, що водночас зростає і спадає на повністю впорядкованій множині, стала (с. 25–26). -/
theorem mono_anti_const {β : Type*} [LinearOrder α] [PartialOrder β] {f : α → β}
    (hm : Monotone f) (ha : Antitone f) (x y : α) : f x = f y := by
  rcases le_total x y with h | h
  · exact le_antisymm (hm h) (ha h)
  · exact le_antisymm (ha h) (hm h)

/-- Строго зростаюча функція на повністю впорядкованій множині ін'єктивна. -/
theorem strictMono_injective {β : Type*} [LinearOrder α] [Preorder β] {f : α → β}
    (h : StrictMono f) : Function.Injective f :=
  h.injective

/-- Передпорядок → порядок на фактормножині (не в Шварца; зв'язок із §3): `Antisymmetrization`
ототожнює x і y, якщо x ≤ y ≤ x, і на класах ≤ стає антисиметричним. -/
abbrev quotientOrder (β : Type*) [Preorder β] : PartialOrder (Antisymmetrization β (· ≤ ·)) :=
  inferInstance

/-- Пополнена пряма (с. 26): у ℝ̄ кожна частина має точну верхню грань… -/
theorem ereal_lub (s : Set EReal) : IsLUB s (sSup s) :=
  isLUB_sSup s

/-- … і для порожньої вона дорівнює −∞ (виноска 2 на с. 26), а inf ∅ = +∞. -/
theorem ereal_sSup_empty : sSup (∅ : Set EReal) = ⊥ ∧ sInf (∅ : Set EReal) = ⊤ :=
  ⟨sSup_empty, sInf_empty⟩

end Atlas.An0104
