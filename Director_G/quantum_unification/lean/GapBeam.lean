import Mathlib.Data.Real.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset

namespace GapBeam

open Finset
/- An exact second-difference minimization on every finite interval.
A free value q(j+1) is at physical site j=1,...,n. -/
def diff (q : ℕ → ℝ) (j : ℕ) := q (j+2)-2*q (j+1)+q j

def poly (n x : ℝ) := x*(x+1)*(n+1-x)*(n+2-x)
def quad (n x : ℝ) := 12*x^2-12*x*n-12*x+2*n^2+2*n
def profile (n j : ℕ) := poly n ((j:ℝ)-1)
def ends (n : ℕ) (q : ℕ → ℝ) : Prop :=
  q 0=0 ∧ q 1=0 ∧ q (n+2)=0 ∧ q (n+3)=0
def mass (n : ℕ) (q : ℕ → ℝ) := ∑ j ∈ range (n+2), q (j+1)
def energy (n : ℕ) (q : ℕ → ℝ) := ∑ j ∈ range (n+2), diff q j ^2

theorem boundary (n : ℕ) : ends n (profile n) := by
  unfold ends profile poly
  push_cast
  constructor
  · ring
  constructor
  · ring
  constructor <;> ring

theorem stencil (n j : ℕ) : diff (profile n) j=quad n j := by
  unfold diff profile poly quad
  push_cast
  ring

def flux (n : ℕ) (q : ℕ → ℝ) (j : ℕ) :=
  q (j+1)*quad n ((j:ℝ)-1) - q j*quad n j

theorem sumByParts (n : ℕ) (q : ℕ → ℝ) (k : ℕ) :
    (∑ j ∈ range k, diff q j * diff (profile n) j) =
    24*(∑ j ∈ range k, q (j+1))+flux n q k-flux n q 0 := by
  induction k with
  | zero => simp
  | succ j ih =>
    rw [sum_range_succ, sum_range_succ, ih, stencil]
    unfold flux diff quad
    push_cast
    ring

theorem relation (n : ℕ) (q : ℕ → ℝ) (h : ends n q) :
    (∑ j ∈ range (n+2), diff q j * diff (profile n) j) = 24*mass n q := by
  rcases h with ⟨a,b,c,d⟩
  rw [sumByParts]
  simp only [mass,flux,a,b,c,d,zero_mul,zero_sub,sub_zero,add_zero]

theorem norm (n : ℕ) : energy n (profile n) = 24*mass n (profile n) := by
  simpa only [energy, sq] using relation n (profile n) (boundary n)

noncomputable def subtotal (n j : ℝ) :=
  j*(j+1)*(j+2)*(6*j^2-15*j*n-18*j+10*n^2+25*n+12)/30

theorem total (n k : ℕ) :
    (∑ j ∈ range k, profile n (j+1)) = subtotal n ((k:ℝ)-1) := by
  induction k with
  | zero => norm_num [subtotal]
  | succ j ih =>
    rw [sum_range_succ, ih]
    unfold profile subtotal poly
    push_cast
    ring

theorem closed (n : ℕ) :
    30*mass n (profile n)=(n:ℝ)*(n+1)*(n+2)*(n+3)*(n+4) := by
  unfold mass
  rw [total]
  unfold subtotal
  push_cast
  ring

theorem residual (n : ℕ) (q : ℕ → ℝ) (h : ends n q) :
    let M := mass n (profile n)
    let S := mass n q
    (∑ j ∈ range (n+2), (M*diff q j-S*diff (profile n) j)^2) =
       M*(M*energy n q-24*S^2) := by
  dsimp only
  let M := mass n (profile n)
  let S := mass n q
  calc
    _ = (∑ j ∈ range (n+2), (M^2 * (diff q j)^2 -
        (2*M*S)*(diff q j*diff (profile n) j)+S^2*(diff (profile n) j)^2)) := by
        apply sum_congr rfl
        intro j _
        unfold M S
        ring
    _ = _ := by
        rw [sum_add_distrib, sum_sub_distrib, ← mul_sum, ← mul_sum, ← mul_sum,
            relation n q h]
        change M^2*energy n q - 2*M*S*(24*S)+S^2*energy n (profile n) = _
        rw [norm]
        unfold M S
        ring

theorem sharp (n : ℕ) (hn : 0<n) (q : ℕ → ℝ) (h : ends n q) :
    24*(mass n q)^2 ≤ mass n (profile n)*energy n q := by
  have a : (0:ℝ) < n := by exact_mod_cast hn
  have p : 0 < (n:ℝ)*(n+1)*(n+2)*(n+3)*(n+4) :=
    mul_pos (mul_pos (mul_pos (mul_pos a (by linarith)) (by linarith)) (by linarith)) (by linarith)
  rw [← closed] at p
  have b : 0 < mass n (profile n) := by linarith
  by_contra! hi
  have y := mul_neg_of_pos_of_neg b (sub_neg.mpr hi)
  rw [← residual n q h] at y
  exact (not_lt_of_ge (sum_nonneg (fun _ _ => sq_nonneg _))) y

#print axioms boundary
#print axioms stencil
#print axioms sumByParts
#print axioms relation
#print axioms norm
#print axioms total
#print axioms closed
#print axioms residual
#print axioms sharp
end GapBeam
