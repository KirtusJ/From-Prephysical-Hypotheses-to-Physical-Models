import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Algebra.BigOperators.Field
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity

/- Logarithm of the squared product of distances from a node to
   every other node in a square lattice. Real.log 0 = 0 omits the
   self factor exactly. Integer offsets here are nonnegative. -/
namespace SquareWeights
open Finset Real

noncomputable def logSquare (n a b : ℕ) : ℝ :=
  ∑ y ∈ range (2*n+1), ∑ x ∈ range (2*n+1),
    log (((n:ℝ)+a-x)^2+((n:ℝ)+b-y)^2)

theorem shift (f : ℝ → ℝ) (x : ℝ) (m : ℕ) :
    (∑ i ∈ range (m+1), f (x+1-i)) - (∑ i ∈ range (m+1), f (x-i)) =
    f (x+1) - f (x-m) := by
  rw [sum_range_succ',sum_range_succ]
  simp only [Nat.cast_zero,sub_zero,Nat.cast_succ,add_sub_add_right_eq_sub]
  ring

theorem edge {N A B : ℝ} (hn : 0 < N) (ha : 0 ≤ A)
    (han : A+1 ≤ N) (hb : -2*N ≤ B) (hb' : B ≤ 2*N) :
    (2*A+1)/(2*(2*N+1)) ≤
      log ((N+A+1)^2+B^2) - log ((N-A)^2+B^2) := by
  let x := (N+A+1)^2+B^2
  let y := (N-A)^2+B^2
  have hx : 0 < x := by unfold x; positivity
  have hy : 0 < y := by
    have : 0 < N-A := by linarith
    unfold y
    positivity
  have cut : x ≤ 2*(2*N+1)^2 := by
    unfold x
    nlinarith [mul_nonneg (show 0 ≤ 2*N-B by linarith) (show 0 ≤ 2*N+B by linarith),
      mul_nonneg (show 0 ≤ 2*N-(N+A+1) by linarith) (show 0 ≤ 2*N+(N+A+1) by linarith)]
  have q := log_le_sub_one_of_pos (div_pos hy hx)
  rw [log_div hy.ne' hx.ne'] at q
  have r : (2*A+1)/(2*(2*N+1)) ≤ (x-y)/x := by
    rw [div_le_div_iff₀ (by positivity) hx]
    calc
      _ ≤ (2*A+1)*(2*(2*N+1)^2) := mul_le_mul_of_nonneg_left cut (by positivity)
      _ = _ := by unfold x y; ring
  rw [sub_div,div_self hx.ne'] at r
  change _ ≤ log x - log y
  linarith

theorem step {n a b : ℕ} (ha : a < n) (hb : b ≤ n) :
    (2*(a:ℝ)+1)/2 ≤ logSquare n (a+1) b - logSquare n a b := by
  have hn : 0 < (n:ℝ) := by exact_mod_cast (show 0 < n by omega)
  have han : (a:ℝ)+1 ≤ n := by exact_mod_cast ha
  have hbn : (b:ℝ) ≤ n := by exact_mod_cast hb
  unfold logSquare
  rw [← sum_sub_distrib]
  calc
    _ = ∑ _y ∈ range (2*n+1), (2*(a:ℝ)+1)/(2*(2*(n:ℝ)+1)) := by
      rw [sum_const,card_range,nsmul_eq_mul]
      push_cast
      field_simp
      ring
    _ ≤ _ := by
      refine sum_le_sum fun y hy => ?_
      have hyy : (y:ℝ) ≤ 2*n := by exact_mod_cast (show y ≤ 2*n from Nat.le_of_lt_succ (mem_range.mp hy))
      let B : ℝ := n+(b:ℝ)-y
      have t := shift (fun x => log (x^2+B^2)) ((n:ℝ)+a) (2*n)
      have e := edge hn (Nat.cast_nonneg a) han (B := B) (by unfold B; linarith)
        (by unfold B; linarith)
      push_cast at t ⊢
      rw [show (n:ℝ)+a-2*n = -((n:ℝ)-a) by ring,neg_sq] at t
      rw [← add_assoc (n:ℝ) (a:ℝ) 1]
      exact e.trans_eq t.symm

theorem axis {n b : ℕ} (hb : b ≤ n) (a : ℕ) (ha : a ≤ n) :
    (a:ℝ)^2/2 ≤ logSquare n a b - logSquare n 0 b := by
  induction a with
  | zero => simp
  | succ k ih =>
    have p := step (a := k) ha hb
    push_cast
    linarith [ih (by omega)]

theorem growth {n a b : ℕ} (ha : a ≤ n) (hb : b ≤ n) :
    ((a:ℝ)^2+(b:ℝ)^2)/4 ≤ (logSquare n a b - logSquare n 0 0)/2 := by
  have h : logSquare n 0 b = logSquare n b 0 := by
    unfold logSquare
    rw [sum_comm]
    exact sum_congr rfl fun i _ => sum_congr rfl fun j _ => congrArg log (add_comm _ _)
  linarith [axis hb a ha,axis (Nat.zero_le n) b hb]

#print axioms shift
#print axioms edge
#print axioms step
#print axioms axis
#print axioms growth
end SquareWeights
