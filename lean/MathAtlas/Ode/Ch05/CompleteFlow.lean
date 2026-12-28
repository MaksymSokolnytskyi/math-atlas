import Mathlib

/-!
# Арнольд, гл. 5, §35. Фазовий потік, заданий векторним полем

Склеювання потоку з малих кроків; поле `ẋ = Ax` на нескінченності; рівняння, що сортує; коли проста деформація
складається; спінове відлуння.
-/

namespace Atlas.De0535

/-- П. 3: якщо `gᵗ` — група перетворень, то `gᵗ = (g^{t/N})^N`. -/
theorem small_steps {M : Type*} (g : ℝ → M → M) (h0 : g 0 = id) (h : ∀ s t, g (s + t) = g s ∘ g t) (t : ℝ) {N : ℕ}
    (hN : N ≠ 0) : g t = (g (t / N))^[N] := by
  have k : ∀ n : ℕ, (g (t / N))^[n] = g (n * (t / N)) := by
    intro n
    induction n with
    | zero => simp [h0]
    | succ n ih =>
      rw [Function.iterate_succ', ih, ← h]
      congr 1
      push_cast
      ring
  rw [k N]
  congr 1
  field_simp

/-- П. 4, лема: у карті `y₁ = 1/x₁` швидкість на нескінченно далекій площині `y₁ = 0` дотикається до неї. -/
theorem tangent_at_infinity {x v : ℝ → ℝ} {t : ℝ} (hx : HasDerivAt x (v t) t) (h : x t ≠ 0) :
    HasDerivAt (fun s => (x s)⁻¹) (-(x t)⁻¹ * (v t / x t)) t := by
  have := hx.inv h
  convert this using 1
  field_simp

/-- Задача 1: `tr(HN)` не спадає вздовж `Ḣ = [H, [H, N]]`: похідна — сума квадратів елементів `[H, N]`. -/
theorem sorting_grows {n : Type*} [Fintype n] [DecidableEq n] {H N K : Matrix n n ℝ} (hK : K = H * N - N * H)
    (hs : K.transpose = -K) : 0 ≤ ((H * K - K * H) * N).trace := by
  have e : ((H * K - K * H) * N).trace = (K.transpose * K).trace := by
    rw [hs, Matrix.sub_mul, Matrix.trace_sub, Matrix.mul_assoc K H N, Matrix.mul_assoc H K N, Matrix.trace_mul_comm H,
      Matrix.mul_assoc K N H, ← Matrix.trace_sub, ← Matrix.mul_sub, Matrix.neg_mul, ← Matrix.mul_neg]
    congr 2
    rw [hK]
    abel
  rw [e, Matrix.trace]
  refine Finset.sum_nonneg fun i _ => ?_
  simp only [Matrix.diag_apply, Matrix.mul_apply, Matrix.transpose_apply]
  exact Finset.sum_nonneg fun j _ => mul_self_nonneg _

/-- Задача 2: якобіан `1 − d·s·e^{−s²/2}` (σ = 1) додатний скрізь, якщо `d² < e`. -/
theorem no_fold {d s : ℝ} (h : d ^ 2 < Real.exp 1) : d * (s * Real.exp (-(s ^ 2 / 2))) < 1 := by
  have h1 : s ^ 2 * Real.exp (-s ^ 2) ≤ Real.exp (-1) := by
    have := Real.add_one_le_exp (s ^ 2 - 1)
    calc s ^ 2 * Real.exp (-s ^ 2) ≤ Real.exp (s ^ 2 - 1) * Real.exp (-s ^ 2) :=
          mul_le_mul_of_nonneg_right (by linarith) (Real.exp_pos _).le
      _ = Real.exp (-1) := by rw [← Real.exp_add]; congr 1; ring
  have h2 : (s * Real.exp (-(s ^ 2 / 2))) ^ 2 = s ^ 2 * Real.exp (-s ^ 2) := by
    rw [mul_pow, ← Real.exp_natCast_mul]
    congr 2
    push_cast
    ring
  have h3 : (d * (s * Real.exp (-(s ^ 2 / 2)))) ^ 2 < 1 := by
    rw [mul_pow, h2]
    calc _ ≤ d ^ 2 * Real.exp (-1) := mul_le_mul_of_nonneg_left h1 (sq_nonneg d)
      _ < Real.exp 1 * Real.exp (-1) := mul_lt_mul_of_pos_right h (Real.exp_pos _)
      _ = 1 := by rw [← Real.exp_add]; simp
  exact (abs_lt.1 ((sq_lt_one_iff_abs_lt_one _).1 h3)).2

/-- Задача 4: обертання, відбиття, те саме обертання — і всі фази знову однакові, хоч якою була швидкість `w`. -/
theorem echo (w τ : ℝ) :
    Complex.exp (w * τ * Complex.I) * (starRingEnd ℂ) (Complex.exp (w * τ * Complex.I)) = 1 := by
  rw [← Complex.exp_conj, ← Complex.exp_add]
  simp

end Atlas.De0535
