import Mathlib

/-!
# an.07.04 Мероморфні функції (Шварц, гл. VII §4, с. 372–426)

* інтеграл цілого степеня; усувна особливість (наслідок 2 теореми 16);
* теорема 25, наслідок 5: голоморфна функція відкрита;
* розклади котангенса й синуса, ζ(2), ζ(4);
* вправа 2: сума лишків; задачі 3 і 4.
-/

open Complex Filter Topology
open scoped Real

namespace Atlas.An0704

/-- Лише степінь −1 має ненульовий інтеграл по колу. -/
theorem power_integral {n : ℤ} (hn : n ≠ -1) (c w : ℂ) (R : ℝ) :
    (∮ z in C(c, R), (z - w) ^ n) = 0 :=
  circleIntegral.integral_sub_zpow_of_ne hn c w R

/-- Наслідок 2 теореми 16: обмежена поблизу точки функція продовжується голоморфно. -/
theorem removable {E : Type*} [NormedAddCommGroup E] [NormedSpace ℂ E] [CompleteSpace E]
    {f : ℂ → E} {s : Set ℂ} {c : ℂ} (hc : s ∈ 𝓝 c) (hd : DifferentiableOn ℂ f (s \ {c}))
    (hb : BddAbove (norm ∘ f '' (s \ {c}))) :
    DifferentiableOn ℂ (Function.update f c (limUnder (𝓝[≠] c) f)) s :=
  differentiableOn_update_limUnder_of_bddAbove hc hd hb

/-- Наслідок 5 теореми 25: стала або відкрита. -/
theorem open_mapping {g : ℂ → ℂ} {U : Set ℂ} (hg : AnalyticOnNhd ℂ g U) (hU : IsPreconnected U) :
    (∃ w, ∀ z ∈ U, g z = w) ∨ ∀ s ⊆ U, IsOpen s → IsOpen (g '' s) :=
  hg.is_constant_or_isOpen hU

/-- (VII, 4; 44): котангенс як сума простих дробів. -/
theorem cotangent {x : ℂ} (hx : x ∈ integerComplement) :
    π * cot (π * x) = 1 / x + ∑' n : ℕ+, (1 / (x - n) + 1 / (x + n)) :=
  cot_series_rep hx

/-- (VII, 4; 61): добуток Ейлера для синуса. -/
theorem sine_product (z : ℂ) :
    Tendsto (fun n : ℕ => π * z * ∏ j ∈ Finset.range n, (1 - z ^ 2 / ((j : ℂ) + 1) ^ 2)) atTop
      (𝓝 (sin (π * z))) :=
  tendsto_euler_sin_prod z

/-- (VII, 4; 49). -/
theorem zeta_two_four :
    HasSum (fun n : ℕ => (1 : ℝ) / (n : ℝ) ^ 2) (Real.pi ^ 2 / 6) ∧
      HasSum (fun n : ℕ => (1 : ℝ) / (n : ℝ) ^ 4) (Real.pi ^ 4 / 90) :=
  ⟨hasSum_zeta_two, hasSum_zeta_four⟩

/-- Вправа 2 для трьох точок: сума всіх лишків нульова. -/
theorem residues_sum {a b c : ℂ} (hab : a - b ≠ 0) (hbc : b - c ≠ 0) (hca : c - a ≠ 0) :
    1 / ((a - b) * (a - c)) + 1 / ((b - a) * (b - c)) + 1 / ((c - a) * (c - b)) = 0 := by
  have h1 : a - c = -(c - a) := by ring
  have h2 : b - a = -(a - b) := by ring
  have h3 : c - b = -(b - c) := by ring
  rw [h1, h2, h3]
  field_simp
  ring

/-- Задача 3: єдина стійка доріжка — та, для якої `ch² = 2`. -/
theorem street (x : ℝ) : 1 / 2 - 1 / Real.cosh x ^ 2 = 0 ↔ Real.cosh x ^ 2 = 2 := by
  have h : Real.cosh x ^ 2 ≠ 0 := pow_ne_zero 2 (Real.cosh_pos x).ne'
  constructor
  · intro e
    field_simp at e
    linarith
  · intro e
    rw [e]
    norm_num

/-- Задача 4: власні значення пари резонаторів. -/
theorem pair_modes (k z t : ℂ) :
    Matrix.det !![z - t, k; k, -z - t] = 0 ↔ t ^ 2 = k ^ 2 + z ^ 2 := by
  rw [Matrix.det_fin_two_of]
  constructor <;> intro h <;> linear_combination h

end Atlas.An0704
