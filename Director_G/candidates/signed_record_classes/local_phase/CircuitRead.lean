import Mathlib

namespace CircuitRead
open Finset

/-- A fixed transcript kernel cannot amplify distance between orbit weights.
    The factor 1/2 for total variation cancels. -/
theorem contraction {X Y : Type*} [Fintype X] [Fintype Y]
    (p q : X → ℝ) (K : X → Y → ℝ)
    (nonneg : ∀ x y, 0 ≤ K x y) (law : ∀ x, ∑ y, K x y = 1) :
    ∑ y, |(∑ x, p x * K x y) - (∑ x, q x * K x y)| ≤
      ∑ x, |p x - q x| := by
  calc
    _ ≤ ∑ y, ∑ x, |p x - q x| * K x y := by
      refine sum_le_sum (fun y _ => ?_)
      rw [← sum_sub_distrib]
      refine (abs_sum_le_sum_abs _ _).trans ?_
      refine sum_le_sum (fun x _ => ?_)
      rw [← sub_mul,abs_mul,abs_of_nonneg (nonneg x y)]
    _ = _ := by
      rw [sum_comm]
      refine sum_congr rfl (fun x _ => ?_)
      rw [← mul_sum,law,mul_one]

/-- For a deterministic parity query tree, follow its all-positive path.
    If all the parities on that path agree, it reaches the ideal leaf. -/
inductive Tree (X : Type) where
  | leaf (answer : ℕ)
  | ask (test : X → Bool) (yes no : Tree X)

def run {X : Type} : Tree X → X → ℕ
  | .leaf v, _ => v
  | .ask test yes no, x => if test x then run yes x else run no x

def ideal {X : Type} : Tree X → ℕ
  | .leaf v => v
  | .ask _ yes _ => ideal yes

def intact {X : Type} : Tree X → X → Prop
  | .leaf _, _ => True
  | .ask test yes _, x => test x = true ∧ intact yes x

theorem ideal_path {X : Type} (t : Tree X) (x : X) (ok : intact t x) :
    run t x = ideal t := by
  induction t with
  | leaf v => rfl
  | ask test yes no ih _ =>
    change test x = true ∧ intact yes x at ok
    simpa only [run,ideal,ok.1, if_true] using ih ok.2

/-- Data acceptance against the ideal can lose no more mass than the
    probability of a defect somewhere along the all-positive path. -/
theorem missed {X : Type} [Fintype X] (t : Tree X) (p : X → ℝ)
    (hp : ∀ x, 0 ≤ p x) :
    (∑ x, if run t x = ideal t then 0 else p x) ≤
    ∑ x, if @decide (intact t x) (Classical.propDecidable _) then 0 else p x := by
  classical
  apply sum_le_sum
  intro x _
  by_cases h : intact t x
  · simp [h,ideal_path t x h]
  · simp [h]
    split <;> simp [hp x]

/-- Triangle parity closure for a two-path comparison. -/
theorem compose (a b c : ℝ) (hb : b^2 = 1) :
    a*b*(b*c) = a*c := by
  calc
    _ = a*b^2*c := by ring
    _ = _ := by rw [hb,mul_one]

/-- The two real data amplitudes (I±Q)/2 are complementary projectors. -/
theorem split_paths {R : Type*} [Ring R] (q : R) (h : q*q = 1) :
    (1+q)*(1-q) = 0 ∧ (1+q)*(1+q) = (1+q)+(1+q) ∧
    (1-q)*(1-q) = (1-q)+(1-q) := by
  simp only [add_mul,sub_mul,mul_add,mul_sub,mul_one,one_mul,h]
  constructor
  · abel
  constructor <;> abel

#print axioms contraction
#print axioms ideal_path
#print axioms missed
#print axioms compose
#print axioms split_paths
end CircuitRead
