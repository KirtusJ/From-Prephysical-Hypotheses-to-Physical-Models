import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.NormNum
import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Module.LinearMap.Basic
import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.BigOperators.Group.Finset.Defs
import Mathlib.Algebra.Group.Equiv.Defs
import Mathlib.Algebra.Group.Action.Defs
import Mathlib.Algebra.Group.Units.Equiv
import Mathlib.Tactic.Abel

namespace DeckLift

/- The sign is (-1)^q. Geometry, the period prescription and the
   identification of the finite quadratic space are inputs. -/

theorem flagCoeff (r s : ℤ) :
    (-r)*(r-s) + (-r)*s + (r-s)*s = -(r^2-r*s+s^2) := by ring

theorem polarTest (a b d e : ℤ) (ha : a*a=1) (hb : b*b=1)
    (hn : d ≠ 0) (h : a*b*d=e) : (d=e ↔ a=b) := by
  have he : e=a*b*d := h.symm
  subst e
  -- The reverse direction needs no cancellation. Nonvanishing of d
  -- is needed for the forward direction and is an explicit hypothesis.
  constructor
  · intro hd
    have ht : 1=a*b := mul_right_cancel₀ hn (by simpa using hd)
    calc
      a = a*1 := by ring
      _ = a*(a*b) := by rw [← ht]
      _ = b := by rw [← mul_assoc,ha,one_mul]
  · intro h'
    rw [h',hb,one_mul]

section Counting
variable {V : Type} [Fintype V] [AddCommGroup V]
def hit (a b : ℤ) : ℤ := if a=b then 1 else 0

theorem hitEq (a b : ℤ) (ha : a^2=1) (hb : b^2=1) :
    2*hit a b = 1+a*b := by
  unfold hit
  split_ifs with h
  · rw [h]
    linarith
  · have hh : (a-b)*(a+b)=0 := by linarith
    have hu := (mul_eq_zero.mp hh).resolve_left (sub_ne_zero.mpr h)
    rw [show a= -b by linarith]
    linarith

def corr (f : V → ℤ) (u : V) : ℤ := ∑ v, f v * f (u+v)

theorem shiftSum (f : V → ℤ) (u : V) :
    (∑ v, f (u+v)) = ∑ v, f v := Equiv.sum_comp (Equiv.addLeft u) f

theorem oppositeSum (f : V → ℤ) (w : V) (h : ∀ v, f (w+v)= -f v) :
    ∑ v, f v = 0 := by
  have hh := shiftSum f w
  simp_rw [h,Finset.sum_neg_distrib] at hh
  linarith

theorem corrSum (f : V → ℤ) : (∑ u, corr f u) = (∑ v, f v)^2 := by
  unfold corr
  rw [Finset.sum_comm]
  have hu (v : V) : (∑ u, f (u+v)) = ∑ u, f u := by
    simpa only [add_comm v] using shiftSum f v
  simp_rw [← Finset.mul_sum, hu]
  rw [← Finset.sum_mul,sq]

theorem offRadical (f : V → ℤ) (u w : V)
    (h : ∀ v, f (w+v)*f (u+(w+v)) = -(f v*f (u+v))) :
    corr f u = 0 := oppositeSum (fun v => f v * f (u+v)) w h

theorem onRadical (f : V → ℤ) (u : V) (hf : ∀ v, f v^2 = 1)
    (h : ∀ v, f (u+v)=f v) :
    corr f u = Fintype.card V := by
  unfold corr
  simp_rw [h, ← sq, hf]
  simp

theorem row (f : V → ℤ) (hf : ∀ v, f v^2=1) (t : ℤ) (ht : t^2=1) (u : V) :
    4 * (∑ v, hit t (f v)*hit t (f (u+v))) =
    (Fintype.card V : ℤ)+2*t*(∑ v, f v)+corr f u := by
  rw [Finset.mul_sum]
  have hh (v : V) : 4*(hit t (f v)*hit t (f (u+v))) =
      1+t*f v+t*f (u+v)+f v*f (u+v) := by
    rw [show 4*(hit t (f v)*hit t (f (u+v))) =
        (2*hit t (f v))*(2*hit t (f (u+v))) by ring,hitEq _ _ ht (hf v),
        hitEq _ _ ht (hf (u+v))]
    linear_combination f v * f (u+v) * ht
  simp_rw [hh,Finset.sum_add_distrib,← Finset.mul_sum,shiftSum f u]
  simp only [Finset.sum_const,Finset.card_univ,nsmul_eq_mul,mul_one]
  unfold corr
  ring

def pairs (f : V → ℤ) (s t : ℤ) : ℤ :=
  ∑ u, hit s (f u) * (∑ v, hit t (f v)*hit t (f (u+v)))

theorem expandRow (f : V → ℤ) (hf : ∀ v, f v^2=1)
    (s t : ℤ) (hs : s^2=1) (ht : t^2=1) (u : V)
    (rad : corr f u ≠ 0 → f u=1) :
    8 * (hit s (f u) * (∑ v, hit t (f v)*hit t (f (u+v)))) =
    ((Fintype.card V : ℤ)+2*t*(∑ v, f v)) * (1+s*f u) + (1+s)*corr f u := by
  have hh : f u*corr f u=corr f u := by
    by_cases h : corr f u=0
    · rw [h,mul_zero]
    rw [rad h,one_mul]
  generalize hZ : (∑ v, hit t (f v)*hit t (f (u+v))) = z
  rw [show 8*(hit s (f u)*z) = 2*hit s (f u)*(4*z) by ring,
      hitEq _ _ hs (hf u),← hZ,row f hf t ht u]
  linear_combination s * hh

theorem census (f : V → ℤ) (hf : ∀ v, f v^2=1)
    (s r : ℤ) (hs : s^2=1) (hr : r^2=1)
    (hG : (∑ v, f v) = 256*s)
    (rad : ∀ u, corr f u ≠ 0 → f u=1) :
    8*pairs f s (s*r) =
      (Fintype.card V : ℤ)^2 + (1+2*r)*256*(Fintype.card V : ℤ)
       + (1+2*r+s)*65536 := by
  have ht : (s*r)^2=1 := by rw [mul_pow,hs,hr,one_mul]
  have size : (∑ u, corr f u) = 65536 := by
    rw [corrSum, hG, mul_pow, hs]
    norm_num
  unfold pairs
  rw [Finset.mul_sum]
  simp_rw [fun u => expandRow f hf s (s*r) hs ht u (rad u)]
  rw [Finset.sum_add_distrib,← Finset.mul_sum,← Finset.mul_sum, size,
      Finset.sum_add_distrib,← Finset.mul_sum,hG]
  simp only [Finset.sum_const,Finset.card_univ,nsmul_eq_mul,mul_one]
  ring_nf
  simp only [hs, show s^4=1 by rw [show (4:ℕ)=2*2 by decide,pow_mul,hs,one_pow]]
  ring

/-- Project a complete signed sum onto the orthogonal complement.
    The two supplied identities are finite character orthogonality
    and completing the square with constant sign on the coset. -/
theorem gaussProjection {T : Type} [Fintype T] [Nonempty T]
    (a : V → ℤ) (f : V → ℤ) (b : V → T → ℤ) (t : T → V) (s : ℤ)
    (orth : ∀ x, (∑ i, b x i) = (Fintype.card T : ℤ)*a x)
    (tw : ∀ x i, b x i = s*f (t i+x))
    (h : (∑ x, f x)=256) :
    (∑ x, a x) = 256*s := by
  apply mul_left_cancel₀ (show (Fintype.card T : ℤ) ≠ 0 by positivity)
  calc
    _ = ∑ x, ∑ i, b x i := by simp_rw [orth,← Finset.mul_sum]
    _ = ∑ i : T, s*256 := by
      rw [Finset.sum_comm]
      refine Finset.sum_congr rfl (fun i _ => ?_)
      simp_rw [tw,← Finset.mul_sum,shiftSum f (t i), h]
    _ = _ := by simp only [Finset.sum_const,Finset.card_univ,nsmul_eq_mul]; ring

theorem nonzeroChoice (m : ℤ) (h : 8192 ≤ m) (s r : ℤ)
    (hs : s^2=1) (hr : r^2=1) :
    0 < m^2 + (1+2*r)*256*m + (1+2*r+s)*65536 := by
  have rr : 0 ≤ (1+r)*m :=
    mul_nonneg (by nlinarith [sq_nonneg (1+r)]) (by linarith)
  have h1 : -1 ≤ s := by nlinarith [sq_nonneg (1+s)]
  have h2 : -1 ≤ r := by nlinarith [sq_nonneg (1+r)]
  nlinarith [sq_nonneg (m-8192)]

end Counting

#print axioms flagCoeff
#print axioms polarTest
#print axioms hitEq
#print axioms shiftSum
#print axioms oppositeSum
#print axioms corrSum
#print axioms offRadical
#print axioms onRadical
#print axioms row
#print axioms expandRow
#print axioms census
#print axioms gaussProjection
#print axioms nonzeroChoice

end DeckLift
