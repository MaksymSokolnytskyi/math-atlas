import Mathlib

/-!
Вінберг, «Курс алгебры», гл. 1 §4 — поле комплексних чисел.
Нотатка: vault/algebra/01-structures/01.04-complex-numbers/al.01.04 The field of complex numbers.md

У mathlib `ℂ` побудовано саме як пари `⟨re, im⟩` дійсних чисел з операціями (1), (2) Вінберга;
`starRingEnd ℂ` — комплексне спряження.
-/

namespace Atlas.Al0104

open Complex ComplexConjugate

/-- С. 22: якщо `i² = -1`, то всі `a + bi` різні — запис у алгебраїчній формі єдиний. -/
theorem algebraic_form_unique {a₁ b₁ a₂ b₂ : ℝ} (h : (a₁ : ℂ) + b₁ * I = a₂ + b₂ * I) :
    a₁ = a₂ ∧ b₁ = b₂ := by
  simpa [Complex.ext_iff] using h

/-- Формула (2): добуток в алгебраїчній формі. -/
theorem mul_formula (a₁ b₁ a₂ b₂ : ℝ) :
    ((a₁ : ℂ) + b₁ * I) * (a₂ + b₂ * I) = (a₁ * a₂ - b₁ * b₂ : ℝ) + (a₁ * b₂ + b₁ * a₂ : ℝ) * I := by
  apply Complex.ext <;> simp

/-- Формула (4): обернений елемент `(a + bi)⁻¹ = a/(a²+b²) − b/(a²+b²) i`. -/
theorem inv_formula (z : ℂ) : z⁻¹ = conj z * ((normSq z)⁻¹ : ℝ) :=
  Complex.inv_def z

/-- Спряження — інволюція: `c̄̄ = c`. -/
theorem conj_involutive (c : ℂ) : conj (conj c) = c :=
  Complex.conj_conj c

/-- Формула (5): `c + c̄ = 2 Re c`. -/
theorem add_conj (c : ℂ) : c + conj c = (2 * c.re : ℝ) :=
  Complex.add_conj c

/-- Формула (5): `c c̄ = a² + b²`. -/
theorem mul_conj (c : ℂ) : c * conj c = (c.re * c.re + c.im * c.im : ℝ) := by
  rw [Complex.mul_conj, Complex.normSq_apply]

/-- Дійсні числа — нерухомі точки спряження. -/
theorem real_iff_conj (c : ℂ) : conj c = c ↔ ∃ r : ℝ, c = r :=
  Complex.conj_eq_iff_real

/-- Модуль мультиплікативний: при множенні модулі перемножуються. -/
theorem norm_mul (z w : ℂ) : ‖z * w‖ = ‖z‖ * ‖w‖ :=
  Complex.norm_mul z w

/-- Формула Муавра. -/
theorem de_moivre (n : ℕ) (φ : ℂ) : (cos φ + sin φ * I) ^ n = cos (n * φ) + sin (n * φ) * I :=
  Complex.cos_add_sin_mul_I_pow n φ

/-- Коренів `n`-го степеня з одиниці рівно `n` (вершини правильного `n`-кутника). -/
theorem card_roots_of_unity (n : ℕ) [NeZero n] : Nat.card (rootsOfUnity n ℂ) = n :=
  Complex.card_rootsOfUnity n

/-- `e^{2πi/n}` — первісний корінь `n`-го степеня з одиниці. -/
theorem primitive_root (n : ℕ) (hn : n ≠ 0) : IsPrimitiveRoot (exp (2 * Real.pi * I / n)) n :=
  Complex.isPrimitiveRoot_exp n hn

/-- Сума всіх коренів `n`-го степеня з одиниці (`n > 1`) дорівнює нулю. -/
theorem sum_roots_of_unity {n : ℕ} (hn : 1 < n) :
    ∑ k ∈ Finset.range n, exp (2 * Real.pi * I / n) ^ k = 0 :=
  (Complex.isPrimitiveRoot_exp n (by omega)).geom_sum_eq_zero hn

/-- У `ℝ` немає квадратного кореня з `−1` — причина розширення до `ℂ`. -/
theorem no_real_sqrt_neg_one (x : ℝ) : x ^ 2 ≠ -1 := by
  nlinarith [sq_nonneg x]

/-- Зауваження 1: поле `ℝ` має лише тотожний автоморфізм. -/
theorem real_automorphism_unique (f : ℝ →+* ℝ) : f = RingHom.id ℝ :=
  Subsingleton.elim f _

/-- На відміну від `ℝ`: неперервні автоморфізми `ℂ` — тотожний і спряження. -/
theorem complex_continuous_automorphisms {f : ℂ →+* ℂ} (hf : Continuous f) :
    f = RingHom.id ℂ ∨ f = starRingEnd ℂ :=
  Complex.ringHom_eq_id_or_conj_of_continuous hf

/-- Тотожність Брахмагупти–Фібоначчі: `|z|²|w|² = |zw|²` у координатах. -/
theorem two_squares (a b c d : ℤ) :
    (a ^ 2 + b ^ 2) * (c ^ 2 + d ^ 2) = (a * c - b * d) ^ 2 + (a * d + b * c) ^ 2 := by
  ring

end Atlas.Al0104
