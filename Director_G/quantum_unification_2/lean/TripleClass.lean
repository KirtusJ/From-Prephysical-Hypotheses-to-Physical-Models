import Mathlib.Algebra.Group.Subgroup.Basic
import Mathlib.Algebra.Group.Hom.Basic
import Mathlib.Tactic.NoncommRing
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Abel
import Mathlib.Tactic.NormNum
import Mathlib.Analysis.Complex.Basic

namespace TripleClass

section Classes
variable {R : Type*} [Ring R]

/- The spaces can be taken in the endomorphism algebra of a
   direct sum. No commutativity of the cochains is used. -/
structure Grading (R : Type*) [Ring R] where
  d : R →+ R
  sq : ∀ a, d (d a) = 0
  even : AddSubgroup R
  odd : AddSubgroup R
  left : ∀ {a b}, a ∈ even → d (a*b) = d a*b + a*d b
  right : ∀ {a b}, a ∈ odd → d (a*b) = d a*b - a*d b

def triple (a c x y : R) : R := x*c+a*y

variable (g : Grading R) {a b c x y s t : R}

theorem cycle (oa : a ∈ g.odd) (ox : x ∈ g.odd)
    (ha : g.d a = 0) (hc : g.d c = 0)
    (hx : g.d x = a*b) (hy : g.d y = b*c) :
    g.d (triple a c x y) = 0 := by
  simp [triple,g.right ox,g.right oa,hx,hy,ha,hc,mul_assoc]

theorem primitives (oa : a ∈ g.odd) (es : s ∈ g.even)
    (ha : g.d a = 0) (hc : g.d c = 0) :
    triple a c (x+g.d s) (y+g.d t) - triple a c x y = g.d (s*c-a*t) := by
  rw [map_sub,g.left es,g.right oa,ha,hc]
  unfold triple
  noncomm_ring

theorem shiftLeft (es : s ∈ g.even) (hb : g.d b = 0)
    (hx : g.d x = a*b) (hy : g.d y = b*c) :
    g.d (x+s*b) = (a+g.d s)*b ∧
    triple (a+g.d s) c (x+s*b) y - triple a c x y = g.d (s*y) := by
  rw [map_add,g.left es,g.left es,hx,hy,hb]
  unfold triple
  constructor <;> noncomm_ring

theorem shiftCenter (oa : a ∈ g.odd) (es : s ∈ g.even)
    (ha : g.d a = 0) (hc : g.d c = 0)
    (hx : g.d x = a*b) (hy : g.d y = b*c) :
    g.d (x-a*s) = a*(b+g.d s) ∧ g.d (y+s*c) = (b+g.d s)*c ∧
    triple a c (x-a*s) (y+s*c) = triple a c x y := by
  rw [map_sub,map_add,g.right oa,g.left es,ha,hc,hx,hy]
  unfold triple
  refine ⟨?_,?_,?_⟩ <;> noncomm_ring

theorem shiftRight (ob : b ∈ g.odd) (ox : x ∈ g.odd)
    (hb : g.d b = 0) (hx : g.d x = a*b) (hy : g.d y = b*c) :
    g.d (y-b*s) = b*(c+g.d s) ∧
    triple a (c+g.d s) x (y-b*s) - triple a c x y = -g.d (x*s) := by
  rw [map_sub,g.right ob,g.right ox,hb,hx,hy]
  unfold triple
  constructor <;> noncomm_ring

theorem pairing {K : Type*} [AddCommGroup K] (T : R →+ K)
    (coh : ∀ u, T (g.d u) = 0)
    {a₃ p : R} (third : g.d a₃ = triple a c x y - p) :
    T (triple a c x y) = T p := by
  have q := coh a₃
  rw [third,map_sub] at q
  exact sub_eq_zero.mp q
end Classes

section Scalar
variable {K : Type*} [Field K] [CharZero K]

def determinant (a b e f l m n : K) := a*f*l + b*e*m - a*e*n

omit [CharZero K] in
theorem traceFormula (a b e f l m n : K) :
    16*(a*e*n-a*f*l-b*e*m) = -16*determinant a b e f l m n := by
  unfold determinant
  ring

theorem transverse {d s h k : K}
    (dh : d ≠ 0) (actors : h*k ≠ 0)
    (orderThree : (-16:K)*s*h = -16*d*h^2*k) :
    s = d*h*k ∧ s ≠ 0 := by
  have nh := left_ne_zero_of_mul actors
  have eq : s = d*h*k := by
    apply mul_left_cancel₀ (mul_ne_zero (show (-16:K) ≠ 0 by norm_num) nh)
    linear_combination orderThree
  exact ⟨eq,by rw [eq,mul_assoc];exact mul_ne_zero dh actors⟩

omit [CharZero K] in
theorem oppositeMotion {v w s d : K}
    (q : d ≠ 0) (l : s = d*v) (r : s = -d*w) : w = -v := by
  apply mul_left_cancel₀ q
  linear_combination r-l
end Scalar

open Filter Topology
theorem leaveDivisor {e : ℂ} (nz : e ≠ 0)
    {m : ℝ → ℂ} (h : Tendsto (fun t => m t / (t:ℂ)^2) (𝓝[≠] 0) (𝓝 e)) :
    ∀ᶠ t in 𝓝[≠] (0:ℝ), m t ≠ 0 := by
  filter_upwards [h.eventually (isOpen_ne.mem_nhds nz)] with t a
  exact fun z => a (show m t / (t:ℂ)^2 = 0 by rw [z,zero_div])

#print axioms cycle
#print axioms primitives
#print axioms shiftLeft
#print axioms shiftCenter
#print axioms shiftRight
#print axioms pairing
#print axioms traceFormula
#print axioms transverse
#print axioms oppositeMotion
#print axioms leaveDivisor

end TripleClass
