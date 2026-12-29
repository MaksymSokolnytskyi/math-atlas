import Mathlib

/-!
# Шабат, ч. 1, §2. Функції комплексної змінної

Відображення `z²`; похідна за напрямком; комплексна диференційовність і конформність; комплексний
потенціал; течія над перешкодою; виправлення розбалансу приймача.
-/

namespace Atlas.Ca0102

open Complex ComplexConjugate

/-- П. 5: у верхній півплощині `z ↦ z²` ін'єктивне. -/
theorem square_injective {z w : ℂ} (hz : 0 < z.im) (hw : 0 < w.im) (h : z ^ 2 = w ^ 2) : z = w := by
  rcases sq_eq_sq_iff_eq_or_eq_neg.1 h with h | h
  · exact h
  · have := congrArg Complex.im h
    simp at this
    linarith

/-- П. 5: образ верхньої півплощини не зачіпає променя `[0, ∞)`. -/
theorem square_avoids_ray {z : ℂ} (hz : 0 < z.im) : ¬ ((z ^ 2).im = 0 ∧ 0 ≤ (z ^ 2).re) := by
  rintro ⟨h, k⟩
  simp only [pow_two, mul_im, mul_re] at h k
  have hx : z.re = 0 := by
    have : z.re * z.im = 0 := by linarith
    exact (mul_eq_zero.1 this).resolve_right hz.ne'
  rw [hx] at k
  nlinarith

/-- (9)–(10): приріст `αΔz + β·conj Δz`, поділений на `Δz`, лежить на колі з центром `α` і радіусом `|β|`. -/
theorem hodograph (a b d : ℂ) (hd : d ≠ 0) : ‖(a * d + b * conj d) / d - a‖ = ‖b‖ := by
  have h : (a * d + b * conj d) / d - a = b * conj d / d := by field_simp; ring
  rw [h, norm_div, norm_mul, RCLike.norm_conj, mul_div_assoc, div_self (norm_ne_zero_iff.2 hd), mul_one]

/-- Теорема п. 6: похідна існує точно тоді, коли `f` ℝ-диференційовна і диференціал пропорційний `dz`. -/
theorem derivative_iff (f : ℂ → ℂ) (z : ℂ) :
    (∃ d, HasDerivAt f d z) ↔ ∃ L : ℂ →L[ℝ] ℂ, HasFDerivAt f L z ∧ ∃ d : ℂ, ∀ h, L h = d * h := by
  constructor
  · rintro ⟨d, hd⟩
    refine ⟨_, hd.hasFDerivAt.restrictScalars ℝ, d, fun h => ?_⟩
    simp [mul_comm]
  · rintro ⟨L, hL, d, hd⟩
    refine ⟨d, ?_⟩
    rw [hasDerivAt_iff_isLittleO]
    have := hL.isLittleO
    refine this.congr_left fun x => ?_
    rw [hd, smul_eq_mul, mul_comm]

/-- Приклад (13): `|z|²` має похідну в нулі. -/
theorem square_modulus_at_zero : HasDerivAt (fun z : ℂ => z * conj z) 0 0 := by
  rw [hasDerivAt_iff_isLittleO]
  simp only [map_zero, mul_zero, sub_zero, smul_zero]
  have h : Filter.Tendsto (fun z : ℂ => conj z) (nhds 0) (nhds 0) := by
    simpa using (Complex.continuous_conj.tendsto (0 : ℂ))
  have := (Asymptotics.isBigO_refl (fun z : ℂ => z) (nhds 0)).mul_isLittleO ((Asymptotics.isLittleO_one_iff ℂ).2 h)
  simpa using this

/-- П. 7: дотичне відображення `αz + βz̄` зберігає прямий кут і рівність довжин векторів `1`, `i` лише при `αβ̄ = 0`. -/
theorem conformal_iff (a b : ℂ) :
    ((conj (a + b) * (I * (a - b))).re = 0 ∧ normSq (a + b) = normSq (I * (a - b))) ↔ a = 0 ∨ b = 0 := by
  have key : a * conj b = 0 ↔ a = 0 ∨ b = 0 := by simp
  rw [← key]
  constructor
  · rintro ⟨h, k⟩
    simp [normSq_apply, mul_re, mul_im] at h k
    apply Complex.ext <;> simp [mul_re, mul_im] <;> nlinarith
  · intro h
    have h1 := congrArg Complex.re h
    have h2 := congrArg Complex.im h
    simp [mul_re, mul_im] at h1 h2
    constructor <;> simp [normSq_apply, mul_re, mul_im] <;> nlinarith

/-- (3): якобіан дотичного відображення. -/
theorem jacobian (a b : ℂ) :
    (a + b).re * (I * (a - b)).im - (a + b).im * (I * (a - b)).re = normSq a - normSq b := by
  simp [normSq_apply, mul_re, mul_im]; ring

/-- (12)–(13): уздовж поля `V = (φ_x, φ_y)`, `ψ_x = -V₂`, `ψ_y = V₁`, функція течії стала, а `φ` не спадає. -/
theorem stream_constant (v w : ℝ) : (-w) * v + v * w = 0 ∧ 0 ≤ v * v + w * w :=
  ⟨by ring, add_nonneg (mul_self_nonneg v) (mul_self_nonneg w)⟩

/-- (18): рівняння лінії течії над перешкодою. -/
theorem streamline {x y p s h : ℝ} (hs : 0 < s) (h1 : p ^ 2 - s ^ 2 = x ^ 2 - y ^ 2 + h ^ 2) (h2 : p * s = x * y) :
    y ^ 2 = s ^ 2 * (1 + h ^ 2 / (x ^ 2 + s ^ 2)) := by
  have hp : p = x * y / s := by field_simp; linarith
  have hd : x ^ 2 + s ^ 2 ≠ 0 := by positivity
  rw [hp] at h1
  field_simp at h1 ⊢
  linarith

/-- Задача 1: `y − cȳ` з `c = β/ᾱ` прибирає дзеркальну частину. -/
theorem unmix (a b x : ℂ) (ha : a ≠ 0) :
    (a * x + b * conj x) - b / conj a * conj (a * x + b * conj x) = (a - b * conj b / conj a) * x := by
  have h : conj a ≠ 0 := by simpa using ha
  simp only [map_add, map_mul, Complex.conj_conj]
  field_simp
  ring

/-- Задача 3: градієнт на виході `H/(πs)` не перевищує `i/k` точно тоді, коли `s ≥ kH/(πi)`. -/
theorem pile_depth {H s i k : ℝ} (hs : 0 < s) (hi : 0 < i) (hk : 0 < k) :
    H / (Real.pi * s) ≤ i / k ↔ k * H / (Real.pi * i) ≤ s := by
  have := Real.pi_pos
  rw [div_le_div_iff₀ (by positivity) hk, div_le_iff₀ (by positivity)]
  constructor <;> intro h <;> nlinarith

end Atlas.Ca0102
