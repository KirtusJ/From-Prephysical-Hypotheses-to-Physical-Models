import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum

/- Algebraic certificates for derivatives of the two shape ratios.
The differential and endpoint arguments are given in the study. -/
namespace DensitySlopes
def P (r : ℝ) := 16*r^2-4
def B (r : ℝ) := 64*r^3-36*r-2
def F (r : ℝ) := 256*r^4-192*r^2+20
def p (r : ℝ) := 2*(192*r^2-36)*P r-3*B r*(32*r)
def q (r : ℝ) :=
  2*(192*r^2-36)*P r*F r-B r*(32*r*F r+P r*(1024*r^3-384*r))
def num (r : ℝ) :=
  ((1024*r^3-384*r)*p r+F r*(1536*r+192))*q r -
   F r*p r*128*(3072*r^5+1920*r^4-512*r^3-768*r^2-480*r+34)

set_option maxHeartbeats 900000

theorem shape (x : ℝ) (hx : 0≤x) :
    0 < P (1+x) ∧ 0 < B (1+x) ∧ 0 < F (1+x) := by
  have a : P (1+x)=12+32*x+16*x^2 := by unfold P;ring
  have b : B (1+x)=26+156*x+192*x^2+64*x^3 := by unfold B;ring
  have c : F (1+x)=84+640*x+1344*x^2+1024*x^3+256*x^4 := by unfold F;ring
  rw [a,b,c]; constructor
  · positivity
  constructor <;> positivity

theorem pIdentity (r : ℝ) :
    p r = 768*r^2+192*r+288 := by unfold p B P;ring

theorem qIdentity (r : ℝ) :
    q r = 128*(512*r^6+384*r^5-128*r^4-256*r^3-240*r^2+34*r+45) := by
  unfold q F B P;ring

theorem increasing (x : ℝ) (hx : 0 ≤ x) :
    0 < p (1+x) ∧ 0 < q (1+x) := by
  have h : q (1+x)=65536*x^6+442368*x^5+1212416*x^4+
       1703936*x^3+1247232*x^2+418048*x+44928 := by rw [qIdentity];ring
  rw [h,pIdentity];constructor <;> positivity

theorem lower (x : ℝ) (hx : 0≤x) :
    2*q (1+x) < F (1+x)*p (1+x) := by
  have h : F (1+x)*p (1+x)-2*q (1+x)=65536*x^6+344064*x^5+
        696320*x^4+684032*x^3+353280*x^2+107776*x+14976 := by
    rw [pIdentity,qIdentity];unfold F;ring
  apply sub_pos.mp;rw [h];positivity

theorem upper (x : ℝ) (hx : 0≤x) :
    F (1+x)*p (1+x) < 3*q (1+x) := by
  have h : 3*q (1+x)-F (1+x)*p (1+x)=98304*x^5+516096*x^4+
        1019904*x^3+893952*x^2+310272*x+29952 := by
    rw [pIdentity,qIdentity];unfold F;ring
  apply sub_pos.mp;rw [h];positivity

theorem slope (x : ℝ) (hx : 0≤x) :
    2 < F (1+x)*p (1+x)/q (1+x) ∧ F (1+x)*p (1+x)/q (1+x) < 3 := by
  have h := (increasing x hx).2
  exact ⟨(lt_div_iff₀ h).mpr (lower x hx),(div_lt_iff₀ h).mpr (upper x hx)⟩

theorem oneTurn (x : ℝ) :
    num (1+x) = 196608 * ((32768*x^8+344064*x^7+1574912*x^6+4077568*x^5+6497024*x^4+6493696*x^3+3950112*x^2+1307872*x^1+147036*x^0)*x^2-28548*x-7215) := by
  unfold num
  rw [pIdentity,qIdentity]
  unfold F
  ring

theorem secant :
    F 1*p 1/q 1=7/3 ∧ (432:ℝ)^3*169^4 > 252^7 := by
  rw [pIdentity,qIdentity];norm_num [F]

#print axioms shape
#print axioms pIdentity
#print axioms qIdentity
#print axioms increasing
#print axioms lower
#print axioms upper
#print axioms slope
#print axioms oneTurn
#print axioms secant
end DensitySlopes
