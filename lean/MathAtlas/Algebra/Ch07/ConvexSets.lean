import Mathlib

/-!
# al.07.03 Опуклі множини (Вінберг, гл. 7 §3, с. 290–301)

* пропозиція 1 — опукла множина містить опуклі комбінації своїх точок (`prop1`);
* пропозиція 2 і мінімальність оболонки (`prop2`, `hull_min`);
* теорема Каратеодорі (вправа; `caratheodory`);
* пропозиція 4 — відкритий відрізок від внутрішньої точки до точки замикання лежить у
  внутрішності (`prop4`); наслідок 1 і задача 1 (`cor1`, `task1`);
* теорема 2 — відокремлення точки від замкненої опуклої множини (`thm2`);
* теорема 3 — Крейн — Мільман (`thm3`);
* теорема 6 — максимум лінійної функції на оболонці скінченної множини досягається в її точці
  (`thm6`).
-/

namespace Atlas.Al0703

open Set

section Algebraic

variable {E : Type*} [AddCommGroup E] [Module ℝ E]

/-- Пропозиція 1: опукла множина містить усі опуклі комбінації своїх точок. -/
theorem prop1 {s : Set E} (hs : Convex ℝ s) {ι : Type*} {t : Finset ι} {w : ι → ℝ} {z : ι → E}
    (h0 : ∀ i ∈ t, 0 ≤ w i) (h1 : ∑ i ∈ t, w i = 1) (hz : ∀ i ∈ t, z i ∈ s) :
    ∑ i ∈ t, w i • z i ∈ s :=
  hs.sum_mem h0 h1 hz

/-- Пропозиція 2: `conv M` опукла. -/
theorem prop2 (s : Set E) : Convex ℝ (convexHull ℝ s) :=
  convex_convexHull ℝ s

/-- `conv M` — найменша опукла множина, що містить `M`. -/
theorem hull_min {s t : Set E} (hst : s ⊆ t) (ht : Convex ℝ t) : convexHull ℝ s ⊆ t :=
  convexHull_min hst ht

/-- Теорема Каратеодорі: оболонка — об'єднання оболонок афінно незалежних підмножин (симплексів). -/
theorem caratheodory (s : Set E) :
    convexHull ℝ s = ⋃ (t : Finset E) (_ : ↑t ⊆ s) (_ : AffineIndependent ℝ ((↑) : t → E)),
      convexHull ℝ ↑t :=
  convexHull_eq_union

end Algebraic

section Topological

variable {E : Type*} [NormedAddCommGroup E] [NormedSpace ℝ E]

/-- Пропозиція 4: якщо `p` — внутрішня точка опуклого `M`, а `q ∈ M̄`, то всі точки відкритого
відрізка `pq` — внутрішні. -/
theorem prop4 {s : Set E} (hs : Convex ℝ s) {p q : E} (hp : p ∈ interior s) (hq : q ∈ closure s) :
    openSegment ℝ p q ⊆ interior s :=
  hs.openSegment_interior_closure_subset_interior hp hq

/-- Наслідок 1: внутрішність опуклої множини опукла. -/
theorem cor1 {s : Set E} (hs : Convex ℝ s) : Convex ℝ (interior s) :=
  hs.interior

/-- Задача 1: замикання опуклої множини опукле. -/
theorem task1 {s : Set E} (hs : Convex ℝ s) : Convex ℝ (closure s) :=
  hs.closure

/-- Теорема 2 (у формі відокремлення): точку поза замкненою опуклою множиною відокремлює
неперервна лінійна функція. -/
theorem thm2 {s : Set E} (hs : Convex ℝ s) (hc : IsClosed s) {q : E} (hq : q ∉ s) :
    ∃ (f : E →L[ℝ] ℝ) (u : ℝ), (∀ a ∈ s, f a < u) ∧ u < f q :=
  geometric_hahn_banach_closed_point hs hc hq

/-- Теорема 3 (Крейн — Мільман): компактна опукла множина — замикання оболонки крайніх точок
(у скінченновимірному просторі замикання зайве). -/
theorem thm3 {s : Set E} (hk : IsCompact s) (hs : Convex ℝ s) :
    closure (convexHull ℝ (s.extremePoints ℝ)) = s :=
  closure_convexHull_extremePoints hk hs

end Topological

/-- Теорема 6: лінійна функція на оболонці множини `s` не перевищує свого значення в деякій
точці `s` — максимум досягається у «вершині». -/
theorem thm6 {E : Type*} [AddCommGroup E] [Module ℝ E] (f : E →ₗ[ℝ] ℝ) {s : Set E} {x : E}
    (hx : x ∈ convexHull ℝ s) : ∃ y ∈ s, f x ≤ f y :=
  (f.convexOn (convex_convexHull ℝ s)).exists_ge_of_mem_convexHull (subset_convexHull ℝ s) hx

end Atlas.Al0703
