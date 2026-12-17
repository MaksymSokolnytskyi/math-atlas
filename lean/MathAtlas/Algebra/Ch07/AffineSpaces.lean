import Mathlib

/-!
# Вінберг, гл. 7 §1 — афінні простори

* аксіоми означення 1 у mathlib — `AddTorsor V S`; рівність `pq + qr = pr` (`chasles`);
* теорема 1: через `k + 1` точку проходить площина розмірності `≤ k` (`thm1`);
* теорема 3: `P₁ ∩ P₂ ≠ ∅ ⇔ p₁p₂ ∈ U₁ + U₂` (`thm3`) і `P₁ ∩ P₂ = p₀ + (U₁ ∩ U₂)` (`thm3_inter`);
* барицентрична комбінація не залежить від початку відліку (`bary_origin`, `bary_indep`);
* ключова тотожність доведення теореми 4 (`thm4_identity`).
-/

namespace Atlas.Al0701

variable {K V : Type*} [Field K] [AddCommGroup V] [Module K V]

/-- `pq + qr = pr` (с. 277); у mathlib вектор `pq` — це `q -ᵥ p`. -/
theorem chasles {S : Type*} [AddTorsor V S] (p q r : S) : (q -ᵥ p) + (r -ᵥ q) = r -ᵥ p := by
  rw [add_comm, vsub_add_vsub_cancel]

/-- Теорема 1 (с. 279): площина `aff{p₀, …, pₖ}` має розмірність `≤ k`. -/
theorem thm1 {S : Type*} [AddTorsor V S] {k : ℕ} (p : Fin (k + 1) → S) :
    Module.finrank K (vectorSpan K (Set.range p)) ≤ k :=
  finrank_vectorSpan_range_le K p (Fintype.card_fin _)

/-- Теорема 3 (с. 280) у векторизованій моделі: площини `pᵢ + Uᵢ` перетинаються тоді й лише
тоді, коли `p₂ − p₁ ∈ U₁ + U₂`. -/
theorem thm3 (p₁ p₂ : V) (U₁ U₂ : Submodule K V) :
    (∃ x, x - p₁ ∈ U₁ ∧ x - p₂ ∈ U₂) ↔ p₂ - p₁ ∈ U₁ ⊔ U₂ := by
  constructor
  · rintro ⟨x, h1, h2⟩
    have e : p₂ - p₁ = (x - p₁) + -(x - p₂) := by abel
    rw [e]
    exact Submodule.add_mem_sup h1 (U₂.neg_mem h2)
  · intro h
    obtain ⟨u₁, hu₁, u₂, hu₂, hsum⟩ := Submodule.mem_sup.mp h
    refine ⟨p₁ + u₁, by simpa using hu₁, ?_⟩
    have e : p₁ + u₁ - p₂ = -u₂ := by
      rw [eq_sub_iff_add_eq] at hsum
      rw [← hsum]
      abel
    rw [e]
    exact U₂.neg_mem hu₂

/-- `P₁ ∩ P₂ = p₀ + (U₁ ∩ U₂)` для спільної точки `p₀` (с. 280). -/
theorem thm3_inter (p₀ p₁ p₂ x : V) (U₁ U₂ : Submodule K V) (h₁ : p₀ - p₁ ∈ U₁)
    (h₂ : p₀ - p₂ ∈ U₂) : (x - p₁ ∈ U₁ ∧ x - p₂ ∈ U₂) ↔ x - p₀ ∈ U₁ ⊓ U₂ := by
  have e₁ : x - p₁ = (x - p₀) + (p₀ - p₁) := by abel
  have e₂ : x - p₂ = (x - p₀) + (p₀ - p₂) := by abel
  rw [Submodule.mem_inf, e₁, e₂, U₁.add_mem_iff_left h₁, U₂.add_mem_iff_left h₂]

/-- Барицентрична комбінація (с. 280–281): при `Σλᵢ = 1` маємо `o + Σ λᵢ·(pᵢ − o) = Σ λᵢpᵢ`. -/
theorem bary_origin {ι : Type*} (s : Finset ι) (w : ι → K) (p : ι → V)
    (hw : ∑ i ∈ s, w i = 1) (o : V) : o + ∑ i ∈ s, w i • (p i - o) = ∑ i ∈ s, w i • p i := by
  simp only [smul_sub, Finset.sum_sub_distrib, ← Finset.sum_smul, hw, one_smul]
  abel

/-- … отже, вона не залежить від вибору початку `o`. -/
theorem bary_indep {ι : Type*} (s : Finset ι) (w : ι → K) (p : ι → V)
    (hw : ∑ i ∈ s, w i = 1) (o o' : V) :
    o + ∑ i ∈ s, w i • (p i - o) = o' + ∑ i ∈ s, w i • (p i - o') := by
  rw [bary_origin s w p hw o, bary_origin s w p hw o']

/-- Теорема 4 (с. 282): `p = (1/λ)p₁ + ((λ−1)/λ)p₂ = p₀ + u₁ + u₂`, де `p₁ = p₀ + λu₁`,
`p₂ = p₀ + (λ/(λ−1))u₂`, `λ ∉ {0, 1}`. -/
theorem thm4_identity (p₀ u₁ u₂ : V) (l : K) (h0 : l ≠ 0) (h1 : l ≠ 1) :
    l⁻¹ • (p₀ + l • u₁) + ((l - 1) / l) • (p₀ + (l / (l - 1)) • u₂) = p₀ + u₁ + u₂ := by
  have h1' : l - 1 ≠ 0 := sub_ne_zero.mpr h1
  have c1 : l⁻¹ * l = 1 := inv_mul_cancel₀ h0
  have c2 : (l - 1) / l * (l / (l - 1)) = 1 := by field_simp
  have c3 : l⁻¹ + (l - 1) / l = 1 := by field_simp; ring
  simp only [smul_add, smul_smul, c1, c2, one_smul]
  calc l⁻¹ • p₀ + u₁ + (((l - 1) / l) • p₀ + u₂)
      = (l⁻¹ + (l - 1) / l) • p₀ + u₁ + u₂ := by rw [add_smul]; abel
    _ = p₀ + u₁ + u₂ := by rw [c3, one_smul]

end Atlas.Al0701
