import Mathlib

/-!
# de.02.09 Фазові криві автономної системи (Арнольд, §9, с. 120–124)

* зсув розв'язку в часі; дві фазові криві зі спільною точкою збігаються;
* розв'язок, що двічі набув одного значення, періодичний;
* множина періодів — замкнена підгрупа прямої, тому вона `{0}`, `aℤ` або `ℝ`;
* задачі: сарос, заставка.
-/

namespace Atlas.De0209

open Set
open scoped NNReal

section
variable {E : Type*} [NormedAddCommGroup E] [NormedSpace ℝ E] {v : E → E} {φ ψ : ℝ → E}

/-- П. 2: якщо `φ` — розв'язок `ẋ = v(x)`, то й `t ↦ φ(t + s)` — розв'язок. -/
theorem time_shift (h : ∀ t, HasDerivAt φ (v (φ t)) t) (s t : ℝ) :
    HasDerivAt (fun u => φ (u + s)) (v (φ (t + s))) t :=
  (h (t + s)).comp_add_const t s

/-- П. 2, наслідок: `φ(a) = ψ(b)` ⇒ `ψ` — це `φ`, зсунута на `a − b`. -/
theorem phase_curves_coincide {k : ℝ≥0} (hv : LipschitzWith k v)
    (hφ : ∀ t, HasDerivAt φ (v (φ t)) t) (hψ : ∀ t, HasDerivAt ψ (v (ψ t)) t) {a b : ℝ}
    (h : φ a = ψ b) : ψ = fun t => φ (t + (a - b)) := by
  refine ODE_solution_unique_univ (v := fun _ => v) (s := fun _ => univ) (K := k) (t₀ := b)
    (fun _ => hv.lipschitzOnWith) (fun t => ⟨hψ t, mem_univ _⟩)
    (fun t => ⟨time_shift hφ (a - b) t, mem_univ _⟩) ?_
  simp [h]

/-- П. 3, лема 1: `φ(a) = φ(b)` ⇒ `φ` має період `b − a`. -/
theorem periodic_of_return {k : ℝ≥0} (hv : LipschitzWith k v)
    (hφ : ∀ t, HasDerivAt φ (v (φ t)) t) {a b : ℝ} (h : φ a = φ b) :
    Function.Periodic φ (b - a) := by
  have e := phase_curves_coincide hv hφ hφ h.symm
  intro t
  exact (congrFun e t).symm

/-- П. 3: якщо розв'язок пройшов через рівновагу, він сталий. -/
theorem constant_of_equilibrium {k : ℝ≥0} (hv : LipschitzWith k v)
    (hφ : ∀ t, HasDerivAt φ (v (φ t)) t) {a : ℝ} (h : v (φ a) = 0) (t : ℝ) : φ t = φ a := by
  have hc : ∀ t, HasDerivAt (fun _ : ℝ => φ a) (v ((fun _ : ℝ => φ a) t)) t := fun t => by
    simpa [h] using hasDerivAt_const t (φ a)
  exact congrFun (phase_curves_coincide hv hc hφ (a := a) (b := a) rfl) t

end

/-- П. 3, лема 2: періоди відображення утворюють підгрупу. -/
def periods {M : Type*} (f : ℝ → M) : AddSubgroup ℝ where
  carrier := {T | Function.Periodic f T}
  zero_mem' := fun t => by simp
  add_mem' := fun ha hb => ha.add_period hb
  neg_mem' := fun ha => ha.neg

/-- П. 3, лема 3: для неперервного відображення ця підгрупа замкнена. -/
theorem periods_closed {M : Type*} [TopologicalSpace M] [T2Space M] {f : ℝ → M}
    (hf : Continuous f) : IsClosed (periods f : Set ℝ) := by
  have e : (periods f : Set ℝ) = ⋂ t, {T | f (t + T) = f t} := by
    ext T
    simp [periods, Function.Periodic]
  rw [e]
  exact isClosed_iInter fun t => isClosed_eq (by fun_prop) continuous_const

/-- П. 3, лема 4: періоди — або вся пряма, або всі кратні одного числа (можливо, нуля). -/
theorem periods_classified {M : Type*} [TopologicalSpace M] [T2Space M] {f : ℝ → M}
    (hf : Continuous f) : periods f = ⊤ ∨ ∃ T, periods f = AddSubgroup.zmultiples T := by
  rcases (periods f).dense_or_isCyclic with h | ⟨T, h⟩
  · left
    have e : (periods f : Set ℝ) = univ := by
      rw [← (periods_closed hf).closure_eq]
      exact h.closure_eq
    exact SetLike.coe_injective (by simpa using e)
  · right
    refine ⟨(T : ℝ), le_antisymm (fun x hx => ?_) ?_⟩
    · obtain ⟨n, hn⟩ := h ⟨x, hx⟩
      exact AddSubgroup.mem_zmultiples_iff.2 ⟨n, by simpa using congrArg Subtype.val hn⟩
    · rw [AddSubgroup.zmultiples_le]
      exact T.2

/-- Задача 1: 223 синодичні місяці й 242 драконічні різняться менш ніж на годину. -/
theorem saros : |223 * (29.530589 : ℝ) - 242 * 27.212221| < 1 / 24 := by
  rw [abs_lt]; constructor <;> norm_num

/-- Задача 2: заставка повертається в той самий кут через `НСК(1720, 960)` кадрів. -/
theorem screensaver : Nat.lcm 1720 960 = 41280 ∧ Nat.gcd 1720 960 = 40 := by decide

end Atlas.De0209
