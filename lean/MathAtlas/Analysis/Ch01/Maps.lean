import Mathlib

/-!
Шварц, т. 1, гл. I §2 — відображення, функції.
Нотатка: vault/analysis/01-set-theory/01.02-maps/an.01.02 Maps. Functions.md
-/

namespace Atlas.An0102

open Function

variable {E F G : Type*} (f : E → F)

/-- Образ зберігає об'єднання (I, 2; 1). -/
theorem image_union' (A B : Set E) : f '' (A ∪ B) = f '' A ∪ f '' B := by
  ext y
  constructor
  · rintro ⟨x, hx | hx, rfl⟩
    · exact Or.inl ⟨x, hx, rfl⟩
    · exact Or.inr ⟨x, hx, rfl⟩
  · rintro (⟨x, hx, rfl⟩ | ⟨x, hx, rfl⟩)
    · exact ⟨x, Or.inl hx, rfl⟩
    · exact ⟨x, Or.inr hx, rfl⟩

/-- Образ перетину — лише включення (I, 2; 2). -/
theorem image_inter_subset' (A B : Set E) : f '' (A ∩ B) ⊆ f '' A ∩ f '' B := by
  rintro y ⟨x, ⟨hA, hB⟩, rfl⟩
  exact ⟨⟨x, hA, rfl⟩, ⟨x, hB, rfl⟩⟩

/-- Точна умова: образ комутує з перетином ⟺ f ін'єктивне (не в Шварца). -/
theorem image_inter_iff_injective :
    (∀ A B : Set E, f '' (A ∩ B) = f '' A ∩ f '' B) ↔ Injective f := by
  constructor
  · intro h x x' hfx
    -- A = {x}, B = {x'}: точка f x лежить в f(A) ∩ f(B), отже і в f(A ∩ B)
    have hy : f x ∈ f '' {x} ∩ f '' {x'} :=
      ⟨⟨x, Set.mem_singleton x, rfl⟩, ⟨x', Set.mem_singleton x', hfx.symm⟩⟩
    rw [← h] at hy
    obtain ⟨z, ⟨hz, hz'⟩, -⟩ := hy
    exact (Set.mem_singleton_iff.mp hz).symm.trans (Set.mem_singleton_iff.mp hz')
  · intro hf A B
    exact Set.image_inter hf

/-! Прообраз зберігає все (I, 2; 3). Усі три доведення — `rfl`: належність до прообразу —
це підстановка `f x` в умову, і логічні зв'язки з нею комутують «за означенням». -/

theorem preimage_union' (A B : Set F) : f ⁻¹' (A ∪ B) = f ⁻¹' A ∪ f ⁻¹' B := rfl
theorem preimage_inter' (A B : Set F) : f ⁻¹' (A ∩ B) = f ⁻¹' A ∩ f ⁻¹' B := rfl
theorem preimage_compl' (A : Set F) : f ⁻¹' Aᶜ = (f ⁻¹' A)ᶜ := rfl

/-- Образ прообразу: f(f⁻¹(B)) = B ∩ f(E). -/
theorem image_preimage' (B : Set F) : f '' (f ⁻¹' B) = B ∩ Set.range f := by
  ext y
  constructor
  · rintro ⟨x, hx, rfl⟩
    exact ⟨hx, x, rfl⟩
  · rintro ⟨hy, x, rfl⟩
    exact ⟨x, hy, rfl⟩

/-- Прообраз композиції обертає порядок: (g ∘ f)⁻¹ = f⁻¹ ∘ g⁻¹. -/
theorem preimage_comp' (g : F → G) (C : Set G) : (g ∘ f) ⁻¹' C = f ⁻¹' (g ⁻¹' C) := rfl

/-- Ліве обернене існує ⟺ f ін'єктивне (E ≠ ∅). -/
theorem exists_leftInverse_iff [Nonempty E] : (∃ g : F → E, ∀ x, g (f x) = x) ↔ Injective f := by
  constructor
  · rintro ⟨g, hg⟩ x x' h
    -- застосовуємо g до рівності f x = f x'
    rw [← hg x, ← hg x', h]
  · intro hf
    exact ⟨invFun f, leftInverse_invFun hf⟩

/-- Праве обернене існує ⟺ f сюр'єктивне. Напрям ⇐ — це рівно аксіома вибору:
`Classical.choose` вибирає точку з кожного шару f⁻¹({y}). `#print axioms` показує `Classical.choice`. -/
theorem exists_rightInverse_iff : (∃ s : F → E, ∀ y, f (s y) = y) ↔ Surjective f := by
  constructor
  · rintro ⟨s, hs⟩ y
    exact ⟨s y, hs y⟩
  · intro hf
    exact ⟨fun y ↦ Classical.choose (hf y), fun y ↦ Classical.choose_spec (hf y)⟩

/-- Заміна змінних контраваріантна: (u ∘ w)* f = w* (u* f). -/
theorem pullback_contravariant {E₁ E₂ : Type*} (u : E₁ → E) (w : E₂ → E₁) :
    f ∘ (u ∘ w) = (f ∘ u) ∘ w := rfl

end Atlas.An0102
