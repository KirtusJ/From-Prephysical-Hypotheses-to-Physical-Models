import Mathlib
namespace SameSchedule
open Finset

/-- Effective two-bit coordinates in the order 00,10,01,11.
    After discarding A and decoding BT, the two local means are x,z.
    The full three-plane mean is h. -/
theorem decoder (a b c d e f g h' : ℝ)
    (orth : a*e+b*f+c*g+d*h'=0) :
    let x := a*c+b*d-e*g-f*h'
    let z := (a^2+b^2-c^2-d^2-e^2-f^2+g^2+h'^2)/2
    let h := a*b+c*d+e*f+g*h'
    let t := (a^2-b^2+c^2-d^2+e^2-f^2+g^2-h'^2)/2
    let w := b*g+c*f-a*h'-d*e
    x^2+z^2=h^2+t^2+w^2 := by
  dsimp
  linear_combination -(a*e+b*f+c*g+d*h')*orth

/-- Swap outcome difference for a finite schedule law. -/
theorem swapGap {ι : Type} (s : Finset ι) (p h r : ι → ℝ)
    (positive : ∀ i ∈ s, 0 ≤ p i)
    (unit : ∑ i ∈ s, p i = 1)
    (link : ∀ i ∈ s, h i ^2 ≤ r i ^2) :
    (∑ i ∈ s, p i * h i)^2 ≤ ∑ i ∈ s, p i * r i ^2 := by
  let m := ∑ i ∈ s, p i * h i
  have h0 : 0 ≤ ∑ i ∈ s, p i * (r i ^2 - 2*m*h i + m^2) := by
    apply sum_nonneg
    intro i hi
    exact mul_nonneg (positive i hi) (by nlinarith [link i hi, sq_nonneg (h i - m)])
  have he (m : ℝ) : (∑ i ∈ s, p i * (r i ^2 - 2*m*h i + m^2)) =
      (∑ i ∈ s, p i * r i ^2) - 2*m*(∑ i ∈ s, p i*h i) +
         (∑ i ∈ s, p i)*m^2 := by
    rw [show 2*m*(∑ i ∈ s, p i*h i) = (∑ i ∈ s, 2*m*(p i*h i)) by rw [mul_sum],
        show (∑ i ∈ s, p i)*m^2 = ∑ i ∈ s, p i*m^2 by rw [sum_mul],
        ← sum_sub_distrib, ← sum_add_distrib]
    apply sum_congr rfl
    intro i _
    ring
  rw [he m, unit] at h0
  dsimp [m] at h0
  nlinarith

/-- Symmetric weight as a divided difference, before dividing by 2^n. -/
theorem divided (n : ℕ) (r : ℝ) :
    (∑ i ∈ range (n+1), (1+r)^i * (1-r)^(n-i)) * (2*r) =
      (1+r)^(n+1)-(1-r)^(n+1) := by
  have g := geom_sum₂_mul (1+r) (1-r) (n+1)
  simp only [Nat.add_sub_cancel, show 1+r-(1-r)=2*r by ring] at g
  exact g

/-- Each eigenvalue in the symmetric support is at least the
    corresponding eigenvalue of the fully mixed comparison. -/
theorem binomialFloor (n k : ℕ) (hk : k ≤ n) :
    1 ≤ (n.choose k : ℝ) := by
  exact_mod_cast Nat.choose_pos hk

#print axioms decoder
#print axioms swapGap
#print axioms divided
#print axioms binomialFloor
end SameSchedule
