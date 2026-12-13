import Mathlib

/-! Units of 1/80 of one reference energy. The main trial is legal.
    Nonnegative extra signals x,y,z have z ≤ 2(x+y).
    At the boundary the third signal can pass exactly. -/
namespace PowerWindow

def Accept (w : ℝ) := 64 ≤ w ∧ w ≤ 96

private theorem ordered (a b c x y z : ℝ) (hab : b ≤ a)
    (_ha : 0 ≤ a) (hb : 0 ≤ b) (hc : 0 ≤ c)
    (hx : x < 15) (hy : y < 15) (ht : 0 ≤ z) (hz : z ≤ 2*(x+y))
    (law : (c-a-b)^2=4*a*b ∨ c=a+b)
    (wa : Accept (a+x)) (wb : Accept (b+y)) (wc : Accept (c+z)) : False := by
  unfold Accept at *
  have hb' : 49 < b := by linarith
  have hc' : 4 < c := by linarith
  have hs : c < a+b := by linarith
  rcases law with h | h
  · have hsq : (a-b-c)^2=4*b*c := by linarith
    have hsmall : c ≤ a-b := by
      have hh : c^2 ≤ (a-b)^2 := by
        linarith only [h, mul_nonneg hc (sub_nonneg.mpr hs.le)]
      have le := sq_le_sq.mp hh
      rwa [abs_of_nonneg hc, abs_of_nonneg (sub_nonneg.mpr hab)] at le
    have hbig : 28 ≤ a-b-c := by
      have hbc : 49*4 ≤ b*c := mul_le_mul hb'.le hc'.le (by norm_num) hb
      have hh : (28:ℝ)^2 ≤ (a-b-c)^2 := by linarith only [hsq, hbc]
      have le := sq_le_sq.mp hh
      rwa [abs_of_nonneg (by norm_num : (0:ℝ) ≤ 28),
        abs_of_nonneg (sub_nonneg.mpr hsmall)] at le
    linarith
  · linarith

theorem exclude (a b c x y z : ℝ)
    (ha : 0 ≤ a) (hb : 0 ≤ b) (hc : 0 ≤ c)
    (hx : x < 15) (hy : y < 15) (ht : 0 ≤ z) (hz : z ≤ 2*(x+y))
    (law : (c-a-b)^2=4*a*b ∨ c=a+b) :
    ¬ (Accept (a+x) ∧ Accept (b+y) ∧ Accept (c+z)) := by
  rintro ⟨wa, wb, wc⟩
  rcases le_total b a with h | h
  · exact ordered a b c x y z h ha hb hc hx hy ht hz law wa wb wc
  · apply ordered b a c y x z h hb ha hc hy hx ht (by linarith) _ wb wa wc
    rcases law with h' | h'
    · left; linarith
    · right; linarith

theorem boundary :
    ((4:ℝ)-81-49)^2 = 4*81*49 ∧ ((60:ℝ)-15-15)^2 = 4*15*15 ∧
    Accept (81+15) ∧ Accept (49+15) ∧ Accept (4+60) := by
  norm_num [Accept]

theorem pass_count (u v w : ℝ) (h : ¬ (Accept u ∧ Accept v ∧ Accept w)) :
    letI := Classical.propDecidable
    (if Accept u then 1 else 0 : ℕ) + (if Accept v then 1 else 0) +
    (if Accept w then 1 else 0) ≤ 2 := by
  classical
  by_cases hu : Accept u <;> by_cases hv : Accept v <;> by_cases hw : Accept w <;>
    simp_all

/-- Two unresolved real preparations, with identical total power and
    identical unweighted combined output, work for every fixed real row. -/
theorem swapping (r u v : ℝ) (h : r^2=3) :
    let x := (1+r)/2
    let y := (1-r)/2
    x^2+y^2=2 ∧ (x+y)^2=1 ∧
    ((u*x+v*y)^2+(u*y+v*x)^2)/2=u^2+v^2-u*v := by
  dsimp
  refine ⟨by linarith, by ring, ?_⟩
  linarith only [congrArg (fun z : ℝ => (u-v)^2*z) h]

#print axioms swapping
#print axioms exclude
#print axioms boundary
#print axioms pass_count
end PowerWindow
