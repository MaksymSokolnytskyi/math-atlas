import Mathlib

/-!
# Арнольд, гл. 4, §32. Теорема про диференційовність

Поле вздовж власного розв'язку задовольняє рівняння у варіаціях; трансверсальні підпростори; лема 4 в найпростішому
вигляді; задачі: горизонт прогнозу, розтяг у течії без джерел.
-/

namespace Atlas.De0432

/-- П. 1: для автономного поля швидкість `v(x(t))` — розв'язок рівняння у варіаціях `ẏ = v_*(x(t)) y`. -/
theorem velocity_is_variation {E : Type*} [NormedAddCommGroup E] [NormedSpace ℝ E] {v : E → E} {v' : E →L[ℝ] E}
    {x : ℝ → E} {t : ℝ} (hx : HasDerivAt x (v (x t)) t) (hv : HasFDerivAt v v' (x t)) :
    HasDerivAt (fun s => v (x s)) (v' (v (x t))) t :=
  hv.comp_hasDerivAt t hx

/-- П. 5, пропозиція 2: якщо образи двох трансверсальних підпросторів трансверсальні, то відображення — «на». -/
theorem onto_of_transversal {K L M : Type*} [Field K] [AddCommGroup L] [Module K L] [AddCommGroup M] [Module K M]
    (A : L →ₗ[K] M) {p q : Submodule K L} (h : p.map A ⊔ q.map A = ⊤) : Function.Surjective A := by
  rw [← LinearMap.range_eq_top, ← top_le_iff, ← h]
  exact sup_le (LinearMap.map_le_range) (LinearMap.map_le_range)

/-- П. 6, лема 4: якщо `|φ(x) − x| ≤ K·r(x)` і `r(x) = o(|x|)`, то `φ` має в нулі похідну `E`. -/
theorem derivative_at_zero {E : Type*} [NormedAddCommGroup E] [NormedSpace ℝ E] {φ : E → E} {r : E → ℝ} {K : ℝ}
    (h0 : φ 0 = 0) (h : ∀ x, ‖φ x - x‖ ≤ K * ‖r x‖) (hr : r =o[nhds 0] fun x => ‖x‖) :
    HasFDerivAt φ (ContinuousLinearMap.id ℝ E) 0 := by
  rw [hasFDerivAt_iff_isLittleO_nhds_zero]
  have h1 : (fun x => φ x - x) =O[nhds 0] r :=
    Asymptotics.IsBigO.of_bound K (Filter.Eventually.of_forall h)
  simpa [h0] using (h1.trans_isLittleO hr).of_norm_right

/-- Задача 1: похибка `δ·e^{λt}` сягає `Δ` рівно за час `ln(Δ/δ)/λ`. -/
theorem horizon {δ Δ r t : ℝ} (hδ : 0 < δ) (hΔ : 0 < Δ) (hr : 0 < r) :
    δ * Real.exp (r * t) = Δ ↔ t = Real.log (Δ / δ) / r := by
  rw [eq_div_iff hr.ne', mul_comm t r]
  constructor
  · intro h
    rw [← h, mul_div_cancel_left₀ _ hδ.ne', Real.log_exp]
  · intro h
    rw [h, Real.exp_log (div_pos hΔ hδ), mul_div_cancel₀ _ hδ.ne']

/-- Задача 4: у течії без джерел розтяг в один бік — це стиск в інший. -/
theorem stretch_ge_one {a b : ℝ} (hb : 0 ≤ b) (hab : b ≤ a) (h : a * b = 1) : 1 ≤ a := by
  nlinarith

end Atlas.De0432
