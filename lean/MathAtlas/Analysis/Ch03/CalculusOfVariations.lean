import Mathlib

/-!
# Шварц, гл. III §11: варіаційне числення

Основна лема варіаційного числення (лема Хаара — дю Буа-Реймона) у формі mathlib; рівняння
Ейлера для брахістохрони виконується на циклоїді; поверхня Шерка — мінімальна (III, 11; 110);
функція Гамільтона механічної системи — енергія (III, 11; 102); тотожність Ейлера для
квадратичної кінетичної енергії (III, 11; 101); збереження енергії осцилятора.
-/

open MeasureTheory

namespace Atlas.An0311

/-- Лема Хаара (III, 11; 18), форма mathlib: локально інтегровна φ, для якої ∫ g φ = 0 при всіх
гладких g з компактним носієм, дорівнює нулю майже скрізь. -/
theorem haar_lemma {φ : ℝ → ℝ} (hφ : LocallyIntegrable φ volume)
    (h : ∀ g : ℝ → ℝ, ContDiff ℝ (⊤ : ℕ∞) g → HasCompactSupport g → ∫ x, g x • φ x = 0) :
    ∀ᵐ x, φ x = 0 :=
  ae_eq_zero_of_integral_contDiff_smul_eq_zero hφ h

/-- Брахістохрона (III, 11; 24–26): на циклоїді z − a = c(1 − cos u) похідна
x' = dx/dz = (1 − cos u)/sin u задовольняє x'²(1 − (z − a)/(2c)) = (z − a)/(2c). -/
theorem cycloid_euler (c u : ℝ) (hc : c ≠ 0) (hs : Real.sin u ≠ 0) :
    let x' := (1 - Real.cos u) / Real.sin u
    let w := c * (1 - Real.cos u) / (2 * c)
    x' ^ 2 * (1 - w) = w := by
  intro x' w
  have h := Real.sin_sq_add_cos_sq u
  simp only [x', w]
  field_simp
  nlinarith [h]

/-- Поверхня Шерка z = ln cos y − ln cos x: p = tg x, q = −tg y, r = 1 + p², s = 0,
t = −(1 + q²). Рівняння мінімальних поверхонь (III, 11; 110) виконується тотожно. -/
theorem scherk_minimal (p q : ℝ) :
    let r := 1 + p ^ 2
    let s : ℝ := 0
    let t := -(1 + q ^ 2)
    (r + t) * (1 + p ^ 2 + q ^ 2) - (r * p ^ 2 + 2 * s * p * q + t * q ^ 2) = 0 := by
  intro r s t
  simp only [r, s, t]
  ring

/-- (III, 11; 99–102) для однієї частинки: L = mv²/2 − U, p = ∂L/∂v = mv,
H = pv − L = mv²/2 + U — енергія. -/
theorem hamiltonian_is_energy (m v U : ℝ) :
    let L := m * v ^ 2 / 2 - U
    let p := m * v
    p * v - L = m * v ^ 2 / 2 + U := by
  intro L p
  simp only [L, p]
  ring

/-- Тотожність Ейлера (III, 11; 101) для квадратичної форми двох змінних:
v₁ ∂T/∂v₁ + v₂ ∂T/∂v₂ = 2T. -/
theorem euler_identity_quadratic (a b c v₁ v₂ : ℝ) :
    let T := (a * v₁ ^ 2 + 2 * b * v₁ * v₂ + c * v₂ ^ 2) / 2
    v₁ * (a * v₁ + b * v₂) + v₂ * (b * v₁ + c * v₂) = 2 * T := by
  intro T
  simp only [T]
  ring

/-- Закон збереження енергії (с. 410) для осцилятора m x'' = −k x:
похідна E = m v²/2 + k x²/2 уздовж розв'язку дорівнює нулю. -/
theorem oscillator_energy {m k : ℝ} (hm : m ≠ 0) {x v : ℝ → ℝ} {t : ℝ}
    (hx : HasDerivAt x (v t) t) (hv : HasDerivAt v (-(k / m) * x t) t) :
    HasDerivAt (fun s => m * v s ^ 2 / 2 + k * x s ^ 2 / 2) 0 t := by
  have h1 := ((hv.pow 2).const_mul m).div_const 2
  have h2 := ((hx.pow 2).const_mul k).div_const 2
  convert h1.add h2 using 1
  field_simp
  ring

end Atlas.An0311
