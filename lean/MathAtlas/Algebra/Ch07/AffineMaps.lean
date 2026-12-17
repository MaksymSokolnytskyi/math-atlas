import Mathlib

/-!
# Вінберг, гл. 7 §2 — афінні відображення

* (5): диференціал `φ(pq) = f(p)f(q)` (`eq5`);
* пропозиція 1, (8): `d(gf) = dg · df` (`prop1`);
* пропозиція 2: `f` біективне ⇔ `df` біективне (`prop2`);
* пропозиція 3: `f` зберігає барицентричні комбінації двох точок (`prop3`);
* пропозиція 5, (12): `f t_a f⁻¹ = t_{df(a)}` (`prop5`);
* (14): заміна початку відліку (`eq14`);
* приклад 2: `df = λE`, `λ ≠ 1` ⇒ є нерухома точка (`homothety_center`);
* задача 2: композиція гомотетій (`homothety_comp`);
* просте відношення зберігається (`ratio_preserved`).
-/

namespace Atlas.Al0702

variable {k V₁ V₂ V₃ P₁ P₂ P₃ : Type*} [Field k]
  [AddCommGroup V₁] [Module k V₁] [AddTorsor V₁ P₁]
  [AddCommGroup V₂] [Module k V₂] [AddTorsor V₂ P₂]
  [AddCommGroup V₃] [Module k V₃] [AddTorsor V₃ P₃]

/-- (5): `φ(pq) = f(p)f(q)`. -/
theorem eq5 (f : P₁ →ᵃ[k] P₂) (p q : P₁) : f.linear (q -ᵥ p) = f q -ᵥ f p :=
  f.linear_apply_vsub q p

/-- Пропозиція 1, (8): `d(gf) = dg · df`. -/
theorem prop1 (f : P₁ →ᵃ[k] P₂) (g : P₂ →ᵃ[k] P₃) : (g.comp f).linear = g.linear.comp f.linear :=
  rfl

/-- Пропозиція 2: афінне відображення біективне ⇔ його диференціал біективний. -/
theorem prop2 (f : P₁ →ᵃ[k] P₂) : Function.Bijective f ↔ Function.Bijective f.linear :=
  f.linear_bijective_iff.symm

/-- Пропозиція 3 для двох точок: `f((1 − t)p + tq) = (1 − t)f(p) + tf(q)`. -/
theorem prop3 (f : P₁ →ᵃ[k] P₂) (p q : P₁) (t : k) :
    f (AffineMap.lineMap p q t) = AffineMap.lineMap (f p) (f q) t :=
  f.apply_lineMap p q t

/-- Пропозиція 5, (12): `f t_a f⁻¹ = t_{df(a)}` (у векторизованій формі `f x = φ x + b`). -/
theorem prop5 (φ : V₁ ≃ₗ[k] V₁) (b a q : V₁) :
    φ (φ.symm (q - b) + a) + b = q + φ a := by
  rw [map_add, LinearEquiv.apply_symm_apply]; abel

/-- (14): у системі з початком `o′ = o + a` зсув стає `b′ = b + φ(a) − a`. -/
theorem eq14 (φ : V₁ →ₗ[k] V₁) (b a x : V₁) : (φ (a + x) + b) - a = φ x + (b + φ a - a) := by
  rw [map_add]; abel

/-- Приклад 2: `f(x) = λx + b` з `λ ≠ 1` має нерухому точку `x = (1 − λ)⁻¹ b` — це гомотетія. -/
theorem homothety_center (l : k) (hl : l ≠ 1) (b : V₁) :
    l • ((1 - l)⁻¹ • b) + b = (1 - l)⁻¹ • b := by
  have h : (1 - l) ≠ 0 := sub_ne_zero.mpr (Ne.symm hl)
  have h1 : (1 - l) • ((1 - l)⁻¹ • b) = b := by rw [smul_smul, mul_inv_cancel₀ h, one_smul]
  calc l • ((1 - l)⁻¹ • b) + b = l • ((1 - l)⁻¹ • b) + (1 - l) • ((1 - l)⁻¹ • b) := by rw [h1]
    _ = (1 - l)⁻¹ • b := by rw [← add_smul, add_sub_cancel, one_smul]

/-- Задача 2: композиція гомотетій `x ↦ c + λ(x − c)` — відображення з диференціалом `λμ`. -/
theorem homothety_comp (c₁ c₂ : V₁) (l m : k) (x : V₁) :
    c₂ + m • ((c₁ + l • (x - c₁)) - c₂) = (m * l) • x + (c₂ + m • (c₁ - l • c₁ - c₂)) := by
  simp only [smul_sub, smul_add, mul_smul]; abel

/-- Просте відношення: якщо `p₁p₃ = c · p₃p₂`, то `f(p₁)f(p₃) = c · f(p₃)f(p₂)`. -/
theorem ratio_preserved (f : P₁ →ᵃ[k] P₂) (p₁ p₂ p₃ : P₁) (c : k)
    (h : p₃ -ᵥ p₁ = c • (p₂ -ᵥ p₃)) : f p₃ -ᵥ f p₁ = c • (f p₂ -ᵥ f p₃) := by
  rw [← f.linear_apply_vsub, ← f.linear_apply_vsub, h, map_smul]

end Atlas.Al0702
