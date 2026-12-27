import Mathlib

/-!
# al.10.05 Прості групи (Вінберг, гл. 10 §5, с. 461–465)

* розв'язна проста група абелева; група простого порядку проста;
* теорема Жордана — Гьольдера; фактор за максимальною нормальною підгрупою простий;
* речення 1: `A_n` проста при `n ≥ 5`; три обчислення з доведення;
* зауваження: у парній вимірності `−E` лежить у `SO_n`;
* задачі: прапорець порядків 5 і 11 проти індексів 2 і 3; число з задачі про вентилі.
-/

namespace Atlas.Al1005

/-- Проста група розв'язна тоді й тільки тоді, коли абелева. -/
theorem solvable_iff_comm (G : Type*) [Group G] [IsSimpleGroup G] :
    (∀ a b : G, a * b = b * a) ↔ Group.IsSolvable G :=
  IsSimpleGroup.comm_iff_isSolvable

/-- Група простого порядку проста. -/
theorem prime_simple (G : Type*) [Group G] (p : ℕ) [Fact p.Prime] (h : Nat.card G = p) :
    IsSimpleGroup G :=
  isSimpleGroup_of_prime_card h

/-- Фактор за максимальною серед нормальних підгруп: нормальні підгрупи `G/N` — це ті, що над `N`. -/
theorem quotient_normal (G : Type*) [Group G] (N : Subgroup G) [N.Normal]
    (h : ∀ M : Subgroup G, M.Normal → N ≤ M → M = N ∨ M = ⊤) (K : Subgroup (G ⧸ N)) (hK : K.Normal) :
    K = ⊥ ∨ K = ⊤ := by
  have hs := QuotientGroup.mk'_surjective N
  have hle : N ≤ K.comap (QuotientGroup.mk' N) := by
    intro x hx
    have : QuotientGroup.mk' N x = 1 := (QuotientGroup.eq_one_iff x).mpr hx
    rw [Subgroup.mem_comap, this]
    exact K.one_mem
  rcases h _ (hK.comap _) hle with e | e
  · left
    rw [← Subgroup.map_comap_eq_self_of_surjective hs K, e, QuotientGroup.map_mk'_self]
  · right
    rw [← Subgroup.map_comap_eq_self_of_surjective hs K, e]
    exact Subgroup.map_top_of_surjective _ hs

/-- Речення 1: `A_n` проста при `n ≥ 5`. -/
theorem alternating_simple (n : ℕ) (hn : 5 ≤ n) : IsSimpleGroup (alternatingGroup (Fin n)) :=
  alternatingGroup.isSimpleGroup (by simpa using hn)

open Equiv in
/-- Випадок 1 доведення на семи символах: «частка» — потрійний цикл. -/
theorem case_long :
    (c[0, 1, 2] * c[0, 1, 2, 3, 4, 5, 6] * c[0, 1, 2]⁻¹ * c[0, 1, 2, 3, 4, 5, 6]⁻¹ : Perm (Fin 7)) =
      c[0, 1, 3] := by
  decide

/-- У парній вимірності `det(−E) = 1`, тобто `−E ∈ SO_n`. -/
theorem minus_one_special (n : ℕ) (hn : Even n) :
    (-1 : Matrix (Fin n) (Fin n) ℝ).det = 1 := by
  rw [Matrix.det_neg, Matrix.det_one, Fintype.card_fin, hn.neg_one_pow, one_mul]

/-- Задача 1: елемент порядку, взаємно простого з порядком групи-образу, іде в одиницю. -/
theorem trivial_image {G H : Type*} [Group G] [Group H] (f : G →* H) (x : G) {k : ℕ}
    (hx : x ^ k = 1) (hc : (Nat.card H).Coprime k) : f x = 1 := by
  have h1 : orderOf (f x) ∣ k := orderOf_dvd_of_pow_eq_one (by rw [← map_pow, hx, map_one])
  have h2 : orderOf (f x) ∣ Nat.card H := orderOf_dvd_natCard _
  exact orderOf_eq_one_iff.mp (Nat.dvd_one.mp (hc ▸ Nat.dvd_gcd h2 h1))

/-- Задача 3: `x = −1 − √2/2` — корінь `2x² + 4x + 1`. -/
theorem gate_angle : 2 * (-1 - √2 / 2) ^ 2 + 4 * (-1 - √2 / 2) + 1 = 0 := by
  have h : √2 ^ 2 = 2 := Real.sq_sqrt (by norm_num)
  linear_combination h / 2

/-- Задача 4: залишок після луни обмежений похибкою осі, хоч який був початковий кут. -/
theorem echo_bound (a d : ℝ) : |Real.sin (a / 2) * Real.sin d| ≤ |d| := by
  rw [abs_mul]
  calc |Real.sin (a / 2)| * |Real.sin d| ≤ 1 * |d| :=
        mul_le_mul (Real.abs_sin_le_one _) Real.abs_sin_le_abs (abs_nonneg _) zero_le_one
    _ = |d| := one_mul _

end Atlas.Al1005
