import Mathlib.Data.Real.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/- Q14.A. Relative to a unit timelike direction, the two-dimensional
active block of the mixed Hessian has diagonal entries a,b and off
diagonal c. y² − x² = 1 for a unit spacelike separation. Its other
two eigenvalues are 1. No assertion about a QFT state is used here. -/
namespace DensityLoops

def P (r : ℝ) := 16*r^2-4
def B (r : ℝ) := 64*r^3-36*r-2
def F (r : ℝ) := 256*r^4-192*r^2+20

theorem block (x y : ℝ) (unit : y^2-x^2=1) :
    let a := -1 - 4*x^2
    let b := 1 - 4*y^2
    let c := 4*x*y
    (a+b = -4*(1+2*x^2)) ∧ a*b-c^2 = 3 := by
  dsimp
  constructor <;> nlinarith

/-- Explicit sums of loops of lengths two, three and four. -/
theorem two (a b c : ℝ) :
    a^2+b^2+2*c^2+2 = (a+b)^2-2*(a*b-c^2)+2 := by ring

theorem three (a b c : ℝ) :
    a^3+b^3+3*c^2*(a+b)+2 =
      (a+b)^3-3*(a*b-c^2)*(a+b)+2 := by ring

theorem four (a b c : ℝ) :
    (a^2+c^2)^2+(b^2+c^2)^2+2*((a+b)*c)^2+2 =
      ((a+b)^2-2*(a*b-c^2))^2-2*(a*b-c^2)^2+2 := by ring

theorem traces (a b c r : ℝ) (hs : a+b = -4*r) (hd : a*b-c^2=3) :
    a^2+b^2+2*c^2+2 = P r ∧
    a^3+b^3+3*c^2*(a+b)+2 = -B r ∧
    (a^2+c^2)^2+(b^2+c^2)^2+2*((a+b)*c)^2+2 = F r := by
  rw [two, three, four, hs, hd]
  unfold P B F
  constructor
  · ring
  constructor <;> ring

theorem scaleTwo (t r : ℝ) (hr : r=1+2*t^2) :
    P r = 4*(3+16*t^2+16*t^4) := by rw [hr]; unfold P; ring

/-- Three unoriented cycles on the four collinear samples. -/
theorem weights :
    (8:ℝ)/2^4 = 1/2 ∧
    (16:ℝ)*(1/3^4 + 1/4^4 + 1/12^4) = 169/648 := by norm_num

theorem transverse :
    P 1=12 ∧ B 1=26 ∧ F 1=84 ∧
    8*(B 1)^2/(P 1)^3=169/54 ∧
    (B 1)^2/(P 1 * F 1)=169/252 ∧ (B 1)^2/(P 1)^3=169/432 := by
  norm_num [P,B,F]

theorem scales (n d p b f : ℝ) (hn : 0<n) (hd : 0<d)
    (hp : 0<p) (hb : 0<b) (hf : 0<f) :
    let a₂ := n*d^2*p
    let a₃ := n*d^3*b
    let a₄ := n*d^4*f
    a₃^2/(a₂*a₄) = b^2/(p*f) ∧
    a₃^2/a₂^3 = b^2/p^3/n ∧ a₃*p/(a₂*b) = d ∧ a₂/(d^2*p) = n := by
  dsimp
  refine ⟨?_,?_,?_,?_⟩ <;> field_simp <;> ring

theorem polarization (x y z t : ℝ) (h : z=x+2*t+y) :
    t=(z-x-y)/2 := by linarith

theorem negative (x : ℝ) (hx : 0≤x) : -B (1+x) < 0 := by
  have g : B (1+x)=26+156*x+192*x^2+64*x^3 := by unfold B; ring
  rw [g]; exact neg_neg_of_pos (by positivity)

#print axioms block
#print axioms two
#print axioms three
#print axioms four
#print axioms traces
#print axioms scaleTwo
#print axioms weights
#print axioms transverse
#print axioms scales
#print axioms polarization
#print axioms negative
end DensityLoops
