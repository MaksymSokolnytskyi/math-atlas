import Mathlib

/-!
# al.07.04 Евклідові афінні простори (Вінберг, гл. 7 §4, с. 302–309)

* відстань — метрика (нерівність трикутника, `triangle`);
* відстань від точки до площини — довжина перпендикуляра, основа — ортогональна проєкція
  (`dist_to_plane`, `pythagoras`);
* означення 2: рух зберігає відстань (`motion_dist`); рухи утворюють групу (`isom_group`);
* зауваження 1 (Мазур — Улам): бієкція, що зберігає відстань, афінна (`remark1`);
* приклад 1: відбиття — інволюція з площиною нерухомих точок, що зберігає відстань до точок
  дзеркала (`ex1_involutive`, `ex1_fixed`, `ex1_dist`).
-/

namespace Atlas.Al0704

open EuclideanGeometry

variable {V P : Type*} [NormedAddCommGroup V] [InnerProductSpace ℝ V] [MetricSpace P]
  [NormedAddTorsor V P]

/-- Відстань `ρ(p, q) = |pq|` задовольняє нерівність трикутника. -/
theorem triangle (p q r : P) : dist p r ≤ dist p q + dist q r :=
  dist_triangle p q r

/-- Відстань від `p` до площини `s` (як `infDist`) досягається в ортогональній проєкції —
«основі перпендикуляра». -/
theorem dist_to_plane (s : AffineSubspace ℝ P) [Nonempty s]
    [s.direction.HasOrthogonalProjection] (p : P) :
    dist p (orthogonalProjection s p) = Metric.infDist p s :=
  dist_orthogonalProjection_eq_infDist s p

/-- Теорема Піфагора для перпендикуляра: `|q p|² = |q p₀|² + |p p₀|²`, `p₀` — основа. -/
theorem pythagoras (s : AffineSubspace ℝ P) [Nonempty s] [s.direction.HasOrthogonalProjection]
    {q : P} (p : P) (hq : q ∈ s) :
    dist q p * dist q p =
      dist q (orthogonalProjection s p) * dist q (orthogonalProjection s p) +
        dist p (orthogonalProjection s p) * dist p (orthogonalProjection s p) :=
  dist_sq_eq_dist_orthogonalProjection_sq_add_dist_orthogonalProjection_sq p hq

/-- Означення 2: рух (афінне перетворення з ортогональним диференціалом) зберігає відстань. -/
theorem motion_dist (f : P ≃ᵃⁱ[ℝ] P) (p q : P) : dist (f p) (f q) = dist p q :=
  f.dist_map p q

/-- Рухи утворюють групу `Isom S`. -/
noncomputable instance isom_group : Group (P ≃ᵃⁱ[ℝ] P) := inferInstance

/-- Зауваження 1 (теорема Мазура — Улама): бієкція, що зберігає відстань, — афінне
перетворення (а отже, рух). -/
theorem remark1 (f : P ≃ᵢ P) : ∃ g : P ≃ᵃⁱ[ℝ] P, ⇑g = ⇑f :=
  ⟨f.toRealAffineIsometryEquiv, f.coeFn_toRealAffineIsometryEquiv⟩

/-- Приклад 1: відбиття — інволюція, `r_H ∘ r_H = id`. -/
theorem ex1_involutive (s : AffineSubspace ℝ P) [Nonempty s]
    [s.direction.HasOrthogonalProjection] (p : P) : reflection s (reflection s p) = p :=
  reflection_reflection s p

/-- Приклад 1: нерухомі точки відбиття — рівно точки дзеркала. -/
theorem ex1_fixed {s : AffineSubspace ℝ P} [Nonempty s] [s.direction.HasOrthogonalProjection]
    (p : P) : reflection s p = p ↔ p ∈ s :=
  reflection_eq_self_iff p

/-- Приклад 1: точка дзеркала рівновіддалена від `p` і `r_H p`. -/
theorem ex1_dist (s : AffineSubspace ℝ P) [Nonempty s] [s.direction.HasOrthogonalProjection]
    {q : P} (hq : q ∈ s) (p : P) : dist q (reflection s p) = dist q p :=
  dist_reflection_eq_of_mem s hq p

end Atlas.Al0704
