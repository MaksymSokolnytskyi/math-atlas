import Mathlib

/-!
Шварц, т. 1, гл. II §3 — неперервні відображення, гомеоморфізми.
Нотатка: vault/analysis/02-topology/02.03-continuity/an.02.03 Continuous maps. Homeomorphisms.md
-/

namespace Atlas.An0203

open Set Metric Topology Filter Real

variable {E F G : Type*} [MetricSpace E] [MetricSpace F] [MetricSpace G]

/-- Перше означення (с. 52): ε–η. -/
theorem continuous_eps_eta (f : E → F) :
    Continuous f ↔ ∀ a, ∀ ε > 0, ∃ η > 0, ∀ x, dist x a < η → dist (f x) (f a) < ε :=
  Metric.continuous_iff

/-- Третє й четверте означення: прообраз околу `f a` — окіл `a`. -/
theorem continuousAt_nhds (f : E → F) (a : E) :
    ContinuousAt f a ↔ ∀ V ∈ 𝓝 (f a), f ⁻¹' V ∈ 𝓝 a :=
  ⟨fun h _ hV => h hV, fun h _ hV => h _ hV⟩

/-- Теорема 7: неперервність ⇔ прообраз відкритого відкритий. -/
theorem continuous_iff_open (f : E → F) : Continuous f ↔ ∀ V, IsOpen V → IsOpen (f ⁻¹' V) :=
  continuous_def

/-- Теорема 8: неперервність ⇔ прообраз замкненого замкнений. -/
theorem continuous_iff_closed (f : E → F) :
    Continuous f ↔ ∀ V, IsClosed V → IsClosed (f ⁻¹' V) :=
  continuous_iff_isClosed

/-- Приклад с. 53: `1/x` неперервна на `ℝ ∖ {0}`. -/
theorem inv_continuousOn : ContinuousOn (fun x : ℝ => x⁻¹) {0}ᶜ :=
  continuousOn_inv₀

/-- Теорема 9: норма неперервна (і навіть 1-ліпшицева). -/
theorem norm_continuous {V : Type*} [NormedAddCommGroup V] : Continuous (fun x : V => ‖x‖) :=
  continuous_norm

theorem norm_lipschitz {V : Type*} [NormedAddCommGroup V] (x a : V) : |‖x‖ - ‖a‖| ≤ ‖x - a‖ :=
  abs_norm_sub_norm_le x a

/-- Теорема 10: композиція неперервних неперервна — через прообрази, як у теоремі 7. -/
theorem comp_continuous {f : E → F} {g : F → G} (hf : Continuous f) (hg : Continuous g) :
    Continuous (g ∘ f) := by
  rw [continuous_def] at *
  intro W hW
  exact hf _ (hg W hW)

/-- Зауваження с. 53–54: образ замкненого ℝ при arctan — `]−π/2, π/2[`, не замкнений. -/
theorem arctan_image_not_closed : ¬IsClosed (range Real.arctan) := by
  rw [Real.range_arctan]
  intro h
  have hcl := h.closure_eq
  rw [closure_Ioo (by linarith [Real.pi_pos])] at hcl
  have : π / 2 ∈ Icc (-(π / 2)) (π / 2) := ⟨by linarith [Real.pi_pos], le_rfl⟩
  rw [hcl] at this
  exact lt_irrefl _ this.2

/-- Теорема 11: неперервна бієкція, що переводить відкрите у відкрите, — гомеоморфізм. -/
noncomputable def homeoOfOpen (e : E ≃ F) (h₁ : Continuous e) (h₂ : IsOpenMap e) : E ≃ₜ F :=
  e.toHomeomorphOfContinuousOpen h₁ h₂

/-- …і навпаки: гомеоморфізм переводить відкрите у відкрите. -/
theorem homeo_isOpenMap (h : E ≃ₜ F) : IsOpenMap h :=
  h.isOpenMap

/-- Приклад с. 55: зсув `(x, y) ↦ (x, y + x²)` — гомеоморфізм площини… -/
def shear : ℝ × ℝ ≃ₜ ℝ × ℝ where
  toFun p := (p.1, p.2 + p.1 ^ 2)
  invFun p := (p.1, p.2 - p.1 ^ 2)
  left_inv p := by simp
  right_inv p := by simp
  continuous_toFun := by fun_prop
  continuous_invFun := by fun_prop

/-- …що переводить півплощину `y > 0` на область над параболою `y > x²`. -/
theorem shear_image : shear '' {p | 0 < p.2} = {p | p.1 ^ 2 < p.2} := by
  ext ⟨x, y⟩
  simp only [mem_image, mem_ofPred_eq]
  constructor
  · rintro ⟨⟨a, b⟩, hb, h⟩
    simp only [shear, Homeomorph.homeomorph_mk_coe, Equiv.coe_fn_mk, Prod.mk.injEq] at h
    obtain ⟨rfl, rfl⟩ := h
    linarith
  · intro h
    refine ⟨(x, y - x ^ 2), by simp only; linarith, ?_⟩
    simp [shear]

/-- Задача 2: множина невироджених матриць відкрита (прообраз відкритого `{d ≠ 0}` при неперервному
`det`, теорема 7). -/
theorem GL_open (n : ℕ) : IsOpen {A : Matrix (Fin n) (Fin n) ℝ | A.det ≠ 0} :=
  isOpen_ne_fun (continuous_id.matrix_det) continuous_const

end Atlas.An0203
