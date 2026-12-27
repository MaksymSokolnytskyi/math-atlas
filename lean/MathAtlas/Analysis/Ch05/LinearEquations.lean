import Mathlib

/-!
# an.05.03 Лінійні диференціальні рівняння (Шварц, т. 2, гл. V §3, с. 37–58)

* теорема 10: лінійна комбінація розв'язків — розв'язок (`superposition`), розв'язок, нульовий в
  одній точці, нульовий скрізь (`eq_zero_of_eq_zero_at`);
* теорема 15, варіація сталих (V, 3; 31)–(33): `variation_of_constants`;
* спряжене рівняння зберігає скалярний добуток (`adjoint_pairing`);
* вронскіан рівняння другого порядку: `W' = A₁W` (`wronskian_deriv`).
-/

open scoped NNReal

namespace Atlas.An0503

variable {F : Type*} [NormedAddCommGroup F] [NormedSpace ℝ F]

/-- Теорема 10: розв'язки `y' = A(x)y` утворюють векторний простір. -/
theorem superposition {A : F →L[ℝ] F} {f g : ℝ → F} {x : ℝ} (s t : ℝ)
    (hf : HasDerivAt f (A (f x)) x) (hg : HasDerivAt g (A (g x)) x) :
    HasDerivAt (fun u => s • f u + t • g u) (A (s • f x + t • g x)) x := by
  have h := (hf.const_smul s).add (hg.const_smul t)
  rw [map_add, map_smul, map_smul]
  exact h

/-- Наслідок 1 теореми 10: розв'язок, що дорівнює нулю в одній точці, тотожно нульовий. -/
theorem eq_zero_of_eq_zero_at {A : ℝ → F →L[ℝ] F} {k : ℝ≥0} (hA : ∀ x, ‖A x‖₊ ≤ k) {f : ℝ → F}
    (hf : ∀ x, HasDerivAt f (A x (f x)) x) {x₀ : ℝ} (h0 : f x₀ = 0) : f = 0 := by
  refine ODE_solution_unique_univ (v := fun x y => A x y) (s := fun _ => Set.univ) (K := k)
    (fun x => ((A x).lipschitzWith.weaken (hA x)).lipschitzOnWith) (fun x => ⟨hf x, Set.mem_univ _⟩)
    (fun x => ⟨?_, Set.mem_univ _⟩) h0
  have h : A x ((0 : ℝ → F) x) = 0 := by simp
  rw [h]
  exact hasDerivAt_const x (0 : F)

/-- (V, 3; 31)–(33): якщо `R' = A∘R` і `R(x)C'(x) = B(x)`, то `f = R·C` розв'язує `y' = Ay + B`. -/
theorem variation_of_constants {A R : ℝ → F →L[ℝ] F} {C : ℝ → F} {c b : F} {x : ℝ}
    (hR : HasDerivAt R ((A x).comp (R x)) x) (hC : HasDerivAt C c x) (hb : R x c = b) :
    HasDerivAt (fun t => R t (C t)) (A x (R x (C x)) + b) x := by
  have h := hR.clm_apply hC
  rw [hb] at h
  exact h

/-- Спряжене рівняння `a' = −A*a`: добуток `⟨a, y⟩` сталий вздовж розв'язків. -/
theorem adjoint_pairing {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E]
    {A B : E →L[ℝ] E} (hAB : ∀ u v, inner ℝ (B u) v = inner ℝ u (A v)) {a y : ℝ → E} {x : ℝ}
    (ha : HasDerivAt a (-(B (a x))) x) (hy : HasDerivAt y (A (y x)) x) :
    HasDerivAt (fun t => inner ℝ (a t) (y t)) 0 x := by
  have h := ha.inner ℝ hy
  rw [inner_neg_left, hAB, add_neg_cancel] at h
  exact h

/-- Вронскіан `W = fg' − gf'` двох розв'язків `y'' = A₀y + A₁y'` задовольняє `W' = A₁W`. -/
theorem wronskian_deriv {f g f' g' : ℝ → ℝ} {p q x : ℝ} (hf : HasDerivAt f (f' x) x)
    (hg : HasDerivAt g (g' x) x) (hf' : HasDerivAt f' (p * f x + q * f' x) x)
    (hg' : HasDerivAt g' (p * g x + q * g' x) x) :
    HasDerivAt (fun t => f t * g' t - g t * f' t) (q * (f x * g' x - g x * f' x)) x := by
  have h := (hf.mul hg').sub (hg.mul hf')
  convert h using 1
  ring

end Atlas.An0503
