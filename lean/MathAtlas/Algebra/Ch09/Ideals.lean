import Mathlib

/-!
# al.09.02 Ідеали й факторкільця (Вінберг, гл. 9 §2, с. 386–395)

* теорема 1: `A/Ker f ≅ B` для сюр'єктивного `f` (`first_iso`);
* теорема 2: евклідове кільце — кільце головних ідеалів (`euclidean_pid`);
* теорема 3: НСД і його подання `d = ax + by` (`bezout`);
* теорема 4: `A/(u)` — поле, якщо `u` простий (`quotient_field`); складений `u` дає дільники нуля;
* теорема 5: `A/(uv) ≅ A/(u) × A/(v)` (`crt`);
* приклад 13: просте `p ≢ 3 (mod 4)` — сума двох квадратів (`two_squares`);
* задача 3: добуток двох різних простих не задовольняє наївний обернений Ферма (`two_primes`).
-/

namespace Atlas.Al0902

/-- Теорема 1. -/
noncomputable def first_iso {A B : Type*} [CommRing A] [CommRing B] (f : A →+* B)
    (hf : Function.Surjective f) : A ⧸ RingHom.ker f ≃+* B :=
  RingHom.quotientKerEquivOfSurjective hf

/-- Теорема 2. -/
theorem euclidean_pid (A : Type*) [EuclideanDomain A] : IsPrincipalIdealRing A :=
  inferInstance

/-- Теорема 3: `(x, y) = (d)` дає спільний дільник вигляду `ax + by`. -/
theorem bezout {A : Type*} [CommRing A] [IsPrincipalIdealRing A] (x y : A) :
    ∃ d a b : A, a * x + b * y = d ∧ d ∣ x ∧ d ∣ y := by
  obtain ⟨d, hd⟩ := (IsPrincipalIdealRing.principal (Ideal.span {x, y})).principal
  have hd' : Ideal.span {x, y} = Ideal.span {d} := hd
  have h : d ∈ Ideal.span ({x, y} : Set A) := by
    rw [hd']
    exact Ideal.mem_span_singleton_self d
  obtain ⟨a, b, hab⟩ := Ideal.mem_span_pair.1 h
  have hx : x ∈ Ideal.span ({x, y} : Set A) := Ideal.subset_span (by simp)
  have hy : y ∈ Ideal.span ({x, y} : Set A) := Ideal.subset_span (by simp)
  rw [hd'] at hx hy
  exact ⟨d, a, b, hab, Ideal.mem_span_singleton.1 hx, Ideal.mem_span_singleton.1 hy⟩

/-- Теорема 4 (достатність). -/
theorem quotient_field {A : Type*} [CommRing A] [IsDomain A] [IsPrincipalIdealRing A] {u : A}
    (hu : Irreducible u) : IsField (A ⧸ Ideal.span {u}) :=
  (Ideal.Quotient.maximal_ideal_iff_isField_quotient _).1
    (PrincipalIdealRing.isMaximal_of_irreducible hu)

/-- Теорема 5. -/
noncomputable def crt {A : Type*} [CommRing A] {u v : A} (h : IsCoprime u v) :
    A ⧸ Ideal.span {u} * Ideal.span {v} ≃+* (A ⧸ Ideal.span {u}) × (A ⧸ Ideal.span {v}) :=
  Ideal.quotientMulEquivQuotientProd _ _ ((Ideal.isCoprime_span_singleton_iff u v).2 h)

/-- Приклад 13. -/
theorem two_squares {p : ℕ} [Fact p.Prime] (hp : p % 4 ≠ 3) : ∃ a b : ℕ, a ^ 2 + b ^ 2 = p :=
  Nat.Prime.sq_add_sq hp

/-- Задача 3: при `1 < p < q` число `q − 1` не ділить `pq − 1`. -/
theorem two_primes {p q : ℤ} (hp : 1 < p) (hq : p < q) : ¬ (q - 1 ∣ p * q - 1) := by
  intro h
  have h2 : q - 1 ∣ p - 1 := by
    have : p - 1 = (p * q - 1) - p * (q - 1) := by ring
    rw [this]
    exact dvd_sub h (Dvd.intro_left p rfl)
  have := Int.le_of_dvd (by linarith) h2
  linarith

end Atlas.Al0902
