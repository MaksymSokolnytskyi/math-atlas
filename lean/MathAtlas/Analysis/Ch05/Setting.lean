import Mathlib

/-!
# an.05.01 Постановка задачі (Шварц, т. 2, гл. V §1, с. 5–7)

* (V, 1; 2): розв'язок рівняння з неперервною правою частиною має неперервну похідну
  (`solution_deriv_continuous`);
* (V, 1; 6)–(8): рівняння другого порядку рівносильне системі першого порядку
  (`second_order_iff_system`);
* рівняння з розривною правою частиною може не мати розв'язку (`no_solution_of_jump`).
-/

namespace Atlas.An0501

variable {F : Type*} [NormedAddCommGroup F] [NormedSpace ℝ F]

/-- (V, 1; 2): якщо `L` неперервне, похідна розв'язку неперервна, тобто розв'язок класу `C¹`. -/
theorem solution_deriv_continuous (L : ℝ → F → F) (hL : Continuous fun p : ℝ × F => L p.1 p.2)
    (f : ℝ → F) (hf : ∀ x, HasDerivAt f (L x (f x)) x) : Continuous (deriv f) := by
  have h1 : deriv f = fun x => L x (f x) := funext fun x => (hf x).deriv
  have h2 : Continuous f := continuous_iff_continuousAt.mpr fun x => (hf x).continuousAt
  rw [h1]
  exact hL.comp (continuous_id.prodMk h2)

/-- (V, 1; 6)–(8) при `p = 2`: `f' = g`, `g' = L(x, f, g)` — це одне рівняння для `z = (f, g)`. -/
theorem second_order_iff_system (L : ℝ → F → F → F) (f g : ℝ → F) :
    (∀ x, HasDerivAt f (g x) x ∧ HasDerivAt g (L x (f x) (g x)) x) ↔
      ∀ x, HasDerivAt (fun t => (f t, g t)) (g x, L x (f x) (g x)) x := by
  refine forall_congr' fun x => ⟨fun h => h.1.prodMk h.2, fun h => ⟨?_, ?_⟩⟩
  · exact (ContinuousLinearMap.fst ℝ F F).hasFDerivAt.comp_hasDerivAt x h
  · exact (ContinuousLinearMap.snd ℝ F F).hasFDerivAt.comp_hasDerivAt x h

/-- Контрприклад: `y' = −1` при `y ≥ 0`, `y' = 1` при `y < 0`. Розв'язку з `y(0) = 0` немає. -/
theorem no_solution_of_jump :
    ¬ ∃ f : ℝ → ℝ, f 0 = 0 ∧ ∀ x, HasDerivAt f (if 0 ≤ f x then (-1 : ℝ) else 1) x := by
  rintro ⟨f, h0, hf⟩
  have hc : Continuous f := continuous_iff_continuousAt.mpr fun x => (hf x).continuousAt
  -- `f²` не зростає: її похідна `2 f f'` дорівнює `−2|f|`
  have hanti : Antitone fun x => f x ^ 2 := by
    refine antitone_of_deriv_nonpos (fun x => ((hf x).pow 2).differentiableAt) fun x => ?_
    have h := ((hf x).pow 2).deriv
    have h' : deriv (fun x => f x ^ 2) x = 2 * f x * (if 0 ≤ f x then (-1 : ℝ) else 1) := by
      change deriv (f ^ 2) x = _
      simpa using h
    rw [h']
    split_ifs with hs <;> nlinarith
  -- отже, `f = 0` на `[0, ∞)`, і похідна в точці `1` дорівнює `0`, а не `−1`
  have hz : ∀ x, 0 ≤ x → f x = 0 := fun x hx => by
    have h := hanti hx
    simp only [h0] at h
    nlinarith [sq_nonneg (f x)]
  have h1 : HasDerivAt f (-1) 1 := by simpa [hz 1 zero_le_one] using hf 1
  have h2 : HasDerivAt f 0 1 := by
    refine (hasDerivAt_const (1 : ℝ) (0 : ℝ)).congr_of_eventuallyEq ?_
    filter_upwards [lt_mem_nhds (zero_lt_one : (0 : ℝ) < 1)] with x hx using hz x hx.le
  exact absurd (h1.unique h2) (by norm_num)

end Atlas.An0501
