import Mathlib

/-!
# Шабат, ч. 1, §3. Елементарні функції

Дробово-лінійні відображення: композиція, обернене, три точки, кола, симетрія, круг і півплощина;
функція Жуковського; склеювання точок експонентою; модуль косинуса; числа з `i² = 1`.
-/

namespace Atlas.Ca0103

open Complex ComplexConjugate

/-- Теорема 3 п. 8: композиція відповідає добутку матриць. -/
theorem comp (a b c d a' b' c' d' z : ℂ) (h : c' * z + d' ≠ 0) :
    (a * ((a' * z + b') / (c' * z + d')) + b) / (c * ((a' * z + b') / (c' * z + d')) + d)
      = ((a * a' + b * c') * z + (a * b' + b * d')) / ((c * a' + d * c') * z + (c * b' + d * d')) := by
  have e (p q : ℂ) : p * ((a' * z + b') / (c' * z + d')) + q
      = ((p * a' + q * c') * z + (p * b' + q * d')) / (c' * z + d') := by
    simp only [div_eq_mul_inv]
    linear_combination -q * mul_inv_cancel₀ h
  rw [e, e, div_div_div_cancel_right₀ h]

/-- Виноска на с. 46: визначник композиції — добуток визначників. -/
theorem det_comp (a b c d a' b' c' d' : ℂ) :
    (a * a' + b * c') * (c * b' + d * d') - (a * b' + b * d') * (c * a' + d * c')
      = (a * d - b * c) * (a' * d' - b' * c') := by ring

/-- Формула (2) п. 8: обернене відображення. -/
theorem inverse (a b c d z : ℂ) (h : a * d - b * c ≠ 0) (hz : c * z + d ≠ 0) :
    (d * ((a * z + b) / (c * z + d)) - b) / (a - c * ((a * z + b) / (c * z + d))) = z := by
  have e1 : d * ((a * z + b) / (c * z + d)) - b = (a * d - b * c) * z / (c * z + d) := by
    simp only [div_eq_mul_inv]
    linear_combination b * mul_inv_cancel₀ hz
  have e2 : a - c * ((a * z + b) / (c * z + d)) = (a * d - b * c) / (c * z + d) := by
    simp only [div_eq_mul_inv]
    linear_combination -a * mul_inv_cancel₀ hz
  rw [e1, e2, div_div_div_cancel_right₀ hz, mul_div_cancel_left₀ _ h]

/-- Різниця образів; звідси похідна й незмінність подвійного відношення. -/
theorem difference (a b c d z u : ℂ) (hz : c * z + d ≠ 0) (hu : c * u + d ≠ 0) :
    (a * z + b) / (c * z + d) - (a * u + b) / (c * u + d)
      = (a * d - b * c) * (z - u) / ((c * z + d) * (c * u + d)) := by
  rw [div_sub_div _ _ hz hu]
  congr 1
  ring

/-- Єдиність у теоремі 1 п. 10: три нерухомі точки має лише тотожне відображення. -/
theorem three_fixed (a b c d x y z : ℂ) (hxy : x ≠ y) (hxz : x ≠ z) (hyz : y ≠ z)
    (h1 : a * x + b = x * (c * x + d)) (h2 : a * y + b = y * (c * y + d))
    (h3 : a * z + b = z * (c * z + d)) : c = 0 ∧ b = 0 ∧ a = d := by
  have k1 : c * (x + y) + (d - a) = 0 :=
    (mul_eq_zero.1 (show (x - y) * (c * (x + y) + (d - a)) = 0 by linear_combination h2 - h1)).resolve_left
      (sub_ne_zero.2 hxy)
  have k2 : c * (x + z) + (d - a) = 0 :=
    (mul_eq_zero.1 (show (x - z) * (c * (x + z) + (d - a)) = 0 by linear_combination h3 - h1)).resolve_left
      (sub_ne_zero.2 hxz)
  have hc : c = 0 :=
    (mul_eq_zero.1 (show (y - z) * c = 0 by linear_combination k1 - k2)).resolve_left (sub_ne_zero.2 hyz)
  subst hc
  have ha : a = d := by linear_combination -k1
  subst ha
  exact ⟨rfl, by linear_combination h1, rfl⟩

/-- (4) → (5) п. 9: при `w = 1/z` рівняння кола або прямої лишається рівнянням кола або прямої. -/
theorem circle_inversion (E G : ℝ) (F z : ℂ) (hz : z ≠ 0)
    (h : E * (z * conj z) + F * z + conj F * conj z + G = 0) :
    E + F * conj z⁻¹ + conj F * z⁻¹ + G * (z⁻¹ * conj z⁻¹) = 0 := by
  have hc : conj z ≠ 0 := (map_ne_zero _).2 hz
  rw [map_inv₀]
  field_simp
  linear_combination h

/-- (6) п. 9: симетрія відносно кола — інволюція. -/
theorem mirror_involution (c z : ℂ) (R : ℝ) (hR : R ≠ 0) (hz : z ≠ c) :
    c + R ^ 2 / conj (c + R ^ 2 / conj (z - c) - c) = z := by
  have h : z - c ≠ 0 := sub_ne_zero.2 hz
  have hR' : (R : ℂ) ≠ 0 := ofReal_ne_zero.2 hR
  simp only [add_sub_cancel_left, map_div₀, map_pow, conj_ofReal, conj_conj]
  field_simp
  ring

/-- Чому (6) п. 10 переводить круг у круг. -/
theorem disk_identity (a z : ℂ) :
    normSq (1 - conj a * z) - normSq (z - a) = (1 - normSq a) * (1 - normSq z) := by
  simp [normSq_apply]
  ring

/-- Чому (5) п. 10 переводить верхню півплощину в круг. -/
theorem half_plane_identity (a z : ℂ) :
    normSq (z - conj a) - normSq (z - a) = 4 * a.im * z.im := by
  simp [normSq_apply]
  ring

/-- (6) п. 11: функція Жуковського склеює лише `z` та `1/z`. -/
theorem zhukovsky_glue (z w : ℂ) (hz : z ≠ 0) (hw : w ≠ 0) :
    (z + 1 / z) / 2 = (w + 1 / w) / 2 ↔ z = w ∨ z * w = 1 := by
  have key : (z + 1 / z) / 2 - (w + 1 / w) / 2 = (z - w) * (z * w - 1) / (2 * (z * w)) := by
    field_simp
    ring
  rw [← sub_eq_zero, key, div_eq_zero_iff, mul_eq_zero, sub_eq_zero, sub_eq_zero]
  simp [hz, hw]

/-- (8) п. 11: у дробово-лінійних координатах функція Жуковського — піднесення до квадрата. -/
theorem zhukovsky_square (z : ℂ) (hz : z ≠ 0) :
    ((z + 1 / z) / 2 - 1) / ((z + 1 / z) / 2 + 1) = ((z - 1) / (z + 1)) ^ 2 := by
  have e1 : (z + 1 / z) / 2 - 1 = (z - 1) ^ 2 / (2 * z) := by
    field_simp
    ring
  have e2 : (z + 1 / z) / 2 + 1 = (z + 1) ^ 2 / (2 * z) := by
    field_simp
    ring
  rw [e1, e2, div_div_div_cancel_right₀ (by simpa using hz), div_pow]

/-- (8) п. 12: експонента склеює точки, що відрізняються на `2πin`. -/
theorem exp_glue (z w : ℂ) : exp z = exp w ↔ ∃ n : ℤ, z = w + n * (2 * Real.pi * I) :=
  exp_eq_exp_iff_exists_int

/-- П. 13 зі знаком «мінус»: `cos(x + iy) = cos x ch y − i sin x sh y`. -/
theorem cos_parts (x y : ℝ) :
    cos (x + y * I) = Real.cos x * Real.cosh y - Real.sin x * Real.sinh y * I := by
  rw [cos_add_mul_I]
  push_cast
  ring

/-- (4) п. 13. -/
theorem cos_modulus (x y : ℝ) :
    normSq (cos (x + y * I)) = Real.cos x ^ 2 + Real.sinh y ^ 2 := by
  have h : cos (x + y * I)
      = ⟨Real.cos x * Real.cosh y, -(Real.sin x * Real.sinh y)⟩ := by
    rw [cos_parts, mk_eq_add_mul_I]
    push_cast
    ring
  rw [h, normSq_mk]
  have h1 := Real.sin_sq_add_cos_sq x
  have h2 := Real.cosh_sq y
  linear_combination Real.cos x ^ 2 * h2 + Real.sinh y ^ 2 * h1

/-- Виноска на с. 64: комплексних нулів у синуса немає. -/
theorem sin_zeros (z : ℂ) : sin z = 0 ↔ ∃ n : ℤ, z = n * Real.pi := sin_eq_zero_iff

/-- Діаграма Сміта: пасивне навантаження (`Re z ≥ 0`) відбиває не більше, ніж отримало. -/
theorem reflection_identity (z : ℂ) : normSq (z + 1) - normSq (z - 1) = 4 * z.re := by
  simp [normSq_apply]
  ring

/-- Задача 1 б): модулі чисел з `i² = 1` перемножуються. -/
theorem split_modulus (x y u v : ℝ) :
    (x * u + y * v) ^ 2 - (x * v + y * u) ^ 2 = (x ^ 2 - y ^ 2) * (u ^ 2 - v ^ 2) := by ring

end Atlas.Ca0103
