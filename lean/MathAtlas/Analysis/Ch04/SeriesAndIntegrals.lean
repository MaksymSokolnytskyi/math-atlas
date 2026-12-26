import Mathlib

/-!
# an.04.11 Функції, задані рядами або інтегралами (Шварц, гл. IV §11, с. 777–810)

* теорема 111 — границя похідних (`thm111`), лише диференційовність; ряди: (IV, 11; 13) (`eq13`);
* контрприклад (IV, 11; 2)–(3): похідна `e^{in²x}/n` має модуль `n` (`eq3`);
* теорема 112, наслідок — логарифмічна похідна нескінченного добутку (`cor112`);
* зауваження 5°: функція з нульовою логарифмічною похідною стала (`log_deriv_const`);
* теорема 114 (`thm114`), теорема 115 (`thm115`) — мажоранта Лебега;
* (IV, 11; 58)–(59): `(π/2 − arctg x)' = −1/(1 + x²)` (`eq58`);
* теорема 119 при `N = 1`, `k = 1` — подільність на `x` (`thm119_one`).
-/

namespace Atlas.An0411

open MeasureTheory Filter Topology Set

/-- (IV, 11; 2)–(3): `‖f_n'(x)‖ = n`, хоча `‖f_n‖ = 1/n`. -/
theorem eq3 (n : ℕ) (hn : n ≠ 0) (x : ℝ) :
    ‖deriv (fun y : ℝ => Complex.exp (Complex.I * n ^ 2 * y) / n) x‖ = n := by
  have h : HasDerivAt (fun y : ℝ => Complex.exp (Complex.I * n ^ 2 * y) / n)
      (Complex.exp (Complex.I * n ^ 2 * x) * (Complex.I * n ^ 2 * 1) / n) x :=
    ((Complex.ofRealCLM.hasDerivAt (x := x)).const_mul (Complex.I * (n : ℂ) ^ 2)).cexp.div_const _
  have hn' : (n : ℝ) ≠ 0 := by exact_mod_cast hn
  have he : ‖Complex.exp (Complex.I * n ^ 2 * x)‖ = 1 := by
    have : Complex.I * (n : ℂ) ^ 2 * x = ((n ^ 2 * x : ℝ) : ℂ) * Complex.I := by push_cast; ring
    rw [this, Complex.norm_exp_ofReal_mul_I]
  rw [h.deriv, norm_div, norm_mul, he]
  simp only [mul_one, norm_mul, Complex.norm_I, norm_pow, Complex.norm_natCast, one_mul]
  field_simp

/-- Теорема 111 (диференційовність границі). -/
theorem thm111 {E F : Type*} [NormedAddCommGroup E] [NormedSpace ℝ E] [NormedAddCommGroup F]
    [NormedSpace ℝ F] {Ω : Set E} (hΩ : IsOpen Ω) {f : ℕ → E → F} {f' : ℕ → E → E →L[ℝ] F}
    {φ : E → F} {g : E → E →L[ℝ] F} (hg : TendstoLocallyUniformlyOn f' g atTop Ω)
    (hf : ∀ n, ∀ x ∈ Ω, HasFDerivAt (f n) (f' n x) x)
    (hφ : ∀ x ∈ Ω, Tendsto (fun n => f n x) atTop (𝓝 (φ x))) {a : E} (ha : a ∈ Ω) :
    HasFDerivAt φ (g a) a :=
  hasFDerivAt_of_tendstoLocallyUniformlyOn hΩ hg hf hφ ha

/-- (IV, 11; 13): почленне диференціювання нормально збіжного ряду похідних. -/
theorem eq13 {F : Type*} [NormedAddCommGroup F] [NormedSpace ℝ F] [CompleteSpace F]
    {u u' : ℕ → ℝ → F} {c : ℕ → ℝ} (hc : Summable c) (hu : ∀ n x, HasDerivAt (u n) (u' n x) x)
    (hb : ∀ n x, ‖u' n x‖ ≤ c n) {a : ℝ} (ha : Summable fun n => u n a) (x : ℝ) :
    HasDerivAt (fun y => ∑' n, u n y) (∑' n, u' n x) x :=
  hasDerivAt_tsum hc hu hb ha x

/-- Наслідок теореми 112 для голоморфних множників. -/
theorem cor112 {s : Set ℂ} (hs : IsOpen s) {x : ℂ} (hx : x ∈ s) {u : ℕ → ℂ → ℂ}
    (h0 : ∀ n, u n x ≠ 0) (hd : ∀ n, DifferentiableOn ℂ (u n) s)
    (hm : Summable fun n => logDeriv (u n) x) (hp : MultipliableLocallyUniformlyOn u s)
    (hne : ∏' n, u n x ≠ 0) :
    logDeriv (∏' n, u n ·) x = ∑' n, logDeriv (u n) x :=
  logDeriv_tprod_eq_tsum hs hx h0 hd hm hp hne

/-- Зауваження 3°: на прямій функція з `f' = 0` стала; тут — для `f'/f = 0`. -/
theorem log_deriv_const {f : ℝ → ℂ} (hf : Differentiable ℝ f) (h0 : ∀ x, f x ≠ 0)
    (h : ∀ x, deriv f x / f x = 0) (x y : ℝ) : f x = f y :=
  is_const_of_deriv_eq_zero hf
    (fun t => (div_eq_zero_iff.mp (h t)).resolve_right (h0 t)) x y

/-- Теорема 114. -/
theorem thm114 {X T F : Type*} [TopologicalSpace X] [FirstCountableTopology X] [MeasurableSpace T]
    {μ : Measure T} [NormedAddCommGroup F] [NormedSpace ℝ F] {h : X → T → F} {a : X} {k : T → ℝ}
    (hm : ∀ᶠ x in 𝓝 a, AEStronglyMeasurable (h x) μ)
    (hk : ∀ᶠ x in 𝓝 a, ∀ᵐ t ∂μ, ‖h x t‖ ≤ k t) (hki : Integrable k μ)
    (hc : ∀ᵐ t ∂μ, ContinuousAt (fun x => h x t) a) :
    ContinuousAt (fun x => ∫ t, h x t ∂μ) a :=
  continuousAt_of_dominated hm hk hki hc

/-- Теорема 115 в одній змінній. -/
theorem thm115 {T F : Type*} [MeasurableSpace T] {μ : Measure T} [NormedAddCommGroup F]
    [NormedSpace ℝ F] {h h' : ℝ → T → F} {a : ℝ} {k : T → ℝ} {V : Set ℝ} (hV : V ∈ 𝓝 a)
    (hm : ∀ᶠ x in 𝓝 a, AEStronglyMeasurable (h x) μ) (hi : Integrable (h a) μ)
    (hm' : AEStronglyMeasurable (h' a) μ) (hk : ∀ᵐ t ∂μ, ∀ x ∈ V, ‖h' x t‖ ≤ k t)
    (hki : Integrable k μ) (hd : ∀ᵐ t ∂μ, ∀ x ∈ V, HasDerivAt (fun y => h y t) (h' x t) x) :
    HasDerivAt (fun x => ∫ t, h x t ∂μ) (∫ t, h' a t ∂μ) a :=
  (hasDerivAt_integral_of_dominated_loc_of_deriv_le hV hm hi hm' hk hki hd).2

/-- (IV, 11; 58)–(59). -/
theorem eq58 (x : ℝ) :
    HasDerivAt (fun y => Real.pi / 2 - Real.arctan y) (-(1 / (1 + x ^ 2))) x :=
  (Real.hasDerivAt_arctan x).const_sub _

/-- Теорема 119 при `N = 1`, `k = 1`: `U ∈ C¹`, `U(0) = 0` ⇒ `U(x) = x ∫₀¹ U'(tx) dt`. -/
theorem thm119_one {F : Type*} [NormedAddCommGroup F] [NormedSpace ℝ F] [CompleteSpace F]
    {U U' : ℝ → F} (hU : ∀ x, HasDerivAt U (U' x) x) (hc : Continuous U') (h0 : U 0 = 0) (x : ℝ) :
    U x = x • ∫ t in (0 : ℝ)..1, U' (t * x) := by
  have h1 : ∀ t ∈ uIcc (0 : ℝ) 1, HasDerivAt (fun s => U (s * x)) (x • U' (t * x)) t := by
    intro t _
    have h2 : HasDerivAt (fun s : ℝ => s * x) x t := by simpa using (hasDerivAt_id t).mul_const x
    exact (hU (t * x)).scomp t h2
  have h3 := intervalIntegral.integral_eq_sub_of_hasDerivAt h1
    ((continuous_const.smul (hc.comp (by fun_prop))).intervalIntegrable 0 1)
  rw [intervalIntegral.integral_smul] at h3
  simpa [h0] using h3.symm

end Atlas.An0411
