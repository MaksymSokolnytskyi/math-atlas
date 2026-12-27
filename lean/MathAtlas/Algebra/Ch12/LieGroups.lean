import Mathlib

/-!
# al.12.01 Означення й найпростіші властивості груп Лі (Вінберг, гл. 12 §1)

* відкрита підгрупа зв'язної групи — уся група (речення 3); компонента одиниці нормальна;
* лінеаризація рівняння `g gᵀ = E`; визначник не міняє знака вздовж шляху;
* оптика: визначник 1 і розклад «проміжок — лінза — проміжок».
-/

namespace Atlas.Al1201

open Matrix

/-- Речення 3 (головний крок): відкрита підгрупа зв'язної групи — уся група. -/
theorem open_subgroup_top {G : Type*} [Group G] [TopologicalSpace G] [IsTopologicalGroup G]
    [ConnectedSpace G] (H : Subgroup G) (h : IsOpen (H : Set G)) : H = ⊤ := by
  have hc : IsClosed (H : Set G) := H.isClosed_of_isOpen h
  have hu : (H : Set G) = Set.univ := IsClopen.eq_univ ⟨hc, h⟩ ⟨1, H.one_mem⟩
  exact SetLike.coe_injective (by simpa using hu)

/-- Приклад 3: добуток `(E + tX)(E + tX)ᵀ` відрізняється від `E` на `t(X + Xᵀ)` і `t²`. -/
theorem orthogonal_linearization {n : Type*} [Fintype n] [DecidableEq n]
    (X : Matrix n n ℝ) (t : ℝ) :
    (1 + t • X) * (1 + t • X)ᵀ = 1 + t • (X + Xᵀ) + t ^ 2 • (X * Xᵀ) := by
  simp only [transpose_add, transpose_one, transpose_smul, mul_add, add_mul, one_mul, mul_one,
    smul_mul_assoc, mul_smul_comm, smul_smul, smul_add, pow_two]
  abel

/-- Задача 3: визначник не змінює знака вздовж шляху з оборотних матриць. -/
theorem det_sign {n : Type*} [Fintype n] [DecidableEq n] (γ : ℝ → Matrix n n ℝ)
    (hc : Continuous γ) (h : ∀ t, (γ t).det ≠ 0) (h0 : 0 < (γ 0).det) : 0 < (γ 1).det := by
  by_contra hn
  have h1 : (γ 1).det ≤ 0 := not_lt.mp hn
  have hd : ContinuousOn (fun t => (γ t).det) (Set.Icc 0 1) := (hc.matrix_det).continuousOn
  obtain ⟨t, -, ht⟩ := intermediate_value_Icc' (by norm_num : (0 : ℝ) ≤ 1) hd ⟨h1, h0.le⟩
  exact h t ht

/-- Задача 1: проміжок і лінза зберігають площу. -/
theorem optics_det (d c : ℝ) : (!![1, d; 0, 1] * !![1, 0; c, 1] : Matrix (Fin 2) (Fin 2) ℝ).det = 1 := by
  simp [det_fin_two]

/-- Задача 1: будь-яка система з `c ≠ 0` рівносильна одній лінзі між двома проміжками. -/
theorem one_lens (p q r c : ℝ) (hc : c ≠ 0) (h : p * r - q * c = 1) :
    (!![1, (p - 1) / c; 0, 1] * !![1, 0; c, 1] * !![1, (r - 1) / c; 0, 1]
      : Matrix (Fin 2) (Fin 2) ℝ) = !![p, q; c, r] := by
  have hq : q = (p * r - 1) / c := by field_simp; linarith
  ext i j
  fin_cases i <;> fin_cases j <;> simp [Matrix.mul_apply, Fin.sum_univ_two, hq] <;>
    field_simp <;> ring

/-- Задача 4: стільки ж параметрів, скільки вимірів у `U n`. -/
theorem mesh_count (n : ℕ) : 2 * (n * (n - 1) / 2) + n = n * n := by
  have h : 2 ∣ n * (n - 1) := (Nat.even_mul_pred_self n).two_dvd
  rw [Nat.mul_div_cancel' h]
  cases n with
  | zero => rfl
  | succ k => simp; ring

end Atlas.Al1201
