import Mathlib

/-!
# Шварц, гл. II §14: ряди в нормованих векторних просторах

У mathlib «безумовна збіжність» — основне означення: `HasSum f S` означає збіжність
скінченних сум `∑ i ∈ K, f i` до `S` вздовж фільтра скінченних множин `K`, тобто рівно
критерій (II, 14; 7) теореми 58. `Summable f` — існування такої суми, `∑' i, f i` — сама сума.
-/

set_option linter.unusedSectionVars false

namespace Atlas.An0214

open Filter Topology

variable {E F G : Type*}
  [NormedAddCommGroup E] [NormedSpace ℝ E]
  [NormedAddCommGroup F] [NormedSpace ℝ F]
  [NormedAddCommGroup G] [NormedSpace ℝ G]

/-- Теорема 55: у банаховому просторі абсолютно збіжний ряд збігається. -/
theorem summable_of_norm [CompleteSpace E] {u : ℕ → E} (h : Summable fun n => ‖u n‖) :
    Summable u :=
  h.of_norm

/-- Теорема 55, (II, 14; 3): ‖Σ u‖ ≤ Σ ‖u‖. -/
theorem norm_tsum_le {u : ℕ → E} (h : Summable fun n => ‖u n‖) :
    ‖∑' n, u n‖ ≤ ∑' n, ‖u n‖ :=
  norm_tsum_le_tsum_norm h

/-- Теорема 57: перестановка не змінює суми (безумовна збіжність). -/
theorem tsum_perm (u : ℕ → E) (σ : ℕ ≃ ℕ) : ∑' n, u (σ n) = ∑' n, u n :=
  σ.tsum_eq u

theorem summable_perm (u : ℕ → E) (σ : ℕ ≃ ℕ) : Summable (u ∘ σ) ↔ Summable u :=
  σ.summable_iff

/-- Зауваження 1°: дійсний ряд безумовно збіжний ⟺ абсолютно збіжний. -/
theorem real_unconditional_iff_abs (u : ℕ → ℝ) : Summable (fun n => |u n|) ↔ Summable u :=
  summable_abs_iff

/-- Зауваження 2°: у скінченновимірному просторі те саме. -/
theorem findim_unconditional_iff_abs [FiniteDimensional ℝ E] (u : ℕ → E) :
    Summable (fun n => ‖u n‖) ↔ Summable u :=
  summable_norm_iff

/-- Гармонічний ряд розбіжний: Σ (−1)ⁿ/(n+1) збігається лише умовно. -/
theorem harmonic_not_summable : ¬ Summable (fun n : ℕ => 1 / (n : ℝ)) :=
  Real.not_summable_one_div_natCast

/-- Теорема 60, (II, 14; 11): неперервне лінійне відображення переставне з сумою ряду. -/
theorem map_tsum (L : E →L[ℝ] F) {u : ℕ → E} (h : Summable u) :
    L (∑' n, u n) = ∑' n, L (u n) :=
  L.map_tsum h

/-- Теорема 62 (частковий випадок `u = I`): при ‖v‖ < 1 елемент `1 - v` банахової алгебри
оборотний — ряд Неймана. -/
theorem neumann_isUnit {R : Type*} [NormedRing R] [CompleteSpace R] (v : R) (hv : ‖v‖ < 1) :
    IsUnit (1 - v) :=
  (Units.oneSub v hv).isUnit

/-- Зауваження 2 до теореми 62: оборотні елементи банахової алгебри утворюють відкриту множину. -/
theorem units_open {R : Type*} [NormedRing R] [CompleteSpace R] : IsOpen {x : R | IsUnit x} :=
  Units.isOpen

/-- Приклад до теореми 63: знакозмінний ряд з монотонно спадними членами, що прямують до 0,
збігається. -/
theorem alternating {a : ℕ → ℝ} (ha : Antitone a) (h0 : Tendsto a atTop (𝓝 0)) :
    ∃ l, Tendsto (fun n => ∑ i ∈ Finset.range n, (-1) ^ i * a i) atTop (𝓝 l) :=
  ha.tendsto_alternating_series_of_tendsto_zero h0

end Atlas.An0214
