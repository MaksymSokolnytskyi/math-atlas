import Mathlib

/-!
# Шабат, ч. 1, §1. Комплексна площина

Добуток як скалярний і векторний; стереографічна проєкція на сферу діаметра 1; сферична метрика;
відстань між замкненими множинами; відкрито-замкнені підмножини зв'язної множини; довжина й кут.
-/

namespace Atlas.Ca0101

open Complex

/-- (5): `conj z * w` збирає скалярний і векторний добутки. -/
theorem dot_cross (z w : ℂ) :
    (starRingEnd ℂ z * w).re = z.re * w.re + z.im * w.im ∧ (starRingEnd ℂ z * w).im = z.re * w.im - w.re * z.im := by
  constructor
  · simp [Complex.mul_re]
  · simp [Complex.mul_im]; ring

/-- (13)–(14): образ точки `(x, y)` лежить на сфері `ξ² + η² + ζ² = ζ`. -/
theorem on_sphere (x y : ℝ) :
    (x / (1 + (x ^ 2 + y ^ 2))) ^ 2 + (y / (1 + (x ^ 2 + y ^ 2))) ^ 2 +
      ((x ^ 2 + y ^ 2) / (1 + (x ^ 2 + y ^ 2))) ^ 2 = (x ^ 2 + y ^ 2) / (1 + (x ^ 2 + y ^ 2)) := by
  have h : (1 + (x ^ 2 + y ^ 2)) ≠ 0 := by positivity
  field_simp

/-- (17), у квадраті: відстань між образами двох точок. -/
theorem chordal_sq (x y u v : ℝ) :
    (x / (1 + (x ^ 2 + y ^ 2)) - u / (1 + (u ^ 2 + v ^ 2))) ^ 2 +
        (y / (1 + (x ^ 2 + y ^ 2)) - v / (1 + (u ^ 2 + v ^ 2))) ^ 2 +
        ((x ^ 2 + y ^ 2) / (1 + (x ^ 2 + y ^ 2)) - (u ^ 2 + v ^ 2) / (1 + (u ^ 2 + v ^ 2))) ^ 2 =
      ((x - u) ^ 2 + (y - v) ^ 2) / ((1 + (x ^ 2 + y ^ 2)) * (1 + (u ^ 2 + v ^ 2))) := by
  have h : (1 + (x ^ 2 + y ^ 2)) ≠ 0 := by positivity
  have k : (1 + (u ^ 2 + v ^ 2)) ≠ 0 := by positivity
  field_simp
  ring

/-- (20), нижня оцінка: у крузі радіуса `R` добуток коренів не більший за `1 + R²`. -/
theorem lower_bound {a b R : ℝ} (ha : 0 ≤ a) (hb : 0 ≤ b) (h : a ≤ R) (k : b ≤ R) :
    √(1 + a ^ 2) * √(1 + b ^ 2) ≤ 1 + R ^ 2 := by
  have h1 : √(1 + a ^ 2) ≤ √(1 + R ^ 2) := Real.sqrt_le_sqrt (by nlinarith)
  have h2 : √(1 + b ^ 2) ≤ √(1 + R ^ 2) := Real.sqrt_le_sqrt (by nlinarith)
  calc √(1 + a ^ 2) * √(1 + b ^ 2) ≤ √(1 + R ^ 2) * √(1 + R ^ 2) :=
        mul_le_mul h1 h2 (Real.sqrt_nonneg _) (Real.sqrt_nonneg _)
    _ = 1 + R ^ 2 := Real.mul_self_sqrt (by positivity)

/-- Теорема 1 п. 2: у компактному метричному просторі неперетинні замкнені множини розділені проміжком. -/
theorem closed_apart {X : Type*} [MetricSpace X] [CompactSpace X] {M N : Set X} (hM : IsClosed M) (hN : IsClosed N)
    (h : Disjoint M N) : ∃ r > 0, ∀ x ∈ M, ∀ y ∈ N, r ≤ dist x y := by
  rcases M.eq_empty_or_nonempty with rfl | hM'
  · exact ⟨1, one_pos, by simp⟩
  rcases N.eq_empty_or_nonempty with rfl | hN'
  · exact ⟨1, one_pos, by simp⟩
  obtain ⟨p, hp, hmin⟩ := (hM.isCompact.prod hN.isCompact).exists_isMinOn (hM'.prod hN')
    (continuous_dist.continuousOn (s := M ×ˢ N))
  refine ⟨dist p.1 p.2, dist_pos.2 (h.ne_of_mem hp.1 hp.2), fun x hx y hy => ?_⟩
  exact hmin (Set.mk_mem_prod hx hy)

/-- Теорема 1 п. 4: межа — замкнена множина. -/
theorem boundary_closed {X : Type*} [TopologicalSpace X] (D : Set X) : IsClosed (frontier D) := isClosed_frontier

/-- Теорема 2 п. 4: непорожня відкрито-замкнена частина зв'язного простору — весь простір. -/
theorem clopen_all {M : Type*} [TopologicalSpace M] [PreconnectedSpace M] {N : Set M} (h : IsClopen N)
    (hN : N.Nonempty) : N = Set.univ := h.eq_univ hN

/-- П. 3: у напівкубічної параболи `z = t²(t + i)` швидкість у вістрі нульова. -/
theorem cusp_speed : HasDerivAt (fun t : ℝ => (t : ℂ) ^ 2 * (t + I)) 0 0 := by
  have h : HasDerivAt (fun z : ℂ => z ^ 2 * (z + I)) 0 ((0 : ℝ) : ℂ) := by
    have h1 := ((hasDerivAt_id ((0 : ℝ) : ℂ)).pow 2).mul ((hasDerivAt_id ((0 : ℝ) : ℂ)).add_const I)
    exact h1.congr_deriv (by simp)
  simpa using h.comp_ofReal

/-- Вправа 2: `z ↦ 1/z` не змінює сферичної відстані (модулі `a = |z|`, `b = |w|`, `d = |z − w|`). -/
theorem inversion {a b d : ℝ} (ha : 0 < a) (hb : 0 < b) :
    (d / (a * b)) / (√(1 + (1 / a) ^ 2) * √(1 + (1 / b) ^ 2)) = d / (√(1 + a ^ 2) * √(1 + b ^ 2)) := by
  have key : ∀ {c : ℝ}, 0 < c → √(1 + (1 / c) ^ 2) = √(1 + c ^ 2) / c := by
    intro c hc
    rw [eq_div_iff hc.ne', ← Real.sqrt_sq hc.le, ← Real.sqrt_mul (by positivity), Real.sqrt_sq hc.le]
    congr 1
    field_simp
    ring
  rw [key ha, key hb]
  have h1 : √(1 + a ^ 2) ≠ 0 := by positivity
  have h2 : √(1 + b ^ 2) ≠ 0 := by positivity
  field_simp

/-- Задача 3: похибки гасяться точно при `d⁴ = 24σ²R²`. -/
theorem best_step {d R s : ℝ} (hd : 0 < d) (hR : 0 < R) :
    s ^ 2 / d ^ 2 - d ^ 2 / (24 * R ^ 2) = 0 ↔ d ^ 4 = 24 * s ^ 2 * R ^ 2 := by
  rw [sub_eq_zero, div_eq_div_iff (by positivity) (by positivity)]
  constructor <;> intro h <;> nlinarith

end Atlas.Ca0101
