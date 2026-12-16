import Mathlib.Data.Real.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Positivity

namespace FoldTriad

/- Hamiltonian derivatives and implicit cubic for the SO(3) triad.
H is the Hubble rate. All equalities are pointwise polynomial statements. -/
def b (g W x y : ℝ) := g*(W^2+x^2-y^2)
def D (m g W y : ℝ) := m-2*g^2*(W^2-y^2)
def J (g W y e p : ℝ) := 2*g*(y*e+W*p)
def R (m g W y e p x : ℝ) := D m g W y*x-2*g^2*x^3-J g W y e p
def Q (m g W y x : ℝ) := D m g W y-6*g^2*x^2
noncomputable def h (m g W y e p x : ℝ) :=
  (e^2+p^2+(b g W x y)^2+m*(y^2-x^2))/2+x*J g W y e p

theorem expansion (m g W y e p x : ℝ) :
    h m g W y e p x =
    h m g W y e p 0+x*J g W y e p-D m g W y*x^2/2+g^2*x^4/2 := by
  unfold h D b
  ring

theorem energy_at_root (m g W y e p x : ℝ) (root : R m g W y e p x=0) :
    h m g W y e p x - h m g W y e p 0 =
    x^2*(Q m g W y x + 3*g^2*x^2)/2 := by
  rw [expansion]
  unfold Q
  unfold R at root
  linear_combination -x*root

theorem flow_D (g W x y e p H : ℝ) :
    let Wd := e+2*g*x*y-H*W
    let yd := p+2*g*W*x-2*H*y
    (-4*g^2*(W*Wd-y*yd)) = -4*g^2*(W*e-y*p-H*(W^2-2*y^2)) := by
  intro Wd yd
  unfold Wd yd
  ring

theorem flow_J (m g W x y e p H : ℝ) :
    let Wd := e+2*g*x*y-H*W
    let yd := p+2*g*W*x-2*H*y
    let ed := -2*g*(W*b g W x y + x*p)-2*H*e
    let pd := -m*y+2*g*y*b g W x y-2*g*x*e-H*p
    2*g*(yd*e+y*ed+Wd*p+W*pd) =
      2*g*(2*e*p-m*W*y-4*H*y*e-2*H*W*p) := by
  intro Wd yd ed pd
  unfold Wd yd ed pd
  ring

theorem endpoint (m g W e p x : ℝ)
    (ends : m = 2*g^2*(W^2+3*x^2)) (pVal : W*p=2*g*x^3) :
    R m g W 0 e p x=0 ∧ Q m g W 0 x=0 ∧
    h m g W 0 e p (-2*x)-h m g W 0 e p x = -27*g^2*x^4/2 := by
  subst m
  unfold R Q h J D b
  refine ⟨?_, ?_, ?_⟩
  · linear_combination -2*g*pVal
  · ring
  · linear_combination -6*g*x*pVal

theorem forcing (g W x e p H : ℝ)
    (hg : 0<g) (hW : 0<W) (hx : 0<x) (he : 0<e) (hp : 0<p) (hc : H<0) :
    0 < 2*g*(2*e*p-2*H*W*p)-x*(-4*g^2*(W*e-H*W^2)) := by
  have hf : 0 < e-H*W := sub_pos.mpr (lt_trans (mul_neg_of_neg_of_pos hc hW) he)
  have t : 0 < 4*g*(e-H*W)*(p+g*x*W) := by positivity
  convert t using 1
  ring

theorem other_root (g x r : ℝ) :
    6*g^2*x^2*r-2*g^2*r^3-4*g^2*x^3 = -2*g^2*(r-x)^2*(r+2*x) := by ring

theorem regular_bound (m g W y e p x : ℝ) (root : R m g W y e p x=0)
    (reg : 0 ≤ Q m g W y x) : 2*D m g W y*|x| ≤ 3*|J g W y e p| := by
  have ha : J g W y e p = (D m g W y-2*g^2*x^2)*x := by
    unfold R at root
    linarith
  rw [ha, abs_mul]
  have lev : 2*D m g W y ≤ 3*|D m g W y-2*g^2*x^2| := by
    unfold Q at reg
    linarith [le_abs_self (D m g W y-2*g^2*x^2)]
  rw [← mul_assoc]
  exact mul_le_mul_of_nonneg_right lev (abs_nonneg x)

#print axioms expansion
#print axioms energy_at_root
#print axioms flow_D
#print axioms flow_J
#print axioms endpoint
#print axioms forcing
#print axioms other_root
#print axioms regular_bound
end FoldTriad
