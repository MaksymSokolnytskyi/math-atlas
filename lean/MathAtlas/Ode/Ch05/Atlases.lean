import Mathlib

/-!
# Арнольд, гл. 5, §33. Диференційовні многовиди

Одна карта на компакт не можлива; переходи між картами сфери й проєктивної площини; `M₅` — це одиничні дотичні
вектори сфери; задача: рівномірність комірок на грані куба.
-/

namespace Atlas.De0533

/-- П. 3: компактний многовид не вкривається однією картою — непорожня відкрита множина в `ℝⁿ` не компактна. -/
theorem one_chart_is_not_enough {E : Type*} [NormedAddCommGroup E] [NormedSpace ℝ E] [Nontrivial E] {U : Set E}
    (ho : IsOpen U) (hc : IsCompact U) : U = ∅ := by
  have : NoncompactSpace E := NormedSpace.noncompactSpace ℝ E
  rcases isClopen_iff.1 ⟨hc.isClosed, ho⟩ with h | h
  · exact h
  · exact absurd (h ▸ hc) (noncompact_univ E)

/-- П. 3, приклад 1: перехід між стереографічними картами — інверсія; двічі — тотожне відображення. -/
theorem inversion_twice {x y : ℝ} (h : x ^ 2 + y ^ 2 ≠ 0) :
    (x / (x ^ 2 + y ^ 2)) / ((x / (x ^ 2 + y ^ 2)) ^ 2 + (y / (x ^ 2 + y ^ 2)) ^ 2) = x := by
  have e : (x / (x ^ 2 + y ^ 2)) ^ 2 + (y / (x ^ 2 + y ^ 2)) ^ 2 = 1 / (x ^ 2 + y ^ 2) := by
    field_simp
  rw [e]
  field_simp

/-- П. 3, приклад 3: перехід між афінними картами проєктивної площини теж обертає себе. -/
theorem affine_twice {a b : ℝ} (h : a ≠ 0) : 1 / (1 / a) = a ∧ b / a / (1 / a) = b := by
  constructor <;> field_simp

/-- П. 9: `z = a + ib`, `Σz² = 0`, `Σ|z|² = 2` — це пари ортонормованих векторів. -/
theorem m5_is_unit_tangent {a b : Fin 3 → ℝ} :
    ((∑ k, ((a k : ℂ) + Complex.I * b k) ^ 2 = 0) ∧ ∑ k, (a k ^ 2 + b k ^ 2) = 2) ↔
      ∑ k, a k ^ 2 = 1 ∧ ∑ k, b k ^ 2 = 1 ∧ ∑ k, a k * b k = 0 := by
  simp only [Fin.sum_univ_three, Complex.ext_iff, pow_two, Complex.add_re, Complex.add_im, Complex.mul_re,
    Complex.mul_im, Complex.I_re, Complex.I_im, Complex.ofReal_re, Complex.ofReal_im, Complex.zero_re, Complex.zero_im]
  constructor
  · rintro ⟨⟨h1, h2⟩, h3⟩
    refine ⟨?_, ?_, ?_⟩ <;> linarith
  · rintro ⟨h1, h2, h3⟩
    refine ⟨⟨?_, ?_⟩, ?_⟩ <;> linarith

/-- Задача 1: у карті з тангенсом густина площі `(1+a)(1+b)/(1+a+b)^{3/2}` (де `a = u²`, `b = v²`) не більша за 1… -/
theorem cell_upper {a b : ℝ} (ha : 0 ≤ a) (hb : 0 ≤ b) (ha1 : a ≤ 1) (hb1 : b ≤ 1) :
    ((1 + a) * (1 + b)) ^ 2 ≤ (1 + a + b) ^ 3 := by
  have p0 : 0 ≤ a * b := mul_nonneg ha hb
  have pa : a * b ≤ a := mul_le_of_le_one_right ha hb1
  have pb : a * b ≤ b := mul_le_of_le_one_left hb ha1
  have t0 : 0 ≤ a + b := add_nonneg ha hb
  have h1 : 2 * (1 + a + b) * (a * b) ≤ (1 + a + b) * (a + b) := by
    have := mul_le_mul_of_nonneg_left (by linarith : 2 * (a * b) ≤ a + b) (by linarith : 0 ≤ 1 + a + b)
    linarith
  have h2 : (a * b) * (a * b) ≤ a * b := mul_le_of_le_one_right p0 (pa.trans ha1)
  have h3 : a * b ≤ (a + b) ^ 2 := by nlinarith [sq_nonneg a, sq_nonneg b]
  have h4 : (a + b) ^ 2 ≤ (1 + a + b) * (a + b) ^ 2 := le_mul_of_one_le_left (sq_nonneg _) (by linarith)
  have e : (1 + a + b) ^ 3 - ((1 + a) * (1 + b)) ^ 2 =
      ((1 + a + b) * (a + b) - 2 * (1 + a + b) * (a * b)) + ((1 + a + b) * (a + b) ^ 2 - (a * b) * (a * b)) := by
    ring
  linarith

/-- …і не менша за `1/√2`. -/
theorem cell_lower {a b : ℝ} (ha : 0 ≤ a) (hb : 0 ≤ b) (ha1 : a ≤ 1) (hb1 : b ≤ 1) :
    (1 + a + b) ^ 3 ≤ 2 * ((1 + a) * (1 + b)) ^ 2 := by
  obtain ⟨S, hS⟩ : ∃ S, S = 1 + a + b := ⟨_, rfl⟩
  have e : (1 + a) * (1 + b) = S + a * b := by rw [hS]; ring
  have p0 : 0 ≤ a * b := mul_nonneg ha hb
  have p1 : S - 2 ≤ a * b := by nlinarith [mul_nonneg (sub_nonneg.2 ha1) (sub_nonneg.2 hb1)]
  have s1 : 1 ≤ S := by linarith
  have s3 : S ≤ 3 := by linarith
  rw [e, ← hS]
  rcases le_total S 2 with h | h
  · have h1 : S ^ 2 ≤ (S + a * b) ^ 2 := pow_le_pow_left₀ (by linarith) (by linarith) 2
    have h2 : S ^ 3 ≤ 2 * S ^ 2 := by
      have := mul_le_mul_of_nonneg_left h (sq_nonneg S)
      linarith [(by ring : S ^ 3 = S ^ 2 * S)]
    linarith
  · have h1 : (2 * S - 2) ^ 2 ≤ (S + a * b) ^ 2 := pow_le_pow_left₀ (by linarith) (by linarith) 2
    have h2 : 0 ≤ (S - 2) * (4 - (S - 3) ^ 2 + (1 : ℝ)) := by
      apply mul_nonneg (by linarith)
      nlinarith
    have e2 : 2 * (2 * S - 2) ^ 2 - S ^ 3 = (S - 2) * (4 - (S - 3) ^ 2 + (1 : ℝ)) := by ring
    linarith

end Atlas.De0533
