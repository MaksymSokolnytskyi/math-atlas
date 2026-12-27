import Mathlib

/-!
# an.07.03 Наслідки другої інтегральної формули Коші (Шварц, т. 2, гл. VII §3, с. 343–372)

* теорема 10 і наслідок 5 (оцінки Коші); теорема 11 (аналітичність);
* наслідок 6 теореми 12 (принцип максимуму); теореми 13 (Ліувілль), 14 (Гельфанд), 15 (Вейєрштрасс);
* задачі: ключова тотожність у задачі Кеплера; оцінка степеня матриці.
-/

open Complex Metric Filter Topology

namespace Atlas.An0703

variable {F : Type*} [NormedAddCommGroup F] [NormedSpace ℂ F]

/-- Теорема 10: один раз `ℂ`-диференційовна на відкритій множині — нескінченно диференційовна. -/
theorem smooth [CompleteSpace F] {f : ℂ → F} {s : Set ℂ} (hs : IsOpen s)
    (hf : DifferentiableOn ℂ f s) (n : ℕ) : ContDiffOn ℂ n f s :=
  hf.contDiffOn hs

/-- Наслідок 5: нерівності Коші. -/
theorem cauchy_estimate [CompleteSpace F] {f : ℂ → F} {a : ℂ} {r M : ℝ} (n : ℕ) (hr : 0 < r)
    (hf : DiffContOnCl ℂ f (ball a r)) (hM : ∀ z ∈ sphere a r, ‖f z‖ ≤ M) :
    ‖iteratedDeriv n f a‖ ≤ n.factorial * M / r ^ n :=
  norm_iteratedDeriv_le_of_forall_mem_sphere_norm_le n hr hf hM

/-- Теорема 11: голоморфна функція аналітична. -/
theorem analytic [CompleteSpace F] {f : ℂ → F} {s : Set ℂ} {a : ℂ}
    (hf : DifferentiableOn ℂ f s) (hs : s ∈ 𝓝 a) : AnalyticAt ℂ f a :=
  hf.analyticAt hs

/-- Наслідок 6 теореми 12: найбільша норма — на межі. -/
theorem maximum {f : ℂ → F} {U : Set ℂ} (hU : Bornology.IsBounded U) (hf : DiffContOnCl ℂ f U)
    {C : ℝ} (hC : ∀ z ∈ frontier U, ‖f z‖ ≤ C) {z : ℂ} (hz : z ∈ closure U) : ‖f z‖ ≤ C :=
  norm_le_of_forall_mem_frontier_norm_le hU hf hC hz

/-- Теорема 13 (Ліувілль). -/
theorem liouville {f : ℂ → F} (hf : Differentiable ℂ f)
    (hb : Bornology.IsBounded (Set.range f)) : ∃ c, ∀ z, f z = c :=
  hf.exists_const_forall_eq_of_bounded hb

/-- Теорема 14 (Гельфанд): спектр непорожній і компактний. -/
theorem gelfand {A : Type*} [NormedRing A] [NormedAlgebra ℂ A] [CompleteSpace A] [Nontrivial A]
    (u : A) : (spectrum ℂ u).Nonempty ∧ IsCompact (spectrum ℂ u) :=
  ⟨spectrum.nonempty u, spectrum.isCompact (𝕜 := ℂ) u⟩

/-- Теорема 15 (Вейєрштрасс): локально рівномірна границя голоморфних функцій голоморфна. -/
theorem weierstrass [CompleteSpace F] {f : ℕ → ℂ → F} {g : ℂ → F} {U : Set ℂ} (hU : IsOpen U)
    (h : TendstoLocallyUniformlyOn f g atTop U) (hf : ∀ n, DifferentiableOn ℂ (f n) U) :
    DifferentiableOn ℂ g U :=
  h.differentiableOn (Eventually.of_forall hf) hU

/-- Задача 1: `|cos(x + iy)|² = (cos 2x + ch 2y)/2`. -/
theorem cos_modulus (x y : ℝ) :
    Real.cos x ^ 2 * Real.cosh y ^ 2 + Real.sin x ^ 2 * Real.sinh y ^ 2 =
      (Real.cos (2 * x) + Real.cosh (2 * y)) / 2 := by
  have h1 := Real.sin_sq_add_cos_sq x
  have h2 := Real.cosh_sq y
  rw [Real.cos_two_mul, Real.cosh_two_mul, h2]
  linear_combination Real.sinh y ^ 2 * h1

/-- Задача 4, крок 2: `(1 + 1/(n+1))^(n+1) ≤ e`. -/
theorem below_e (n : ℕ) : (1 + 1 / ((n : ℝ) + 1)) ^ (n + 1) ≤ Real.exp 1 := by
  have h : (0 : ℝ) < n + 1 := by positivity
  have h1 := Real.add_one_le_exp (1 / ((n : ℝ) + 1))
  calc (1 + 1 / ((n : ℝ) + 1)) ^ (n + 1) ≤ Real.exp (1 / ((n : ℝ) + 1)) ^ (n + 1) := by
        gcongr
        linarith
    _ = Real.exp 1 := by
        rw [← Real.exp_natCast_mul]
        congr 1
        push_cast
        field_simp

end Atlas.An0703
