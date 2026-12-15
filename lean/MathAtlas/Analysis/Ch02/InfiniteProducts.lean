import Mathlib

/-!
# Шварц, гл. II §16: нескінченні добутки чисел і функцій

У mathlib добуток `∏'` означено, як і суму, через скінченні піддобутки (`HasProd`, `Multipliable`),
і, на відміну від Шварца, границя 0 не виключається. Тому «збіжність» у сенсі Шварца
(границя ≠ 0) формулюємо окремо.
-/

namespace Atlas.An0216

open Filter Topology

/-- (II, 16; 3): `(1 + 1/1)(1 + 1/2)⋯(1 + 1/n) = n + 1` — добуток розбіжний до `+∞`. -/
theorem harmonic_plus (n : ℕ) : ∏ i ∈ Finset.range n, (1 + 1 / ((i : ℝ) + 1)) = n + 1 := by
  induction n with
  | zero => simp
  | succ n ih =>
    rw [Finset.prod_range_succ, ih]
    field_simp
    push_cast
    ring

/-- (II, 16; 3): `(1 - 1/2)(1 - 1/3)⋯(1 - 1/(n+1)) = 1/(n+1)` — добуток «розбіжний до 0». -/
theorem harmonic_minus (n : ℕ) :
    ∏ i ∈ Finset.range n, (1 - 1 / ((i : ℝ) + 2)) = 1 / ((n : ℝ) + 1) := by
  induction n with
  | zero => simp
  | succ n ih =>
    rw [Finset.prod_range_succ, ih]
    field_simp
    push_cast
    ring

/-- Теорема 70 (⇐): якщо `Σ |vₙ|` збігається, то добуток `∏ (1 + vₙ)` збігається. -/
theorem multipliable_of_summable_abs {v : ℕ → ℝ} (h : Summable fun n => |v n|) :
    Multipliable fun n => 1 + v n :=
  multipliable_one_add_of_summable (by simpa using h)

/-- Теорема 70 мовою теореми 69: `Σ vₙ` абсолютно збіжний ⇒ збіжний ряд логарифмів. -/
theorem summable_log {v : ℕ → ℝ} (h : Summable v) : Summable fun n => Real.log (1 + v n) :=
  Real.summable_log_one_add_of_summable h

/-- Теорема 71 (Ейлер): `ζ(s) = ∏_p (1 - p^{-s})⁻¹` при `Re s > 1`. -/
theorem euler_product {s : ℂ} (hs : 1 < s.re) :
    ∏' p : Nat.Primes, (1 - (p : ℂ) ^ (-s))⁻¹ = riemannZeta s :=
  riemannZeta_eulerProduct_tprod hs

/-- Наслідок теореми 71: `ζ(s) ≠ 0` при `Re s > 1`. -/
theorem zeta_ne_zero {s : ℂ} (hs : 1 < s.re) : riemannZeta s ≠ 0 :=
  riemannZeta_ne_zero_of_one_lt_re hs

/-- `ζ(2) = π²/6` (Ейлер). -/
theorem zeta_two : riemannZeta 2 = (Real.pi : ℂ) ^ 2 / 6 :=
  riemannZeta_two

/-- Наслідок теореми 72: простих чисел нескінченно багато. -/
theorem primes_infinite : {p | Nat.Prime p}.Infinite :=
  Nat.infinite_setOfPred_prime

/-- Наслідок теореми 72: ряд `Σ 1/p` по простих розбіжний. -/
theorem primes_reciprocal_diverges : ¬ Summable fun p : Nat.Primes => 1 / (p : ℝ) :=
  Nat.Primes.not_summable_one_div

/-- Добуток функцій: формула Ейлера `sin πx = πx ∏ (1 - x²/n²)` (поточково). -/
theorem euler_sine (x : ℝ) :
    Tendsto (fun n => Real.pi * x * ∏ j ∈ Finset.range n, (1 - x ^ 2 / ((j : ℝ) + 1) ^ 2))
      atTop (𝓝 (Real.sin (Real.pi * x))) :=
  Real.tendsto_euler_sin_prod x

/-- Добуток Валліса `∏ 4n²/(4n² − 1) → π/2`. -/
theorem wallis : Tendsto Real.Wallis.W atTop (𝓝 (Real.pi / 2)) :=
  Real.Wallis.tendsto_W_nhds_pi_div_two

end Atlas.An0216
