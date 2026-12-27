import Mathlib

/-!
# al.09.06 Скінченнопороджені алгебри й афінні многовиди (Вінберг, гл. 9 §6, с. 420–431)

* теореми 1–3: `trdeg_unique`, `normalization`, `zariski_lemma`;
* теорема 5: `nullstellensatz`; пропозиція 4: `finite_components`;
* задачі нотатки: `hyperbola_shear`, `cubic_split`, `certificate`, `real_certificate`,
  `kepler_relation`.
-/

namespace Atlas.Al0906

open MvPolynomial

theorem trdeg_unique {R A : Type*} [CommRing R] [CommRing A] [Algebra R A] [Nontrivial R]
    [IsDomain A] {ι κ : Type} {x : ι → A} {y : κ → A} (hx : IsTranscendenceBasis R x)
    (hy : IsTranscendenceBasis R y) : Cardinal.mk ι = Cardinal.mk κ :=
  hx.cardinalMk_eq hy

theorem normalization (K A : Type*) [Field K] [CommRing A] [Nontrivial A] [Algebra K A]
    [Algebra.FiniteType K A] :
    ∃ s, ∃ g : MvPolynomial (Fin s) K →ₐ[K] A, Function.Injective g ∧ g.IsIntegral :=
  exists_integral_inj_algHom_of_fg K A

theorem zariski_lemma (K L : Type*) [Field K] [Field L] [Algebra K L] [Algebra.FiniteType K L] :
    Module.Finite K L :=
  finite_of_finite_type_of_isJacobsonRing K L

theorem nullstellensatz {K : Type*} [Field K] [IsAlgClosed K] {n : ℕ}
    (I : Ideal (MvPolynomial (Fin n) K)) (f : MvPolynomial (Fin n) K)
    (h : ∀ x ∈ zeroLocus K I, aeval x f = 0) : ∃ k, f ^ k ∈ I := by
  have hf : f ∈ vanishingIdeal K (zeroLocus K I) := h
  rwa [vanishingIdeal_zeroLocus_eq_radical] at hf

theorem finite_components {M : Type*} [TopologicalSpace M] [TopologicalSpace.NoetherianSpace M] :
    (irreducibleComponents M).Finite :=
  TopologicalSpace.NoetherianSpace.finite_irreducibleComponents

theorem hyperbola_shear {K : Type*} [Field K] (a u v : K) :
    (u + a * v) * v - 1 = a * v ^ 2 + u * v - 1 := by ring

theorem cubic_split {K : Type*} [Field K] (x y z : K) :
    (y = x ^ 2 ∧ x * z = y ^ 2) ↔ (x = 0 ∧ y = 0) ∨ (y = x ^ 2 ∧ z = x ^ 3) := by
  constructor
  · rintro ⟨rfl, h⟩
    have h' : x * (z - x ^ 3) = 0 := by linear_combination h
    rcases mul_eq_zero.mp h' with h0 | h1
    · exact Or.inl ⟨h0, by simp [h0]⟩
    · exact Or.inr ⟨rfl, sub_eq_zero.mp h1⟩
  · rintro (⟨rfl, rfl⟩ | ⟨rfl, rfl⟩)
    · simp
    · exact ⟨rfl, by ring⟩

theorem certificate {K : Type*} [Field K] (x y : K) :
    -2 * (x ^ 2 + y ^ 2 - 1) + (x + y + 1) * (x + y - 1) + (x - y) * (x - y) = 1 := by ring

theorem real_certificate (x y : ℝ) (h₁ : x ^ 2 + y ^ 2 = 1) (h₂ : x + y = 2) : False := by
  nlinarith [sq_nonneg (x - y), sq_nonneg (x + y - 2)]

/-- `|p × L|² = |p|²|L|²` та `q·(p × L) = |L|²` дають `|A|² = 1 + 2E|L|²`; тут `r·ρ = 1`. -/
theorem kepler_relation (p2 L2 r ρ : ℝ) (h : r * ρ = 1) :
    p2 * L2 - 2 * ρ * L2 + ρ ^ 2 * r ^ 2 = 1 + 2 * (p2 / 2 - ρ) * L2 := by
  linear_combination (r * ρ + 1) * h

end Atlas.Al0906
