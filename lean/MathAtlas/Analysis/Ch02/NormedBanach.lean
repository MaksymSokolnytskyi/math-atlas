import Mathlib

/-!
# Шварц, гл. II §13: нормовані векторні простори і банахові простори

Неперервні лінійні відображення в mathlib — `E →L[𝕜] F`, норма оператора — `‖u‖` (`opNorm`),
банахів простір — `[NormedAddCommGroup E] [NormedSpace ℝ E] [CompleteSpace E]`.
-/

namespace Atlas.An0213

variable {E F G : Type*}
  [NormedAddCommGroup E] [NormedSpace ℝ E]
  [NormedAddCommGroup F] [NormedSpace ℝ F]
  [NormedAddCommGroup G] [NormedSpace ℝ G]

/-- с. 111: у скінченновимірному просторі кожне лінійне відображення неперервне. -/
theorem findim_continuous [FiniteDimensional ℝ E] (u : E →ₗ[ℝ] F) : Continuous u :=
  u.continuous_of_finiteDimensional

/-- Теорема 47, (II, 13; 3) ⇒ неперервність: оцінка ‖u x‖ ≤ k‖x‖ дає неперервність. -/
theorem continuous_of_bound (u : E →ₗ[ℝ] F) (k : ℝ) (h : ∀ x, ‖u x‖ ≤ k * ‖x‖) :
    Continuous u :=
  AddMonoidHomClass.continuous_of_bound u k h

/-- Теорема 47, неперервність ⇒ (II, 13; 3), і ця стала — норма оператора, (II, 13; 6). -/
theorem bound_of_continuous (u : E →L[ℝ] F) : ∀ x, ‖u x‖ ≤ ‖u‖ * ‖x‖ :=
  u.le_opNorm

/-- Теорема 47: неперервне лінійне відображення ліпшицеве зі сталою ‖u‖, (II, 13; 4). -/
theorem lipschitz (u : E →L[ℝ] F) : LipschitzWith ‖u‖₊ u :=
  u.lipschitzWith

/-- с. 113: ядро неперервного лінійного відображення замкнене. -/
theorem ker_closed (u : E →L[ℝ] F) : IsClosed ((LinearMap.ker (u : E →ₗ[ℝ] F)) : Set E) :=
  u.isClosed_ker

/-- Теорема 48, (II, 13; 7): ‖v ∘ u‖ ≤ ‖v‖ ‖u‖. -/
theorem norm_comp (u : E →L[ℝ] F) (v : F →L[ℝ] G) : ‖v.comp u‖ ≤ ‖v‖ * ‖u‖ :=
  v.opNorm_comp_le u

/-- Теорема 48, (II, 13; 10): нерівність трикутника для норми оператора. -/
theorem norm_add (u₁ u₂ : E →L[ℝ] F) : ‖u₁ + u₂‖ ≤ ‖u₁‖ + ‖u₂‖ :=
  norm_add_le u₁ u₂

/-- Теорема 50: якщо `F` банахів, то `L(E; F)` банахів. -/
theorem L_complete [CompleteSpace F] : CompleteSpace (E →L[ℝ] F) :=
  inferInstance

/-- Теорема 50, наслідок: спряжений простір `E'` банахів завжди. -/
theorem dual_complete : CompleteSpace (E →L[ℝ] ℝ) :=
  inferInstance

/-- Теорема 51, (II, 13; 26): лінійне відображення добутку — сума відображень множників. -/
theorem prod_decomp (u : E × F →L[ℝ] G) (x : E) (y : F) :
    u (x, y) = (u.comp (ContinuousLinearMap.inl ℝ E F)) x +
      (u.comp (ContinuousLinearMap.inr ℝ E F)) y := by
  simp [← map_add]

/-- Теорема 51, (II, 13; 28): ‖u₁‖ ≤ ‖u‖. -/
theorem prod_part_norm (u : E × F →L[ℝ] G) :
    ‖u.comp (ContinuousLinearMap.inl ℝ E F)‖ ≤ ‖u‖ := by
  calc ‖u.comp (ContinuousLinearMap.inl ℝ E F)‖
      ≤ ‖u‖ * ‖ContinuousLinearMap.inl ℝ E F‖ := u.opNorm_comp_le _
    _ ≤ ‖u‖ * 1 := by gcongr; exact ContinuousLinearMap.norm_inl_le_one ℝ E F
    _ = ‖u‖ := mul_one _

/-- Теорема 52 у формі mathlib: неперервне білінійне відображення як `E →L F →L G`
(ізоморфізм (II, 13; 41–42) вбудований у означення), (II, 13; 40). -/
theorem bilinear_bound (u : E →L[ℝ] F →L[ℝ] G) (x : E) (y : F) :
    ‖u x y‖ ≤ ‖u‖ * ‖x‖ * ‖y‖ :=
  u.le_opNorm₂ x y

/-- Теорема 52: множення на ℝ не рівномірно неперервне (контрприклад з с. 123–124). -/
theorem mul_not_uniform : ¬ UniformContinuous (fun p : ℝ × ℝ => p.1 * p.2) := by
  rw [Metric.uniformContinuous_iff]
  push Not
  refine ⟨1, one_pos, fun δ hδ => ?_⟩
  refine ⟨(2 / δ, 2 / δ), (2 / δ + δ / 2, 2 / δ + δ / 2), ?_, ?_⟩
  · rw [Prod.dist_eq, Real.dist_eq, max_self, sub_add_cancel_left, abs_neg,
      abs_of_pos (by positivity)]
    linarith
  · rw [Real.dist_eq]
    have : 2 / δ * (2 / δ) - (2 / δ + δ / 2) * (2 / δ + δ / 2) = -(2 + δ ^ 2 / 4) := by
      field_simp; ring
    rw [this, abs_neg, abs_of_pos (by positivity)]
    nlinarith [sq_nonneg δ]

/-- с. 127–128: `L(E; E)` — нормована алгебра, (II, 13; 44). -/
theorem algebra_mul (u v : E →L[ℝ] E) : ‖u * v‖ ≤ ‖u‖ * ‖v‖ :=
  norm_mul_le u v

theorem algebra_one : ‖(1 : E →L[ℝ] E)‖ ≤ 1 :=
  ContinuousLinearMap.norm_id_le

end Atlas.An0213
