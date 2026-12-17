import Mathlib

/-!
# Шварц, гл. IV §8 (с. 657–664) — тензорний добуток мір

У mathlib тензорний добуток — `MeasureTheory.Measure.prod` (через міри множин, а не лінійні
форми на `𝒞(X × Y)`), тож формалізуємо відповідні висновки:
* (IV, 8; 4–5): `∫∫ u(x)v(y) d(μ ⊗ ν) = μ(u)ν(v)` (`formula5`), на прямокутниках —
  `(μ ⊗ ν)(A × B) = μ(A)ν(B)` (`rect`);
* єдиність (теорема 73): міра, що збігається з `μ(A)ν(B)` на прямокутниках, дорівнює `μ ⊗ ν`
  (`thm73_unique`);
* (IV, 8; 16): перестановка порядку інтегрування для інтегровних функцій (`swap`);
* (IV, 8; 17): `δ_a ⊗ δ_b = δ_(a,b)` (`dirac_prod`);
* (IV, 8; 19): білінійність (`add_left`, `add_right`, `smul_left`) і повна маса
  `‖μ ⊗ ν‖ = ‖μ‖‖ν‖` для мір `≥ 0` (`total_mass`);
* частина 2 (с. 664–673): теорема 77 Фубіні — Лебега (`thm77`, інтегровність перерізів
  майже всюди — `thm77_sections`), теорема 78 Фубіні — Фату (`thm78`), формула (IV, 8; 35₂)
  (`cavalieri`), наслідок 3 (`cor3`);
* частина 3 (с. 673–682): теорема 79 (`thm79`), лема про `A × Y` (`null_times_univ`),
  асоціативність (`assoc`).
-/

open MeasureTheory

namespace Atlas.An0408

variable {X Y : Type*} [MeasurableSpace X] [MeasurableSpace Y]

/-- (IV, 8; 4–5): інтеграл розкладної функції — добуток інтегралів. -/
theorem formula5 (μ : Measure X) (ν : Measure Y) [SFinite μ] [SFinite ν] (u : X → ℝ)
    (v : Y → ℝ) : ∫ z, u z.1 * v z.2 ∂(μ.prod ν) = (∫ x, u x ∂μ) * ∫ y, v y ∂ν :=
  integral_prod_mul u v

/-- Міра прямокутника: `(μ ⊗ ν)(A × B) = μ(A)ν(B)`. -/
theorem rect (μ : Measure X) (ν : Measure Y) [SFinite ν] (A : Set X) (B : Set Y) :
    μ.prod ν (A ×ˢ B) = μ A * ν B :=
  Measure.prod_prod A B

/-- Теорема 73 (єдиність) у мові множин: міра, що на вимірних прямокутниках дорівнює
`μ(A)ν(B)`, — це `μ ⊗ ν`. -/
theorem thm73_unique (μ : Measure X) (ν : Measure Y) [SigmaFinite μ] [SigmaFinite ν]
    (L : Measure (X × Y))
    (h : ∀ A B, MeasurableSet A → MeasurableSet B → L (A ×ˢ B) = μ A * ν B) :
    μ.prod ν = L :=
  Measure.prod_eq h

/-- (IV, 8; 16): порядок інтегрування можна переставити. -/
theorem swap (μ : Measure X) (ν : Measure Y) [SFinite μ] [SFinite ν] {f : X → Y → ℝ}
    (hf : Integrable (Function.uncurry f) (μ.prod ν)) :
    ∫ x, ∫ y, f x y ∂ν ∂μ = ∫ y, ∫ x, f x y ∂μ ∂ν :=
  integral_integral_swap hf

/-- (IV, 8; 17): `δ_a ⊗ δ_b = δ_(a,b)`. -/
theorem dirac_prod [MeasurableSingletonClass X] [MeasurableSingletonClass Y] (a : X) (b : Y) :
    (Measure.dirac a).prod (Measure.dirac b) = Measure.dirac (a, b) :=
  Measure.dirac_prod_dirac

/-- (IV, 8; 19): адитивність за першим множником. -/
theorem add_left (μ₁ μ₂ : Measure X) (ν : Measure Y) [SFinite μ₁] [SFinite μ₂] [SFinite ν] :
    (μ₁ + μ₂).prod ν = μ₁.prod ν + μ₂.prod ν :=
  Measure.add_prod μ₂

/-- (IV, 8; 19): адитивність за другим множником. -/
theorem add_right (μ : Measure X) (ν₁ ν₂ : Measure Y) [SFinite μ] [SFinite ν₁] [SFinite ν₂] :
    μ.prod (ν₁ + ν₂) = μ.prod ν₁ + μ.prod ν₂ :=
  Measure.prod_add ν₂

/-- (IV, 8; 19): однорідність, `hμ ⊗ ν = h(μ ⊗ ν)` для `h ≥ 0`. -/
theorem smul_left (μ : Measure X) (ν : Measure Y) [SFinite ν] (h : ENNReal) :
    (h • μ).prod ν = h • μ.prod ν :=
  Measure.prod_smul_left h

/-- (19₂) для мір `≥ 0`: повна маса добутку — добуток мас. -/
theorem total_mass (μ : Measure X) (ν : Measure Y) [SFinite ν] :
    μ.prod ν Set.univ = μ Set.univ * ν Set.univ := by
  rw [← Set.univ_prod_univ, Measure.prod_prod]

/-- Теорема 77 (Фубіні — Лебег), (IV, 8; 21). -/
theorem thm77 (μ : Measure X) (ν : Measure Y) [SFinite μ] [SFinite ν] {f : X × Y → ℝ}
    (hf : Integrable f (μ.prod ν)) : ∫ z, f z ∂(μ.prod ν) = ∫ x, ∫ y, f (x, y) ∂ν ∂μ :=
  integral_prod f hf

/-- Теорема 77: для `μ`-майже всіх `x` частинна функція `f_x` інтегровна. -/
theorem thm77_sections (μ : Measure X) (ν : Measure Y) [SFinite μ] [SFinite ν] {f : X × Y → ℝ}
    (hf : Integrable f (μ.prod ν)) : ∀ᵐ x ∂μ, Integrable (fun y => f (x, y)) ν :=
  hf.prod_right_ae

/-- Теорема 78 (Фубіні — Фату, «Тонеллі»), (IV, 8; 32): для вимірної `f ≥ 0` (значення в
`[0, ∞]`) порядок інтегрування можна переставити без жодних умов інтегровності. -/
theorem thm78 (μ : Measure X) (ν : Measure Y) [SFinite ν] {f : X × Y → ENNReal}
    (hf : AEMeasurable f (μ.prod ν)) : ∫⁻ z, f z ∂(μ.prod ν) = ∫⁻ x, ∫⁻ y, f (x, y) ∂ν ∂μ :=
  lintegral_prod f hf

/-- (IV, 8; 35₂): `(μ ⊗ ν)(A) = ∫ ν(A(x)) dμ(x)` (принцип Кавальєрі). -/
theorem cavalieri (μ : Measure X) (ν : Measure Y) [SFinite ν] {A : Set (X × Y)}
    (hA : MeasurableSet A) : μ.prod ν A = ∫⁻ x, ν (Prod.mk x ⁻¹' A) ∂μ :=
  Measure.prod_apply hA

/-- Наслідок 3: вимірна `A` має міру нуль ⇔ майже всі перерізи `A(x)` мають `ν`-міру нуль. -/
theorem cor3 (μ : Measure X) (ν : Measure Y) [SFinite ν] {A : Set (X × Y)}
    (hA : MeasurableSet A) :
    μ.prod ν A = 0 ↔ (fun x => ν (Prod.mk x ⁻¹' A)) =ᵐ[μ] 0 :=
  Measure.measure_prod_null hA

/-- Теорема 79, (IV, 8; 37): `∫∫ f(x) g(y) = (∫ f)(∫ g)` — без вимоги компактних носіїв. -/
theorem thm79 (μ : Measure X) (ν : Measure Y) [SFinite μ] [SFinite ν] (f : X → ℝ) (g : Y → ℝ) :
    ∫ z, f z.1 * g z.2 ∂(μ.prod ν) = (∫ x, f x ∂μ) * ∫ y, g y ∂ν :=
  integral_prod_mul f g

/-- Лема с. 674: `μ(A) = 0 ⇒ (μ ⊗ ν)(A × Y) = 0`, навіть якщо `ν(Y) = ∞` (тут `0 · ∞ = 0`). -/
theorem null_times_univ (μ : Measure X) (ν : Measure Y) [SFinite ν] {A : Set X} (hA : μ A = 0) :
    μ.prod ν (A ×ˢ Set.univ) = 0 := by
  rw [Measure.prod_prod, hA, zero_mul]

/-- Асоціативність тензорного добутку (с. 677): перестановка дужок `(X × Y) × Z ≃ X × (Y × Z)`
переводить `(λ ⊗ μ) ⊗ ν` в `λ ⊗ (μ ⊗ ν)`. -/
theorem assoc {Z : Type*} [MeasurableSpace Z] (l : Measure X) (μ : Measure Y) (ν : Measure Z)
    [SFinite l] [SFinite μ] [SFinite ν] :
    MeasurePreserving (MeasurableEquiv.prodAssoc) ((l.prod μ).prod ν) (l.prod (μ.prod ν)) :=
  measurePreserving_prodAssoc l μ ν

end Atlas.An0408
