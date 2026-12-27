import Mathlib

/-!
# an.06.05 Орієнтація многовидів (Шварц, т. 2, гл. VI §5, с. 150–183)

* теорема 21, наслідок 2: `sign_constant`; теорема 23₂: `half_turn`; теорема 29, 2°: `enters`;
* задачі нотатки: `eigenvector`, `eigenvector_flips`, `antipode`.
-/

namespace Atlas.An0605

open Real Filter Topology

/-- Неперервна функція зі значеннями у двоточковій множині на зв'язному просторі стала. -/
theorem sign_constant {V : Type*} [TopologicalSpace V] [PreconnectedSpace V] (θ : V → Bool)
    (h : Continuous θ) (a b : V) : θ a = θ b :=
  h.isConst_of_preconnectedSpace a b

/-- Після оберту вектор `∂M/∂ρ = −sin(φ/2) u + cos(φ/2) e₃` змінює знак. -/
theorem half_turn (φ : ℝ) :
    sin ((φ + 2 * π) / 2) = -sin (φ / 2) ∧ cos ((φ + 2 * π) / 2) = -cos (φ / 2) := by
  have h : (φ + 2 * π) / 2 = φ / 2 + π := by ring
  rw [h]
  exact ⟨sin_add_pi _, cos_add_pi _⟩

/-- `f(x) = 0`, похідна вздовж вектора додатна ⇒ рухаючись уздовж нього, входимо в `f > 0`. -/
theorem enters {g : ℝ → ℝ} {c : ℝ} (h : HasDerivAt g c 0) (h0 : g 0 = 0) (hc : 0 < c) :
    ∀ᶠ t in 𝓝[>] 0, 0 < g t := by
  have hs := (hasDerivAt_iff_tendsto_slope.mp h).mono_left
    (nhdsWithin_mono 0 (fun t (ht : t ∈ Set.Ioi (0 : ℝ)) => ne_of_gt ht))
  filter_upwards [hs.eventually (lt_mem_nhds hc), self_mem_nhdsWithin] with t ht hpos
  have hpos' : 0 < t := hpos
  rw [slope_def_field, h0, sub_zero, sub_zero] at ht
  exact (div_pos_iff_of_pos_right hpos').mp ht

theorem eigenvector (φ : ℝ) :
    cos φ * cos (φ / 2) + sin φ * sin (φ / 2) = cos (φ / 2) ∧
      sin φ * cos (φ / 2) - cos φ * sin (φ / 2) = sin (φ / 2) := by
  constructor
  · rw [← cos_sub]; congr 1; ring
  · rw [← sin_sub]; congr 1; ring

theorem eigenvector_flips (φ : ℝ) :
    ![cos ((φ + 2 * π) / 2), sin ((φ + 2 * π) / 2)] = -![cos (φ / 2), sin (φ / 2)] := by
  rw [(half_turn φ).1, (half_turn φ).2]
  ext i
  fin_cases i <;> simp

theorem antipode (n : ℕ) :
    Matrix.det (-(1 : Matrix (Fin (n + 1)) (Fin (n + 1)) ℝ)) = (-1) ^ (n + 1) := by
  rw [Matrix.det_neg, Matrix.det_one, Fintype.card_fin, mul_one]

end Atlas.An0605
