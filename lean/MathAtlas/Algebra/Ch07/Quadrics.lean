import Mathlib

/-!
# al.07.05 Квадрики (Вінберг, гл. 7 §5, с. 309–323)

* лема 1 (18) — перенос початку в афінно-квадратичній функції (`lemma1`);
* означення 2 — o центр ⇔ лінійна частина нульова, char K ≠ 2 (`center_iff`);
* пропозиція 1 — пряма перетинає квадрику не більш ніж у двох точках (`prop1`);
* зауваження 1 — над 𝔽₃ два непропорційні рівняння задають ту саму коніку (`remark1`,
  `remark1_points`).
-/

namespace Atlas.Al0705

/-- Лема 1 (18): `Q(a + x) = q(x) + (2q̇(a, x) + l(x)) + (q(a) + l(a) + c)` для `q(x) = B x x`
з симетричною білінійною `B`. -/
theorem lemma1 {K V : Type*} [Field K] [AddCommGroup V] [Module K V]
    (B : LinearMap.BilinForm K V) (hB : ∀ x y, B x y = B y x) (l : V →ₗ[K] K) (c : K)
    (a x : V) :
    B (a + x) (a + x) + l (a + x) + c = B x x + (2 * B a x + l x) + (B a a + l a + c) := by
  simp only [map_add, LinearMap.add_apply]
  rw [hB x a]
  ring

/-- Означення 2, (21) ⇔ d_oQ = 0: у векторизованій формі з початком у `o` точка `o` — центр
`Q = q + l + c` (тобто `Q(x) = Q(−x)` для всіх `x`) тоді й лише тоді, коли `l = 0`. -/
theorem center_iff {K V : Type*} [Field K] [AddCommGroup V] [Module K V] (h2 : (2 : K) ≠ 0)
    (q : V → K) (hq : ∀ x, q (-x) = q x) (l : V →ₗ[K] K) (c : K) :
    (∀ x, q x + l x + c = q (-x) + l (-x) + c) ↔ l = 0 := by
  constructor
  · intro h
    ext x
    have hx := h x
    rw [hq, map_neg] at hx
    have : 2 * l x = 0 := by linear_combination hx
    simpa [h2] using this
  · rintro rfl x
    simp [hq]

open Polynomial in
/-- Пропозиція 1, (23): якщо не всі коефіцієнти `t²q(x) + tl(x) + c` нульові, рівняння має не
більше двох коренів — пряма перетинає квадрику не більш ніж у двох точках. -/
theorem prop1 {K : Type*} [Field K] (α β γ : K) (h : ¬(α = 0 ∧ β = 0 ∧ γ = 0)) :
    {t : K | α * t ^ 2 + β * t + γ = 0}.ncard ≤ 2 := by
  set p : K[X] := C α * X ^ 2 + C β * X + C γ with hp
  have hp0 : p ≠ 0 := by
    intro h0
    apply h
    refine ⟨?_, ?_, ?_⟩
    · simpa [hp] using congrArg (fun r => r.coeff 2) h0
    · simpa [hp] using congrArg (fun r => r.coeff 1) h0
    · simpa [hp] using congrArg (fun r => r.coeff 0) h0
  classical
  have hset : {t : K | α * t ^ 2 + β * t + γ = 0} = (p.roots.toFinset : Set K) := by
    ext t
    rw [Finset.mem_coe, Multiset.mem_toFinset, mem_roots hp0, IsRoot.def, hp]
    simp
  rw [hset, Set.ncard_coe_finset]
  exact (Multiset.toFinset_card_le _).trans ((card_roots' p).trans natDegree_quadratic_le)

/-- Зауваження 1: над `𝔽₃` рівняння `x² + xy + 1 = 0` і `y² + xy + 1 = 0` мають ті самі
розв'язки. -/
theorem remark1 : ∀ x y : ZMod 3, x ^ 2 + x * y + 1 = 0 ↔ y ^ 2 + x * y + 1 = 0 := by
  decide

/-- … і ці розв'язки — рівно `(1, 1)` і `(2, 2)`. -/
theorem remark1_points :
    ∀ x y : ZMod 3, x ^ 2 + x * y + 1 = 0 ↔ (x = 1 ∧ y = 1) ∨ (x = 2 ∧ y = 2) := by
  decide

end Atlas.Al0705
