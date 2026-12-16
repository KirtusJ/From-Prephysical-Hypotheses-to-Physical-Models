import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.NormNum
import Mathlib.Data.Real.Basic

namespace RootIndex

/-! Logical dependencies for the single-root projection and index formulas.
Positive rank, existence of embeddings, descent and cohomology comparison
are external geometric statements in the accompanying note. -/

theorem block_schur (a z : ℝ) :
    (∀ t : ℝ, 0 ≤ a + 2*z*t + 2*t^2) ↔ z^2 ≤ 2*a := by
  constructor
  · intro h
    nlinarith [h (-z/2)]
  · intro h t
    nlinarith [sq_nonneg (2*t+z)]

theorem kernel_unchanged (z : ℝ) (h : z^2 ≤ 2*(0:ℝ)) : z = 0 := by
  nlinarith [sq_nonneg z]

theorem integer_half (p a b c s u : ℤ)
    (hp : p=2*u) (ht : a+b+c = -12) (hs : s=p+a+b+c) :
    s = 2*(u-6) := by omega

theorem even_square (p q r d a b c s : ℤ)
    (ht : a+b+c = -12) (hs : p+q+r+d = 8*s) :
    p+q+r+d+4*(a+b+c) = 4*(2*(s-6)) := by omega

/- At a lifting step N=p^n, N divides q(x) and p divides N.
Choose c with q(x)/N + (x,c) divisible by p. Then
q(x + N c) = q(x) + N (x,c) + N^2 q(c) vanishes to one higher power.
For two different vectors use the same lemma with (x,y) in place of q,
(x,d)+(y,c) in place of the middle pairing, and (c,d) for the last term. -/
theorem lifting_step (N p q a b t : ℤ)
    (hn : p ∣ N) (hq : q = N*t) (hc : p ∣ t+a) :
    p*N ∣ q + N*a + N^2*b := by
  obtain ⟨e,he⟩ := hn
  obtain ⟨d,hd⟩ := hc
  refine ⟨d+e*b, ?_⟩
  linear_combination hq + N*hd + N*b*he

def euler (x y z w : ℤ) : ℤ :=
  (x+1)*(y+1)*(z+1)*(w+1)-(x-1)*(y-1)*(z-1)*(w-1)

theorem expand_index (x y z w : ℤ) :
    euler x y z w = 2*(x+y+z+w+x*y*z+x*y*w+x*z*w+y*z*w) := by
  unfold euler
  ring

theorem opposite (x y z w : ℤ) : euler (-x) (-y) (-z) (-w) = -euler x y z w := by
  unfold euler
  ring

theorem factor_zero (x y : ℤ) : euler 1 (-1) x y = 0 := by
  unfold euler
  ring

theorem even_triple (x y z : ℤ) : 2 ∣ (x+y)*(x+z)*(y+z) := by
  have h : 2 ∣ x+y ∨ 2 ∣ x+z ∨ 2 ∣ y+z := by omega
  rcases h with a|a|a
  · exact dvd_mul_of_dvd_left (dvd_mul_of_dvd_left a _) _
  · exact dvd_mul_of_dvd_left (dvd_mul_of_dvd_right a _) _
  · exact dvd_mul_of_dvd_right a _

theorem index_divisible (x y z w : ℤ) (h : 2 ∣ x+y+z+w) : 4 ∣ euler x y z w := by
  obtain ⟨u,hu⟩ := h
  obtain ⟨v,hv⟩ := even_triple x y z
  refine ⟨u*(1+x*y+x*z+y*z)-v, ?_⟩
  rw [expand_index]
  linear_combination 2*(1+x*y+x*z+y*z)*hu - 2*hv

theorem extremal_values :
    euler (-1) (-1) 7 (-29) = 4*180 ∧
    euler 0 1 (-2) (-49) = 4*24 ∧
    euler 3 (-2) (-10) 3 = 4*3 ∧
    euler 0 0 (-4) 10 = 4*3 := by
  decide

#print axioms block_schur
#print axioms kernel_unchanged
#print axioms integer_half
#print axioms even_square
#print axioms lifting_step
#print axioms expand_index
#print axioms opposite
#print axioms factor_zero
#print axioms even_triple
#print axioms index_divisible
#print axioms extremal_values

end RootIndex
