import Mathlib

/-!
Шварц, «Анализ», т. 1, гл. III §2 — дійсні функції дійсної змінної: розриви першого роду,
похідна, теореми Ролля, Лагранжа, Тейлора, монотонні й опуклі функції, теорема Дарбу.
Нотатка: vault/analysis/03-differential-calculus/03.02-real-functions/an.03.02 Real functions of a real variable. One-sided continuity.md
-/

namespace Atlas.An0302

open Set

/-- Монотонна функція неперервна всюди, крім не більш ніж зліченної множини
(наслідок теореми 3). -/
theorem monotone_countable_discontinuities {f : ℝ → ℝ} (hf : Monotone f) :
    {x | ¬ContinuousAt f x}.Countable :=
  hf.countable_not_continuousAt

/-- Функція, що має похідну в точці, неперервна в ній. -/
theorem continuous_of_deriv {f : ℝ → ℝ} {f' a : ℝ} (h : HasDerivAt f f' a) : ContinuousAt f a :=
  h.continuousAt

/-- Теорема 4 (Ролль). -/
theorem rolle {f : ℝ → ℝ} {a b : ℝ} (hab : a < b) (hc : ContinuousOn f (Icc a b))
    (h : f a = f b) : ∃ c ∈ Ioo a b, deriv f c = 0 :=
  exists_deriv_eq_zero hab hc h

/-- Теорема 5 (формула скінченних приростів), (III, 2; 1). -/
theorem mean_value (f : ℝ → ℝ) {a b : ℝ} (hab : a < b) (hc : ContinuousOn f (Icc a b))
    (hd : DifferentiableOn ℝ f (Ioo a b)) : ∃ c ∈ Ioo a b, deriv f c = (f b - f a) / (b - a) :=
  exists_deriv_eq_slope f hab hc hd

/-- Теорема 6 (Тейлор із залишком у формі Лагранжа), (III, 2; 3). -/
theorem taylor_lagrange {f : ℝ → ℝ} {x₀ x : ℝ} {n : ℕ} (hx : x₀ ≠ x)
    (hf : ContDiffOn ℝ n f (uIcc x₀ x))
    (hd : DifferentiableOn ℝ (iteratedDerivWithin n f (uIcc x₀ x)) (uIoo x₀ x)) :
    ∃ c ∈ uIoo x₀ x, f x - taylorWithinEval f n (uIcc x₀ x) x₀ x =
      iteratedDerivWithin (n + 1) f (uIcc x₀ x) c * (x - x₀) ^ (n + 1) / (n + 1).factorial :=
  taylor_mean_remainder_lagrange hx hf hd

/-- Теорема 7: похідна `≥ 0` ⇒ функція зростає. -/
theorem monotone_of_deriv {D : Set ℝ} (hD : Convex ℝ D) {f : ℝ → ℝ} (hc : ContinuousOn f D)
    (hd : DifferentiableOn ℝ f (interior D)) (h : ∀ x ∈ interior D, 0 ≤ deriv f x) :
    MonotoneOn f D :=
  monotoneOn_of_deriv_nonneg hD hc hd h

/-- Зауваження 1° до теореми 7: `x³` строго зростає, хоча `(x³)' = 0` у нулі. -/
theorem cube_strictMono : StrictMono (fun x : ℝ => x ^ 3) := Odd.strictMono_pow (by decide)

theorem cube_deriv_zero : deriv (fun x : ℝ => x ^ 3) 0 = 0 := by simp

/-- Теорема Дарбу: похідна набуває всіх проміжних значень. -/
theorem darboux {a b : ℝ} {f f' : ℝ → ℝ} (hab : a ≤ b)
    (hf : ∀ x ∈ Icc a b, HasDerivWithinAt f (f' x) (Icc a b) x) {m : ℝ} (h1 : f' a < m)
    (h2 : m < f' b) : m ∈ f' '' Ioo a b :=
  exists_hasDerivWithinAt_eq_of_gt_of_lt hab hf h1 h2

/-- Теорема 7₂, 1°: опукла функція неперервна у внутрішності інтервалу. -/
theorem convex_continuous {I : Set ℝ} {f : ℝ → ℝ} (h : ConvexOn ℝ I f) :
    ContinuousOn f (interior I) :=
  h.continuousOn_interior

/-- (III, 2; 10): кутові коефіцієнти хорд опуклої функції зростають. -/
theorem slopes_increase {I : Set ℝ} {f : ℝ → ℝ} (h : ConvexOn ℝ I f) {x y z : ℝ} (hx : x ∈ I)
    (hz : z ∈ I) (hxy : x < y) (hyz : y < z) :
    (f y - f x) / (y - x) ≤ (f z - f y) / (z - y) :=
  h.slope_mono_adjacent hx hz hxy hyz

/-- Теорема 7₂, 2° (обернене): похідна зростає ⇒ функція опукла. -/
theorem convex_of_deriv_mono {D : Set ℝ} (hD : Convex ℝ D) {f : ℝ → ℝ} (hc : ContinuousOn f D)
    (hd : DifferentiableOn ℝ f (interior D)) (hm : MonotoneOn (deriv f) (interior D)) :
    ConvexOn ℝ D f :=
  hm.convexOn_of_deriv hD hc hd

/-- … і `f'' ≥ 0` ⇒ опукла. -/
theorem convex_of_deriv2 {D : Set ℝ} (hD : Convex ℝ D) {f : ℝ → ℝ} (hc : ContinuousOn f D)
    (hd : DifferentiableOn ℝ f (interior D)) (hd2 : DifferentiableOn ℝ (deriv f) (interior D))
    (h : ∀ x ∈ interior D, 0 ≤ deriv^[2] f x) : ConvexOn ℝ D f :=
  convexOn_of_deriv2_nonneg hD hc hd hd2 h

/-- Нерівність Єнсена (III, 2; 7). -/
theorem jensen {ι : Type*} {I : Set ℝ} {f : ℝ → ℝ} (h : ConvexOn ℝ I f) (t : Finset ι)
    (w p : ι → ℝ) (hw : ∀ i ∈ t, 0 ≤ w i) (hw1 : ∑ i ∈ t, w i = 1) (hp : ∀ i ∈ t, p i ∈ I) :
    f (∑ i ∈ t, w i • p i) ≤ ∑ i ∈ t, w i • f (p i) :=
  h.map_sum_le hw hw1 hp

end Atlas.An0302
