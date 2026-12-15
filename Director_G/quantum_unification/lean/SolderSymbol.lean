import Mathlib.Data.Real.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring
import Mathlib.Tactic.LinearCombination

namespace SolderSymbol

/- Q18.1. Cross product with (u,0,v) and two magnetic blocks.
   The real and imaginary slots alternate on the two spaces. -/

abbrev V := ℝ × ℝ × ℝ
def cross (u v : ℝ) (w : V) : V :=
  (-v*w.2.1, v*w.1 - u*w.2.2, u*w.2.1)
def mass (h : ℝ) (w : V) : V :=
  (w.1 - h*w.2.1, w.2.1 - h*w.1, w.2.2)
def cofactor (h : ℝ) (w : V) : V :=
  (w.1 - h*w.2.1, w.2.1 - h*w.1, (1-h^2)*w.2.2)
def symb (u v h t : ℝ) (w : V) : V :=
  let l := cross u v (cofactor h (cross u v (mass h w)))
  ((1-h^2)*t*w.1+l.1, (1-h^2)*t*w.2.1+l.2.1, (1-h^2)*t*w.2.2+l.2.2)
def det (a b c : V) : ℝ :=
  a.1*(b.2.1*c.2.2-b.2.2*c.2.1) -
  b.1*(a.2.1*c.2.2-a.2.2*c.2.1) +
  c.1*(a.2.1*b.2.2-a.2.2*b.2.1)

theorem invert (h x y z : ℝ) :
    cofactor h (mass (-h) (x,y,z)) =
      ((1-h^2)*x,(1-h^2)*y,(1-h^2)*z) := by
  simp only [cofactor, mass, Prod.mk.injEq]
  refine ⟨?_, ?_, ?_⟩ <;> first | trivial | ring1

theorem characteristic (u v h t : ℝ) :
    let m := symb u v h t
    det (m (1,0,0)) (m (0,1,0)) (m (0,0,1)) =
      (1-h^2)^2*t*(t-u^2-v^2)*((1-h^2)*(t-v^2)-u^2) := by
  simp only [det,symb,cross,cofactor,mass]
  ring1

theorem fast (u v h t : ℝ) (wave : (1-h^2)*(t-v^2)=u^2) :
    symb u v h t (-v,-h*v,u) = (0,0,0) := by
  simp only [symb, cross, cofactor, mass, Prod.mk.injEq]
  refine ⟨?_, ?_, ?_⟩
  · linear_combination -v * wave
  · linear_combination -h*v * wave
  · linear_combination u * wave

theorem transverse (u v h : ℝ) :
    let w : V := (-v,-h*v,u)
    u*w.1+v*w.2.2 = 0 := by
  dsimp
  ring1

theorem ordinary (u v h : ℝ) : symb u v h (u^2+v^2) (0,1,0) = (0,0,0) := by
  simp only [symb, cross, cofactor, mass, Prod.mk.injEq]
  refine ⟨?_, ?_, ?_⟩ <;> ring1

#print axioms invert
#print axioms characteristic
#print axioms fast
#print axioms transverse
#print axioms ordinary
end SolderSymbol
