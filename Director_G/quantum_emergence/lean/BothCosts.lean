import TriadCost

namespace BothCosts
noncomputable section
open TriadCost

/- The two scaled cubic coordinates of z^3.  R=2 Re(z^3) and
h=(2/√27) Im(z^3), where z=a+b exp(2πi/3). -/
def r (p : Token) := (p.1+p.2)*(p.1-2*p.2)*(2*p.1-p.2)
def R (s : Stack) := (s.map r).sum
def cone (x a b : ℝ) := 0 ≤ x ∧ a^2+27*b^2 ≤ 4*x^3

theorem identity (p : Token) : (r p)^2 + 27*(h p)^2 = 4*(q p)^3 := by
  simp only [q,r,h]
  ring

theorem sum_cone {x y a b c d : ℝ} (u : cone x a b) (v : cone y c d) :
    cone (x+y) (a+c) (b+d) := by
  rcases u with ⟨hx, ha⟩
  rcases v with ⟨hy, hc⟩
  refine ⟨add_nonneg hx hy,?_⟩
  rcases hx.eq_or_lt with rfl|hx
  · norm_num at ha
    have a0 : a = 0 := by nlinarith [sq_nonneg b]
    have b0 : b = 0 := by nlinarith [sq_nonneg a]
    simpa only [a0,b0,zero_add] using hc
  rcases hy.eq_or_lt with rfl|hy
  · norm_num at hc
    have c0 : c = 0 := by nlinarith [sq_nonneg d]
    have d0 : d = 0 := by nlinarith [sq_nonneg c]
    simpa only [c0,d0,add_zero] using ha
  have h1 := mul_le_mul_of_nonneg_left ha (show 0 ≤ y*(x+y) by positivity)
  have h2 := mul_le_mul_of_nonneg_left hc (show 0 ≤ x*(x+y) by positivity)
  apply le_of_mul_le_mul_left _ (mul_pos hx hy)
  linarith only [h1,h2,sq_nonneg (y*a-x*c),sq_nonneg (y*b-x*d),
    show 0 ≤ x^2*y^2*(x+y) by positivity]

theorem joint (s : Stack) : cone (Q s) (R s) (H s) := by
  induction s with
  | nil => norm_num [Q,R,H,cone]
  | cons p s ih =>
    have h1 : cone (q p) (r p) (h p) :=
      ⟨(admissible_one p).1, le_of_eq (identity p)⟩
    simpa [Q,R,H] using sum_cone h1 ih

def eqv (a b : Stack) := TriadCost.equal a b ∧ R a = R b

theorem pooled3 (a b : ℝ) : eqv (lhs a b) (rhs a b) := by
  refine ⟨pooled a b, ?_⟩
  simp [R,lhs,rhs,unit,r]
  ring

theorem rotation3 (t : Token) : eqv [t] [rot t] := by
  refine ⟨rotation t, ?_⟩
  simp [R,rot,r]
  ring

theorem zero3 : eqv [(0,0)] [] :=
  ⟨TriadCost.zero, by norm_num [R,r]⟩

theorem permute3 {a b : Stack} (hp : a.Perm b) : eqv a b :=
  ⟨permute hp, (hp.map r).sum_eq⟩

theorem R_add (a b : Stack) : R (a ++ b) = R a + R b := by
  simp [R]

inductive Move : Stack → Stack → Prop where
  | rule {a b} : eqv a b → Move a b
  | discard (a) : Move a []
  | frame {a b} (c : Stack) : Move a b → Move (a ++ c) (b ++ c)
  | series {a b c} : Move a b → Move b c → Move a c

theorem loss3 {a b} (c : Move a b) :
    cone (Q a - Q b) (R a - R b) (H a - H b) := by
  induction c with
  | rule he => simp [he.1.1,he.1.2,he.2,cone]
  | discard a => simpa [Q,R,H] using joint a
  | frame k _ ih => simpa only [Q_add,R_add,H_add,add_sub_add_right_eq_sub] using ih
  | series _ _ u v =>
    simpa only [sub_add_sub_cancel] using sum_cone u v

theorem lower3 (m n : ℝ) (hm : 0 < m) (hl : cone m (2*m*(1+3*n)) (-2*m*n)) :
    36*n^2+6*n+1 ≤ m := by
  apply le_of_mul_le_mul_left _ (show 0 < 4*m^2 by positivity)
  linarith only [hl.2]

theorem batched3 (m n : ℕ) (hm : 0 < m) (c : Stack)
    (step : Move (List.replicate (m*(1+3*n)) unit ++ c)
                 (List.replicate (m*n) odd ++ c)) :
    36*n^2+6*n+1 ≤ m := by
  have hs := loss3 step
  simp only [Q_add,R_add,H_add,add_sub_add_right_eq_sub] at hs
  simp [Q,R,H,q,r,h,unit,odd,List.sum_replicate,nsmul_eq_mul] at hs
  have hh : cone m (2*(m:ℝ)*(1+3*n)) (-2*(m:ℝ)*n) := by
    convert hs using 1 <;> ring
  exact_mod_cast lower3 m n (by exact_mod_cast hm) hh

end

#print axioms identity
#print axioms sum_cone
#print axioms joint
#print axioms pooled3
#print axioms rotation3
#print axioms zero3
#print axioms permute3
#print axioms R_add
#print axioms loss3
#print axioms lower3
#print axioms batched3

end BothCosts
