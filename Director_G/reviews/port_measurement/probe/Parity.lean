import Mathlib

/- Algebraic part of the finite detector test. A can be the full operator
   algebra on a finite carrier. w is the return block on the left (v adjoint).
   All equalities hold before taking a state, trace, or outcome average. -/
namespace PortParity
variable {A : Type*} [Ring A]

-- The involution is 2p-1. No commutation of d with the Hamiltonian is assumed.
theorem oddBlocks (p d : A) (hp : p*p=p)
    (ho : (p+p-1)*d = -(d*(p+p-1))) (cancel : ∀ a : A, a+a=0 → a=0) :
    p*d+d*p=d ∧ p*d*p=0 := by
  have h : p*d+d*p=d := by
    apply sub_eq_zero.mp
    apply cancel
    calc
      _ = (p+p-1)*d + d*(p+p-1) := by noncomm_ring
      _ = 0 := by rw [ho, neg_add_cancel]
  have hh := congrArg (fun x : A => p*x) h
  dsimp at hh
  rw [mul_add, ← mul_assoc, hp, ← mul_assoc] at hh
  exact ⟨h, add_left_cancel (hh.trans (add_zero _).symm)⟩

theorem single (p d v w : A) (hd : p*d+d*p=d) (hz : p*d*p=0)
    (hv : p*v=0) (hw : w*p=0) :
    (p+w)*d*(p+v) = p*d*v + w*d*p := by
  have h : w*d*v=0 := by
    calc
      _ = w*(p*d+d*p)*v := by rw [hd]
      _ = 0 := by rw [mul_add, ← mul_assoc, hw, zero_mul, zero_add, mul_assoc,
        mul_assoc, hv, mul_zero, mul_zero]
  rw [add_mul,mul_add,add_mul,add_mul,hz,h,zero_add,add_zero,add_comm]

variable [Algebra ℝ A]

def tri (b : ℝ) (a x c : A) := a + b • x + c

theorem filter (p d : A) (b : ℝ) (v w : ℕ → A)
    (hd : p*d+d*p=d) (hz : p*d*p=0)
    (hv : ∀ i, p*v i=0) (hw : ∀ i, w i*p=0)
    (rv : tri b (v 1) (v 2) (v 3)=0) (rw' : tri b (w 1) (w 2) (w 3)=0) :
    tri b ((p+w 1)*d*(p+v 1)) ((p+w 2)*d*(p+v 2)) ((p+w 3)*d*(p+v 3))=0 := by
  simp only [single p d _ _ hd hz (hv _) (hw _)]
  calc
    _ = p*d*tri b (v 1) (v 2) (v 3) + tri b (w 1) (w 2) (w 3)*d*p := by
      simp only [tri, mul_add, add_mul, mul_smul_comm, smul_mul_assoc, smul_add]
      abel
    _ = 0 := by rw [rv,rw',mul_zero,zero_mul,zero_mul,add_zero]

-- Recurrence on the inner block from the actual two phase quadratures.
theorem recurrence (e j : A) (a : ℝ) :
    tri (-2 * Real.cos a) (Real.cos a • e + Real.sin a • j)
      (Real.cos (2*a) • e + Real.sin (2*a) • j)
      (Real.cos (3*a) • e + Real.sin (3*a) • j) = 0 := by
  have h1 := Real.cos_add (2*a) a
  have h2 := Real.cos_sub (2*a) a
  have h3 := Real.sin_add (2*a) a
  have h4 := Real.sin_sub (2*a) a
  rw [show 2*a+a=3*a by ring] at h1 h3
  rw [show 2*a-a=a by ring] at h2 h4
  have hc : Real.cos a + -2*Real.cos a * Real.cos (2*a) + Real.cos (3*a)=0 := by
    linarith
  have hs : Real.sin a + -2*Real.cos a * Real.sin (2*a) + Real.sin (3*a)=0 := by
    linarith
  unfold tri
  calc
    _ = (Real.cos a + -2*Real.cos a * Real.cos (2*a) + Real.cos (3*a)) • e +
      (Real.sin a + -2*Real.cos a * Real.sin (2*a) + Real.sin (3*a)) • j := by module
    _ = 0 := by rw [hc,hs,zero_smul,zero_smul,add_zero]

-- Embed system operators on the joint space by tensoring with identity.
-- l and r can both be the projection onto the even initial probe.
theorem induced {B : Type*} [Ring B] (j m l r a : B)
    (left : a*l=l*j) (right : r*a=j*r) (odd : j*m= -(m*j)) :
    a*(l*m*r)= -((l*m*r)*a) := by
  calc
    _ = (a*l)*m*r := by simp only [mul_assoc]
    _ = l*(j*m)*r := by rw [left, mul_assoc l j m]
    _ = -((l*m*r)*a) := by rw [odd,mul_neg,neg_mul]; simp only [mul_assoc,right]

-- Bound the averaged contribution from three residual correlations.
theorem defect (a b c δ w : ℝ) (hw : 0 ≤ w) (ha : |a| ≤ δ) (hb : |b| ≤ δ)
    (hc : |c| ≤ δ) : |(a+w*b+c)/(2+w)| ≤ δ := by
  rw [abs_div,abs_of_pos (by positivity : 0 < 2+w)]
  apply (div_le_iff₀ (by positivity : 0 < 2+w)).mpr
  have h := abs_add_le (a+w*b) c
  have k := abs_add_le a (w*b)
  rw [abs_mul,abs_of_nonneg hw] at k
  nlinarith [mul_le_mul_of_nonneg_left hb hw]

theorem allAngles (p d e j : A) (a : ℝ)
    (hd : p*d+d*p=d) (hz : p*d*p=0)
    (pe : p*e=0) (ep : e*p=0) (pj : p*j=0) (jp : j*p=0) :
    let out := fun (n : ℕ) =>
      (p + (Real.cos (n*a) • e + Real.sin (n*a) • (-j))) * d *
      (p + (Real.cos (n*a) • e + Real.sin (n*a) • j))
    tri (-2*Real.cos a) (out 1) (out 2) (out 3) = 0 := by
  let f := fun (k : A) (n : ℕ) => Real.cos (n*a) • e + Real.sin (n*a) • k
  apply filter p d (-2*Real.cos a) (f j) (f (-j)) hd hz
  · intro i
    simp [f,mul_add,mul_smul_comm,pe,pj]
  · intro i
    simp [f,add_mul,smul_mul_assoc,ep,jp]
  · simpa [f] using recurrence e j a
  · simpa [f] using recurrence e (-j) a

#print axioms allAngles
#print axioms oddBlocks
#print axioms single
#print axioms filter
#print axioms recurrence
#print axioms induced
#print axioms defect
end PortParity
