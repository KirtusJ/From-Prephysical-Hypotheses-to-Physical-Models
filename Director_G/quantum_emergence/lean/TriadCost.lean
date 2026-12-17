import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Positivity
import Mathlib.Data.Real.Archimedean

import Mathlib.Algebra.BigOperators.Group.List.Basic

namespace TriadCost
noncomputable section

/- An integer pair indexes a token. We allow all REAL pairs here.
This enlarges the set of helpers and of permitted exchanges.
The conclusion on the cost is necessary even in this enlargement. -/

abbrev Token := ℝ × ℝ
abbrev Stack := List Token

def q (p : Token) := p.1^2 - p.1*p.2 + p.2^2
def h (p : Token) := p.1*p.2*(p.1-p.2)

def admissible (x a : ℝ) := 0 ≤ x ∧ 27*a^2 ≤ 4*x^3

theorem admissible_one (p : Token) : admissible (q p) (h p) := by
  rcases p with ⟨x,y⟩
  simp only [admissible,q,h]
  constructor
  · nlinarith [sq_nonneg (x-y),sq_nonneg x,sq_nonneg y]
  · have eq : 4*(x^2-x*y+y^2)^3-27*(x*y*(x-y))^2 =
        ((x+y)*(x-2*y)*(2*x-y))^2 := by ring
    linarith [sq_nonneg ((x+y)*(x-2*y)*(2*x-y))]

theorem admissible_sum {x y a b : ℝ} (u : admissible x a)
    (v : admissible y b) : admissible (x+y) (a+b) := by
  rcases u with ⟨hx,ha⟩
  rcases v with ⟨hy,hb⟩
  refine ⟨add_nonneg hx hy, ?_⟩
  rcases hx.eq_or_lt with rfl|hx
  · norm_num at ha
    have he : a = 0 := by nlinarith [sq_nonneg a]
    simpa only [he,zero_add] using hb
  rcases hy.eq_or_lt with rfl|hy
  · norm_num at hb
    have he : b = 0 := by nlinarith [sq_nonneg b]
    simpa only [he,add_zero] using ha
  have h1 := mul_le_mul_of_nonneg_left ha (show 0 ≤ y*(x+y) by positivity)
  have h2 := mul_le_mul_of_nonneg_left hb (show 0 ≤ x*(x+y) by positivity)
  apply le_of_mul_le_mul_left _ (mul_pos hx hy)
  linarith only [h1,h2,sq_nonneg (y*a-x*b),
    show 0 ≤ x^2*y^2*(x+y) by positivity]

def Q (x : Stack) := (x.map q).sum
def H (x : Stack) := (x.map h).sum
theorem Q_add (a b : Stack) : Q (a ++ b) = Q a + Q b := by
  simp [Q]
theorem H_add (a b : Stack) : H (a ++ b) = H a + H b := by
  simp [H]

theorem charge (x : Stack) : admissible (Q x) (H x) := by
  induction x with
  | nil => norm_num [Q,H,admissible]
  | cons x s ih =>
    simpa [Q,H] using admissible_sum (admissible_one x) ih

def unit : Token := (1,0)
def odd : Token := (2,1)
def lhs (a b : ℝ) : Stack := [(a+1,b),(a,b+1),(a-1,b-1)]
def rhs (a b : ℝ) : Stack := [(a,b),(a,b),(a,b),unit,unit,unit]
def rot (t : Token) : Token := (-t.2,t.1-t.2)
def equal (a b : Stack) := Q a = Q b ∧ H a = H b

theorem pooled (a b : ℝ) : equal (lhs a b) (rhs a b) := by
  simp [equal,Q,H,lhs,rhs,unit,q,h]
  constructor <;> ring

theorem rotation (t : Token) : equal [t] [rot t] := by
  simp [equal,Q,H,rot,q,h]
  constructor <;> ring

theorem zero : equal [(0,0)] [] := by
  norm_num [equal,Q,H,q,h]

theorem permute {a b : Stack} (hp : a.Perm b) : equal a b :=
  ⟨(hp.map q).sum_eq, (hp.map h).sum_eq⟩

/- Any exchange preserving Q and H is admitted. This grants extra
power beyond the actual syntax. Only the lower bound uses this. -/
inductive Can : Stack → Stack → Prop where
  | swap {a b} : equal a b → Can a b
  | discard (a) : Can a []
  | frame {a b} (c : Stack) : Can a b → Can (a ++ c) (b ++ c)
  | series {a b c} : Can a b → Can b c → Can a c

theorem loss {a b} (c : Can a b) :
    admissible (Q a - Q b) (H a - H b) := by
  induction c with
  | swap he => simp [he.1,he.2,admissible]
  | discard a => simpa [Q,H] using charge a
  | frame k _ ih => simpa only [Q_add,H_add,add_sub_add_right_eq_sub] using ih
  | series _ _ u v =>
    simpa only [sub_add_sub_cancel] using admissible_sum u v

theorem lower (m n : ℝ) (hm : 0 < m)
    (hl : admissible m (-2*m*n)) : 27*n^2 ≤ m := by
  apply le_of_mul_le_mul_left _ (show 0 < 4*m^2 by positivity)
  linarith only [hl.2]

theorem batched (m n : ℕ) (hm : 0 < m) (c : Stack)
    (step : Can (List.replicate (m*(1+3*n)) unit ++ c)
                (List.replicate (m*n) odd ++ c)) :
    27*n^2 ≤ m := by
  have hs := loss step
  simp only [Q_add,H_add,add_sub_add_right_eq_sub] at hs
  simp [Q,H,q,h,unit,odd,List.sum_replicate,nsmul_eq_mul] at hs
  have hh : admissible m (-2*(m:ℝ)*n) := by
    convert hs using 1 <;> ring
  exact_mod_cast lower m n (by exact_mod_cast hm) hh

end

#print axioms admissible_one
#print axioms admissible_sum
#print axioms Q_add
#print axioms H_add
#print axioms charge
#print axioms pooled
#print axioms rotation
#print axioms zero
#print axioms permute
#print axioms loss
#print axioms lower
#print axioms batched

end TriadCost
