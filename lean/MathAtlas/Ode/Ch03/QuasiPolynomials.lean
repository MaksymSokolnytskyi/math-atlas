import Mathlib

/-!
# Арнольд, гл. 3, §26. Про квазімногочлени

Ядро, образ і загальний розв'язок; резонанс; третя поправка маятника; рекурентне рівняння з правою частиною;
задачі: спільна точка кривих віброізоляції, рекурсія `T(n) = 2T(n/2) + n`, середнє зміщення.
-/

namespace Atlas.De0326

/-- П. 5: усі розв'язки `Ax = f` — це один частинний плюс ядро. -/
theorem general_solution {K V W : Type*} [Field K] [AddCommGroup V] [Module K V] [AddCommGroup W]
    [Module K W] (A : V →ₗ[K] W) {x₁ : V} {f : W} (h : A x₁ = f) (x : V) :
    A x = f ↔ ∃ y ∈ LinearMap.ker A, x = x₁ + y := by
  constructor
  · intro hx
    exact ⟨x - x₁, by simp [hx, h], by abel⟩
  · rintro ⟨y, hy, rfl⟩
    rw [map_add, h, LinearMap.mem_ker.1 hy, add_zero]

/-- П. 6, приклад 2: при `ν = ω` розв'язок `x = t·sin ωt/(2ω)` росте без меж. -/
theorem resonance {w : ℝ} (hw : w ≠ 0) (t : ℝ) :
    HasDerivAt (fun s : ℝ => s * Real.sin (w * s) / (2 * w))
        ((Real.sin (w * t) + w * t * Real.cos (w * t)) / (2 * w)) t ∧
      HasDerivAt (fun s : ℝ => (Real.sin (w * s) + w * s * Real.cos (w * s)) / (2 * w))
        (Real.cos (w * t) - w ^ 2 * (t * Real.sin (w * t) / (2 * w))) t := by
  have h0 : HasDerivAt (fun s : ℝ => w * s) w t := by simpa using (hasDerivAt_id t).const_mul w
  have hs : HasDerivAt (fun s : ℝ => Real.sin (w * s)) (Real.cos (w * t) * w) t := h0.sin
  have hc : HasDerivAt (fun s : ℝ => Real.cos (w * s)) (-Real.sin (w * t) * w) t := h0.cos
  constructor
  · have h : HasDerivAt (fun s : ℝ => s * Real.sin (w * s) / (2 * w))
        ((1 * Real.sin (w * t) + t * (Real.cos (w * t) * w)) / (2 * w)) t :=
      ((hasDerivAt_id' t).mul hs).div_const _
    convert h using 1
    ring
  · have h : HasDerivAt (fun s : ℝ => (Real.sin (w * s) + w * s * Real.cos (w * s)) / (2 * w))
        ((Real.cos (w * t) * w + (w * Real.cos (w * t) + w * t * (-Real.sin (w * t) * w))) / (2 * w)) t :=
      (hs.add (h0.mul hc)).div_const _
    convert h using 1
    field_simp
    ring

/-- П. 6, (5): `|C|² = 1/((ω² − ν²)² + k²ν²)`. -/
theorem amplitude_sq (a b : ℝ) : ‖(1 : ℂ) / (a + b * Complex.I)‖ ^ 2 = 1 / (a ^ 2 + b ^ 2) := by
  rw [norm_div, norm_one, div_pow, one_pow, Complex.sq_norm, Complex.normSq_add_mul_I]

/-- П. 7, задача 1: `x₃″ + x₃ = cos³t/6` для `x₃ = (cos t − cos 3t)/192 + t·sin t/16` (зведено до тотожності). -/
theorem third_correction (t : ℝ) :
    8 * Real.cos (3 * t) / 192 + 2 * Real.cos t / 16 = Real.cos t ^ 3 / 6 := by
  rw [Real.cos_three_mul]
  ring

/-- П. 6, задача 2: послідовність `0, 2, 7, 18, 41, 88, …`. -/
theorem sequence_formula (x : ℕ → ℤ) (h0 : x 0 = 0) (h : ∀ n, x (n + 1) = 2 * x n + (n + 2)) (n : ℕ) :
    x n = 3 * 2 ^ n - n - 3 := by
  induction n with
  | zero => simp [h0]
  | succ n ih =>
    rw [h, ih]
    push_cast
    ring

/-- Задача 1: при `ν² = 2ω²` передається рівно вся сила, хоч яке тертя `b = kν`. -/
theorem isolation_point (w b : ℝ) : w ^ 2 + b ^ 2 = (w - 2 * w) ^ 2 + b ^ 2 := by
  ring

/-- Задача 3: `T(2ᵏ⁺¹) = 2T(2ᵏ) + 2ᵏ⁺¹`, `T(1) = 1` дає `T(2ᵏ) = 2ᵏ(k + 1)`: логарифм — це резонанс. -/
theorem merge_recursion (x : ℕ → ℕ) (h0 : x 0 = 1) (h : ∀ k, x (k + 1) = 2 * x k + 2 ^ (k + 1)) (k : ℕ) :
    x k = 2 ^ k * (k + 1) := by
  induction k with
  | zero => simp [h0]
  | succ k ih =>
    rw [h, ih]
    ring

/-- Задача 4: стала `x₂`-поправки: `−a/(2ω²) + a·cos 2t'/(6ω²)` розв'язує `x₂″ + ω²x₂ = −a·cos²`. -/
theorem mean_shift {w : ℝ} (hw : w ≠ 0) (a c : ℝ) :
    -4 * w ^ 2 * (a * (2 * c ^ 2 - 1) / (6 * w ^ 2)) +
      w ^ 2 * (-a / (2 * w ^ 2) + a * (2 * c ^ 2 - 1) / (6 * w ^ 2)) = -a * c ^ 2 := by
  field_simp
  ring

end Atlas.De0326
