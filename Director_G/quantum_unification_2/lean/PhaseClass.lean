import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.NormNum
import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Module.LinearMap.Basic

namespace PhaseClass

/- The geometric identities, differential characters, curves and
   interval bounds are hypotheses for these algebraic implications. -/

theorem integrated (a b c d e f : ℤ) (x : d+e+f=0) (y : b+c+f=0)
    (z : a+c+e=0) (w : a+b+d=0) :
    a=f ∧ b=e ∧ c=d ∧ a+b+c=0 := by omega

section Flat
variable {G F : Type} [AddCommGroup G] [AddCommGroup F]

theorem killedByDegree (p : G →+ F) (t : F →+ G)
    (ht : ∀ x, t (p x) = (2:ℤ) • x)
    (h2 : ∀ x, (2:ℤ) • x = 0 → p x = 0 → x = 0) :
    Function.Injective p := by
  intro x y h
  have k : p (x-y) = 0 := by rw [map_sub,h,sub_self]
  exact sub_eq_zero.mp (h2 (x-y) (by rw [← ht,k,map_zero]) k)

theorem doubleOrder (p : F →+ G) (hp : Function.Injective p)
    (a : G) (b : F) (h : (2:ℤ) • a = p b) (n : b ≠ 0) (k : (2:ℤ) • b = 0) :
    (2:ℤ) • a ≠ 0 ∧ (4:ℤ) • a = 0 := by
  constructor
  · rw [h]
    intro hc
    exact n (hp (by rw [hc, map_zero]))
  · rw [show (4:ℤ) = 2*2 by decide,mul_smul,h,← map_zsmul,k,map_zero]

theorem exactFour (a : G) (h : (2:ℤ) • a ≠ 0)
    (k : (4:ℤ) • a = 0) (b : ℤ) : b • a = 0 ↔ 4 ∣ b := by
  constructor
  · intro t
    have hmod : (b%4) • a = 0 := by
      rw [Int.emod_def, sub_smul, mul_comm (4:ℤ), mul_smul, k, t, smul_zero, sub_zero]
    have cases : b%4 = 0 ∨ b%4 = 1 ∨ b%4 = 2 ∨ b%4 = 3 := by omega
    rcases cases with z|z|z|z
    · omega
    · rw [z,one_smul] at hmod
      exact False.elim (h (by rw [hmod,smul_zero]))
    · rw [z] at hmod
      exact False.elim (h hmod)
    · have ha : a = 0 := by
        rw [z] at hmod
        calc
          a = ((4:ℤ)-3) • a := by norm_num
          _ = 0 := by rw [sub_smul,k,hmod,sub_zero]
      exact False.elim (h (by rw [ha,smul_zero]))
  · rintro ⟨t,rfl⟩
    rw [mul_comm,mul_smul,k,smul_zero]

theorem independent (P U : G) (n : ∀ m : ℤ, m • P = 0 → m = 0)
    (d : (2:ℤ) • U ≠ 0) (k : (4:ℤ) • U = 0) (a b : ℤ) :
    a • P + b • ((2:ℤ) • P + U) = 0 ↔ a+2*b=0 ∧ 4 ∣ b := by
  rw [smul_add,← add_assoc,← mul_smul,← add_smul]
  constructor
  · intro h
    have h' := congrArg (fun x : G => (4:ℤ) • x) h
    change (4:ℤ) • ((a+b*2) • P + b • U) = (4:ℤ) • (0:G) at h'
    rw [smul_add,← mul_smul,← mul_smul (4:ℤ) b,mul_comm (4:ℤ) b,mul_smul b (4:ℤ),k,
        smul_zero,smul_zero,add_zero] at h'
    have h'' := n _ h'
    rw [show a+b*2=0 by omega,zero_smul,zero_add] at h
    exact ⟨by omega,(exactFour U d k b).mp h⟩
  · rintro ⟨h,r⟩
    rw [show a+b*2=0 by omega,zero_smul,zero_add]
    exact (exactFour U d k b).mpr r
end Flat

theorem gram (a b c x y z w : ℤ) (m : a+b+c=0)
    (hx : 3*x=3*(4+a)+(4+b)+(4+c))
    (hy : 3*y=3*(4+a)+(4+c)+(4+b))
    (hz : z=3*(4+b)+3*(4+c)+(4+a))
    (hw : w=3*(4+c)+3*(4+b)+(4+a))
    (px : 0≤x) (pz : 0≤z)
    (r : a+2*b=0) (t : 4 ∣ b) :
    a=8 ∧ b= -4 ∧ c= -4 ∧ x=12 ∧ y=12 ∧ z=12 ∧ w=12 := by omega

theorem pairSums (x y dot : ℝ) (hx : x=12) (hy : y=12)
    (h : dot= -12) : x + 2*dot + y = 0 := by linarith

theorem index (x y z w : ℤ) (h : x+y=0) (k : z+w=0) :
    2*(x+y+z+w+x*y*z+x*y*w+x*z*w+y*z*w)=0 := by
  rw [show y= -x by omega,show w= -z by omega]
  ring

theorem atLift (phase η : ℝ) (k m : ℤ)
    (e : 2*phase + 2*η = (k : ℝ)) (lo : 295594 ≤ 10000000*η)
    (hi : 10000000*η ≤ 296107) :
    295594 ≤ 10000000*|phase-(m:ℝ)| := by
  rcases le_or_gt k (2*m) with h|h
  · have hc : (k:ℝ) ≤ 2*(m:ℝ) := by exact_mod_cast h
    linarith [neg_le_abs (phase-(m:ℝ))]
  · have hs : 2*m+1 ≤ k := by omega
    have hc : 2*(m:ℝ)+1 ≤ (k:ℝ) := by exact_mod_cast hs
    linarith [le_abs_self (phase-(m:ℝ))]

theorem noCorrection (phase e : ℝ) (H : ∀ m : ℤ, 295594 ≤ 10000000*|phase-(m:ℝ)|)
    (small : 10000000*|e| < 295594) (m : ℤ) : phase+e ≠ (m:ℝ) := by
  intro h
  have p := H m
  rw [show phase-(m:ℝ) = -e by linarith,abs_neg] at p
  linarith

#print axioms integrated
#print axioms killedByDegree
#print axioms doubleOrder
#print axioms exactFour
#print axioms independent
#print axioms gram
#print axioms pairSums
#print axioms index
#print axioms atLift
#print axioms noCorrection

end PhaseClass
