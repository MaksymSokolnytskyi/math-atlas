import Mathlib

/-!
# an.06.02 Орієнтація скінченновимірного простору над ℝ (Шварц, т. 2, гл. VI §2, с. 97–110)

* два базиси одного класу ⇔ додатний визначник (`same_class`); класів рівно два (`two_classes`);
* теорема 10 для `n = 1`: `D = |Δ|²` (`complex_orientation`);
* (VI, 2; 12)–(VI, 2; 13): мішаний добуток через векторний (`mixed_eq`), ортогональність (`orthogonal`);
* задача 2: як перетворюється векторний добуток (`mixed_transform`);
* задача 3: сила Лоренца в дзеркалі (`lorentz_mirror`), `E·B` — псевдоскаляр (`pseudoscalar`).
-/

namespace Atlas.An0602

open Matrix

variable {ι E : Type*} [Fintype ι] [DecidableEq ι] [AddCommGroup E] [Module ℝ E]

theorem same_class (e e' : Module.Basis ι ℝ E) : e.orientation = e'.orientation ↔ 0 < e.det e' :=
  e.orientation_eq_iff_det_pos e'

theorem two_classes (e : Module.Basis ι ℝ E) (x : Orientation ℝ E ι) :
    x = e.orientation ∨ x = -e.orientation :=
  e.orientation_eq_or_eq_neg x

theorem complex_orientation (z : ℂ) :
    (!![z.re, -z.im; z.im, z.re] : Matrix (Fin 2) (Fin 2) ℝ).det = Complex.normSq z := by
  simp [Matrix.det_fin_two, Complex.normSq_apply]

theorem mixed_eq (y u v : Fin 3 → ℝ) : y ⬝ᵥ u ⨯₃ v = Matrix.det ![y, u, v] :=
  triple_product_eq_det y u v

theorem orthogonal (u v : Fin 3 → ℝ) : u ⬝ᵥ u ⨯₃ v = 0 ∧ v ⬝ᵥ u ⨯₃ v = 0 :=
  ⟨dot_self_cross u v, dot_cross_self u v⟩

/-- Задача 2 у слабкій формі: `(Aw)·(Au × Av) = det A · w·(u × v)` для всіх `w`. -/
theorem mixed_transform (a : Matrix (Fin 3) (Fin 3) ℝ) (w u v : Fin 3 → ℝ) :
    (a *ᵥ w) ⬝ᵥ (a *ᵥ u) ⨯₃ (a *ᵥ v) = a.det * (w ⬝ᵥ u ⨯₃ v) := by
  simp only [cross_apply, Matrix.det_fin_three, Matrix.mulVec, dotProduct, Fin.sum_univ_three,
    Matrix.cons_val]
  ring

/-- Відбиття `x ↦ −x`: `E`, `v` полярні, `B` аксіальний; сила `E + v × B` відбивається як `E`. -/
theorem lorentz_mirror (e1 e2 e3 v1 v2 v3 b1 b2 b3 : ℝ) :
    (-e1 + (v2 * -b3 - v3 * -b2) = -(e1 + (v2 * b3 - v3 * b2))) ∧
      (e2 + (v3 * b1 - -v1 * -b3) = e2 + (v3 * b1 - v1 * b3)) ∧
      (e3 + (-v1 * -b2 - v2 * b1) = e3 + (v1 * b2 - v2 * b1)) := by
  refine ⟨?_, ?_, ?_⟩ <;> ring

theorem pseudoscalar (e1 e2 e3 b1 b2 b3 : ℝ) :
    -e1 * b1 + e2 * -b2 + e3 * -b3 = -(e1 * b1 + e2 * b2 + e3 * b3) := by
  ring

end Atlas.An0602
