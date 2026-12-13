import Mathlib
namespace Meter
/- The bias witness uses F = 12/5. H - F sQ bounded below by -8/5. -/
theorem bias (E q : ℝ) (h : -(8/5 : ℝ) ≤ E - (12/5)*q) :
    0 ≤ E - 4/5 + (24/5)*((1-q)/2) := by linarith

/- Scalar stage after positive-form CS, including the error on a non-repeatable read. -/
theorem slope (L r v w z d y : ℝ)
    (hL : 0 ≤ L) (hr : r ≤ 1/40000)
    (ha : v^2 ≤ (1/4+(24/5)*r) * (1/4+(24/5)*L))
    (hb : w^2 ≤ (24/5)^2*r*L) (hd : d ≤ v + w)
    (hz : 0 ≤ z) (hz2 : z^2 = 5/96 + L) (hy : L ≤ 1-y^2+1/200) :
    d ≤ (28/25)*z ∧ z^2 ≤ 5/96+1/200+1-y^2 := by
  have hv : v^2 ≤ ((137/125)*z)^2 := by
    have he : v^2 ≤ (1/4+(24/5)*(1/40000)) * (1/4+(24/5)*L) :=
      le_trans ha (mul_le_mul_of_nonneg_right (by linarith) (by positivity))
    nlinarith
  have hw : w^2 ≤ ((3/125)*z)^2 := by
    have he : r*L ≤ (1/40000)*L := mul_le_mul_of_nonneg_right hr hL
    nlinarith
  have h1 : v ≤ (137/125)*z := by
    by_contra! bad
    nlinarith [sq_nonneg (v-137/125*z), mul_nonneg hz (sub_nonneg.mpr bad.le)]
  have h2 : w ≤ (3/125)*z := by
    by_contra! bad
    nlinarith [sq_nonneg (w-3/125*z), mul_nonneg hz (sub_nonneg.mpr bad.le)]
  constructor <;> linarith

theorem readout (L y : ℝ) (h : L ≤ 1-y^2+1/200)
    (hy : 587/1000 ≤ y) : L < 661/1000 := by nlinarith

theorem saturate (d x y z : ℝ) (hd : 0 < d) (hx : 0 ≤ x)
    (hz : 0 ≤ z) (hs : x+y+z=1) (h : -d*x+d*y-z = d) :
    x=0 ∧ y=1 ∧ z=0 := by
  have hgap : 2*d*x+(1+d)*z=0 := by nlinarith [congrArg (fun t => d*t) hs]
  have A : x=0 := by
    by_contra h1
    have hp := lt_of_le_of_ne hx (Ne.symm h1)
    nlinarith [mul_pos hd hp, mul_nonneg hd.le hz]
  have B : z=0 := by rw [A] at hgap; nlinarith [mul_nonneg hd.le hz]
  exact ⟨A,by linarith,B⟩

theorem stored (h e : ℝ) : e+(h-e)=h := by ring
#print axioms bias
#print axioms slope
#print axioms readout
#print axioms saturate
#print axioms stored
end Meter

namespace Reset
-- Twice each sign projection and twice each Kraus matrix in e0,e1,e2,e3.
abbrev M := Matrix (Fin 4) (Fin 4) ℤ
def P (s : ℤ) : M := !![1,s,0,0; s,1,0,0; 0,0,1,s; 0,0,s,1]
def KA (s : ℤ) : M := !![0,0,0,0; 0,0,0,0; 1,s,0,0; s,1,0,0]
def KB (s : ℤ) : M := !![0,0,0,0; 0,0,0,0; 0,0,1,s; 0,0,s,1]
theorem effects (s : ℤ) (hs : s=1 ∨ s= -1) :
    (KA s).transpose * KA s + (KB s).transpose * KB s = (2:ℤ) • P s := by
  ext i j
  rcases hs with rfl|rfl <;> fin_cases i <;> fin_cases j <;>
    norm_num [P, KA, KB, Matrix.mul_apply, Fin.sum_univ_succ]
theorem repeatable (s : ℤ) (hs : s=1 ∨ s= -1) :
    P s * KA s = (2:ℤ) • KA s ∧ P s * KB s = (2:ℤ) • KB s := by
  constructor <;> ext i j <;> rcases hs with rfl|rfl <;> fin_cases i <;> fin_cases j <;>
    norm_num [P, KA, KB, Matrix.mul_apply, Fin.sum_univ_succ]
theorem differs (s : ℤ) : KA s 2 0 ≠ P s 2 0 := by
  change (1 : ℤ) ≠ 0
  exact one_ne_zero
#print axioms effects
#print axioms repeatable
#print axioms differs
end Reset

namespace Delay
-- Twice the sign projector is 1+a, with a = sQ. Work over an arbitrary ring.
theorem vanish {A : Type*} [Ring A] (a r : A) (ha : a*a=1)
    (hr : a*r= -(r*a)) : (1+a)*r*(1+a)=0 := by
  rw [add_mul, one_mul, hr, ← sub_eq_add_neg, sub_mul, mul_assoc r a,
      mul_add a, mul_one, ha, add_comm a 1, sub_self]

theorem three (a b c s : ℝ) (unit : c^2+s^2=1) :
    (c*a+s*b) - 2*c*((2*c^2-1)*a+2*c*s*b) +
      ((4*c^3-3*c)*a+(3*s-4*s^3)*b)=0 := by
  linear_combination -4*s*b * unit

theorem choose (d x : ℝ) (hd : 0 < d) (hs : d < 2/3)
    (lo : 2/(3*d) ≤ x) (hi : x < 2/(3*d)+1) :
    2/3 ≤ x*d ∧ x*d < 4/3 := by
  have h1 := (div_le_iff₀ (by positivity : 0 < 3*d)).mp lo
  have h2 := (lt_div_iff₀ (by positivity : 0 < 3*d)).mp
    (show x-1 < 2/(3*d) by linarith)
  constructor <;> linarith
#print axioms vanish
#print axioms three
#print axioms choose
end Delay
