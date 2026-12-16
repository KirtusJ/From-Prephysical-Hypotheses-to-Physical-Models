import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.LinearCombination
import Mathlib.Data.Real.Basic
import Mathlib.RingTheory.Ideal.Basic
import Mathlib.Tactic.Tauto
import Mathlib.Tactic.NormNum

namespace HiddenArrows

/- The exponents count A→B, C→A and B→C entries.  Weights are
   (1,0), (0,1), (-1,-1). The three targets have opposite weights. -/
theorem targetE (a b c : ℕ) (x : a+1 = c) (y : b = c) :
    b = a+1 ∧ c = a+1 ∧ a+b+c = 2+3*a := by omega

theorem targetP (a b c : ℕ) (x : a = c) (y : b+1 = c) :
    a = b+1 ∧ c = b+1 ∧ a+b+c = 2+3*b ∧
    ((a=1 ∧ b=0 ∧ c=1) ∨ (b≥1 ∧ c≥1)) := by omega

theorem targetQ (a b c : ℕ) (x : a = c+1) (y : b = c+1) :
    a = c+1 ∧ b = c+1 ∧ a+b+c = 2+3*c ∧
    ((a=1 ∧ b=1 ∧ c=0) ∨ (b≥1 ∧ c≥1)) := by omega

section Equations
variable {R : Type} [CommRing R]

/-- The equations agree over any commutative ring where the
    selected coefficient is invertible, including nonreduced tests. -/
theorem equations (p q l u v a b : R) (inv : v*u=1) :
    (u*(p*q)=0 ∧ q*l+a*(p*q)=0 ∧ p*l+b*(p*q)=0) ↔
    (p*q=0 ∧ q*l=0 ∧ p*l=0) := by
  constructor
  · intro h
    have h0 : p*q = 0 := calc
      p*q = (v*u)*(p*q) := by rw [inv, one_mul]
      _ = 0 := by rw [mul_assoc, h.1, mul_zero]
    exact ⟨h0, by simpa only [h0, mul_zero, add_zero] using h.2.1,
               by simpa only [h0, mul_zero, add_zero] using h.2.2⟩
  · rintro ⟨h1,h2,h3⟩
    simp [h1,h2,h3]

/-- Ideal containment equivalence keeps all the analytic components.
    The unlisted degree-E entries in the application are multiples of pq. -/
theorem sameIdealTest (I : Ideal R) (p q l u v a b : R) (inv : v*u=1) :
    (u*(p*q) ∈ I ∧ q*l+a*(p*q) ∈ I ∧ p*l+b*(p*q) ∈ I) ↔
    (p*q ∈ I ∧ q*l ∈ I ∧ p*l ∈ I) := by
  constructor
  · rintro ⟨h,j,k⟩
    have r := I.mul_mem_left v h
    rw [← mul_assoc, inv, one_mul] at r
    have s := I.sub_mem j (I.mul_mem_left a r)
    have t := I.sub_mem k (I.mul_mem_left b r)
    rw [add_sub_cancel_right] at s t
    exact ⟨r,s,t⟩
  · rintro ⟨r,s,t⟩
    exact ⟨I.mul_mem_left u r,I.add_mem s (I.mul_mem_left a r),I.add_mem t (I.mul_mem_left b r)⟩

theorem branches [IsDomain R] (p q l : R) :
    (p*q=0 ∧ q*l=0 ∧ p*l=0) ↔
    (p=0 ∧ q=0) ∨ (p=0 ∧ l=0) ∨ (q=0 ∧ l=0) := by
  simp only [mul_eq_zero]
  tauto

end Equations

/-- Degree cancellation and zero trace determine both hidden weights.
    a is the charge on A and B. c is the charge on C.
    z records the squared norm of an orthogonal addition. -/
theorem level (a c z : ℝ) (trace : 2*a+c=0) (cancel : 6+c-a=0) (hz : 0 ≤ z) :
    a=2 ∧ c= -4 ∧ (30+2*a^2+c^2+z)/18 = 3+z/18 ∧
    3 ≤ (30+2*a^2+c^2+z)/18 := by
  have ha : a=2 := by linarith
  have hc : c= -4 := by linarith
  rw [ha, hc]
  refine ⟨rfl,rfl,?_,?_⟩
  · ring
  · linarith

open Module
/-- A nonzero functional forces a proper hyperplane. -/
theorem hyperplane {k T : Type} [Field k] [AddCommGroup T] [Module k T]
    [FiniteDimensional k T] (f : T →ₗ[k] k) (n : finrank k T = 7)
    (x : T) (nz : f x ≠ 0) : finrank k (LinearMap.ker f) = 6 := by
  have onto : Function.Surjective f := by
    intro y
    refine ⟨(y / f x) • x, ?_⟩
    rw [map_smul,smul_eq_mul,div_mul_cancel₀ _ nz]
  have a := f.finrank_range_add_finrank_ker
  rw [LinearMap.range_eq_top.mpr onto, finrank_top,finrank_self,n] at a
  omega

/- A finite-index image is not enough to rule out torsion. The missing
   integral functional is essential. The hypothesis index2 is the
   two-coset description of a quotient of order two. -/
section Descent
variable {X Y : Type} [AddCommGroup X] [AddCommGroup Y]

theorem noTorsion (f : X →+ Y) (inj : Function.Injective f)
    (free : ∀ (x : X) (n : ℕ), 0 < n → n • x = 0 → x = 0)
    (index2 : ∀ t : Y, (¬∃ a, f a = t) → ∀ y : Y, ∃ a, f a = y ∨ t + f a = y)
    (miss : ∃ u : X →+ ℤ, ∀ v : Y →+ ℤ, v.comp f ≠ u)
    (t : Y) (n : ℕ) (hn : 0 < n) (htor : n • t = 0) : t = 0 := by
  by_contra ht
  have out : ¬∃ a, f a = t := by
    rintro ⟨a, ha⟩
    have h : n • a = 0 := inj (by rw [map_nsmul, ha, htor, map_zero])
    exact ht (by rw [← ha, free a n hn h, map_zero])
  have twice : t+t=0 := by
    obtain ⟨a, ha | ha⟩ := index2 t out (t+t)
    · have h : n • a = 0 := inj (by rw [map_nsmul, ha, nsmul_add, htor, zero_add, map_zero])
      rw [← ha, free a n hn h, map_zero]
    · exact False.elim (out ⟨a,add_left_cancel ha⟩)
  have lift : ∀ y : Y, ∃ a, f a = y ∨ t + f a = y := index2 t out
  choose r hr using lift
  have dbl (y : Y) : f (r y + r y) = y+y := by
    rw [map_add]
    rcases hr y with h|h
    · rw [h]
    · calc
        f (r y) + f (r y) = t+t + (f (r y) + f (r y)) := by rw [twice,zero_add]
        _ = y+y := by rw [add_add_add_comm, h]
  have cancel (a b : X) (h : f (a+a) = f (b+b)) : a=b := by
    have z : (2 : ℕ) • (a-b) = 0 := by
      rw [smul_sub, two_smul, two_smul, inj h, sub_self]
    exact sub_eq_zero.mp (free (a-b) 2 (by decide) z)
  let s : Y →+ X := {
    toFun := r
    map_zero' := cancel _ _ (by rw [dbl, map_add, map_zero])
    map_add' := fun a b => cancel _ _ (by
      rw [dbl, add_add_add_comm (r a),map_add,dbl,dbl,add_add_add_comm a])
  }
  obtain ⟨u, hu⟩ := miss
  apply hu (u.comp s)
  ext a
  have ha : r (f a) = a := cancel _ _ (by rw [dbl,map_add])
  exact congrArg u ha
end Descent

#print axioms targetE
#print axioms targetP
#print axioms targetQ
#print axioms equations
#print axioms sameIdealTest
#print axioms branches
#print axioms level
#print axioms hyperplane
#print axioms noTorsion

end HiddenArrows
