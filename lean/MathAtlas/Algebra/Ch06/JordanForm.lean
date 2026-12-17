import Mathlib

/-!
# Вінберг, гл. 6 §4 — жорданова форма

* кореневі вектори й підпростори: означення 1 (`root_iff`), власні ⊂ кореневі (`eigen_le_root`),
  `(𝒜 − λℰ)^{m−1}e` — власний (`eigen_of_height`);
* пропозиція 2: незалежність кореневих підпросторів (`prop2`);
* теорема 1 над алгебраїчно замкненим полем: кореневі підпростори породжують `V` (`thm1`);
* пропозиція 3: `e, Ne, …, N^{m−1}e` лінійно незалежні (`prop3`);
* жорданова клітка: `J(0)₃³ = 0` (`nilpotent_block3`), задача 3 для `2 × 2` (`transpose_similar2`).
-/

open Module

namespace Atlas.Al0604

variable {K V : Type*} [Field K] [AddCommGroup V] [Module K V]

/-- Означення 1: `e` — кореневий вектор з числом `λ` ⇔ `(𝒜 − λℰ)ᵐ e = 0` для деякого `m`. -/
theorem root_iff (f : End K V) (μ : K) (e : V) :
    e ∈ f.maxGenEigenspace μ ↔ ∃ k : ℕ, ((f - μ • 1) ^ k) e = 0 :=
  Module.End.mem_maxGenEigenspace f μ e

/-- Власні вектори — кореневі висоти 1: `V_λ ⊂ V^λ`. -/
theorem eigen_le_root (f : End K V) (μ : K) : f.eigenspace μ ≤ f.maxGenEigenspace μ := by
  intro x hx
  rw [root_iff]
  refine ⟨1, ?_⟩
  rw [Module.End.mem_eigenspace_iff] at hx
  simp [hx]

/-- Якщо `(𝒜 − λℰ)^{m+1} e = 0`, то `v = (𝒜 − λℰ)ᵐ e` задовольняє `𝒜v = λv`. -/
theorem eigen_of_height (f : End K V) (μ : K) (e : V) (m : ℕ)
    (hm : ((f - μ • 1) ^ (m + 1)) e = 0) :
    f (((f - μ • 1) ^ m) e) = μ • ((f - μ • 1) ^ m) e := by
  have h : (f - μ • 1) (((f - μ • 1) ^ m) e) = 0 := by
    rw [← mul_apply_eq_comp, ← pow_succ']
    exact hm
  rw [LinearMap.sub_apply, LinearMap.smul_apply, one_apply_eq_self, sub_eq_zero] at h
  exact h

/-- Пропозиція 2: кореневі підпростори, що відповідають різним числам, незалежні. -/
theorem prop2 (f : End K V) : iSupIndep f.maxGenEigenspace :=
  Module.End.independent_maxGenEigenspace f

/-- Теорема 1 (над алгебраїчно замкненим полем, де `f_𝒜` розкладається на лінійні множники):
кореневі підпростори породжують `V`; разом з пропозицією 2 — пряма сума. -/
theorem thm1 [IsAlgClosed K] [FiniteDimensional K V] (f : End K V) :
    ⨆ μ : K, f.maxGenEigenspace μ = ⊤ :=
  Module.End.iSup_maxGenEigenspace_eq_top f

/-- Допоміжне: `N^a (N^b e) = N^{a+b} e`. -/
theorem pow_pow_apply (N : End K V) (a b : ℕ) (e : V) : (N ^ a) ((N ^ b) e) = (N ^ (a + b)) e := by
  rw [← mul_apply_eq_comp, ← pow_add]

/-- Пропозиція 3: якщо `Nᵐ e = 0`, а `N^{m−1} e ≠ 0`, то `e, Ne, …, N^{m−1}e` лінійно незалежні. -/
theorem prop3 (N : End K V) (e : V) (m : ℕ) (hm : (N ^ (m + 1)) e = 0) (hne : (N ^ m) e ≠ 0) :
    LinearIndependent K (fun i : Fin (m + 1) => (N ^ (i : ℕ)) e) := by
  rw [Fintype.linearIndependent_iff]
  intro g hg
  by_contra hcon
  push Not at hcon
  -- найменший індекс з ненульовим коефіцієнтом
  classical
  let P : ℕ → Prop := fun k => ∃ i : Fin (m + 1), (i : ℕ) = k ∧ g i ≠ 0
  have hP : ∃ k, P k := by
    obtain ⟨i, hi⟩ := hcon
    exact ⟨i, i, rfl, hi⟩
  obtain ⟨i₀, hi₀, hg₀⟩ := Nat.find_spec hP
  have hmin : ∀ j : Fin (m + 1), (j : ℕ) < Nat.find hP → g j = 0 := by
    intro j hj
    by_contra h
    exact Nat.find_min hP hj ⟨j, rfl, h⟩
  -- застосовуємо N^{m − i₀}
  have happ := congrArg (N ^ (m - (i₀ : ℕ))) hg
  rw [map_sum, map_zero] at happ
  have hterm : ∀ j : Fin (m + 1),
      (N ^ (m - (i₀ : ℕ))) (g j • (N ^ (j : ℕ)) e) = if j = i₀ then g j • (N ^ m) e else 0 := by
    intro j
    rw [map_smul, pow_pow_apply]
    split_ifs with hj
    · rw [hj, Nat.sub_add_cancel (Nat.lt_succ_iff.1 i₀.isLt)]
    · rcases lt_or_gt_of_ne (Fin.val_ne_of_ne hj) with hlt | hgt
      · rw [hmin j (hi₀ ▸ hlt), zero_smul]
      · have hz : (N ^ (m - (i₀ : ℕ) + (j : ℕ))) e = 0 := by
          obtain ⟨d, hd⟩ : ∃ d, m - (i₀ : ℕ) + (j : ℕ) = d + (m + 1) := ⟨m - (i₀ : ℕ) + j - (m + 1), by
            have := i₀.isLt; have := j.isLt; omega⟩
          rw [hd, pow_add, mul_apply_eq_comp, hm, map_zero]
        rw [hz, smul_zero]
  simp only [hterm, Finset.sum_ite_eq', Finset.mem_univ, ite_true] at happ
  exact hg₀ ((smul_eq_zero.1 happ).resolve_right hne)

/-- Нільпотентна жорданова клітка порядку 3: `J(0)³ = 0`, `J(0)² ≠ 0` (висота 3). -/
theorem nilpotent_block3 :
    (!![0, 1, 0; 0, 0, 1; 0, 0, 0] : Matrix (Fin 3) (Fin 3) ℚ) ^ 3 = 0 ∧
      (!![0, 1, 0; 0, 0, 1; 0, 0, 0] : Matrix (Fin 3) (Fin 3) ℚ) ^ 2 ≠ 0 := by
  constructor
  · ext i j
    fin_cases i <;> fin_cases j <;> simp [pow_succ, Matrix.mul_apply, Fin.sum_univ_three]
  · intro h
    have := congrFun (congrFun h 0) 2
    simp [pow_succ, Matrix.mul_apply, Fin.sum_univ_three] at this

/-- Задача 3 для клітки `2 × 2`: `P J(λ) P = J(λ)ᵀ` з `P = P⁻¹` — перестановкою базису. -/
theorem transpose_similar2 (μ : ℚ) :
    let P : Matrix (Fin 2) (Fin 2) ℚ := !![0, 1; 1, 0]
    let J : Matrix (Fin 2) (Fin 2) ℚ := !![μ, 1; 0, μ]
    P * J * P = J.transpose ∧ P * P = 1 := by
  constructor
  · ext i j
    fin_cases i <;> fin_cases j <;> simp [Matrix.mul_apply, Fin.sum_univ_two]
  · ext i j
    fin_cases i <;> fin_cases j <;> simp [Matrix.mul_apply, Fin.sum_univ_two]

end Atlas.Al0604
