import EdgeProof
import Mathlib.Data.Real.Sqrt
import Mathlib.Tactic.NormNum
open Finset
namespace DecoderCheck
noncomputable section

-- Composition with a sign reversal on the supported axes permutes the
-- strategies, fixes an off-support row and negates the output sign.
theorem cancel {G : Type} [Fintype G] (pair : G ≃ G) (f : G → ℝ)
    (neg : ∀ g, f (pair g) = - f g) : ∑ g, f g = 0 := by
  have h := Equiv.sum_comp pair f
  simp_rw [neg,sum_neg_distrib] at h
  linarith

-- Each raw coefficient has scaled error < 1. After taking a signed sum
-- of n rows, the scalar and the three spatial errors are each <= n.
theorem pauli (x y z a b c : ℝ)
    (unit : a^2+b^2+c^2 ≤ 1) :
    x*a+y*b+z*c ≤ Real.sqrt (x^2+y^2+z^2) := by
  have cs : (x*a+y*b+z*c)^2 ≤ (x^2+y^2+z^2)*(a^2+b^2+c^2) := by
    nlinarith only [sq_nonneg (x*b-y*a),sq_nonneg (x*c-z*a),sq_nonneg (y*c-z*b)]
  have p : 0 ≤ x^2+y^2+z^2 := by positivity
  have bnd := cs.trans (mul_le_mul_of_nonneg_left unit p)
  rw [mul_one] at bnd
  exact le_trans (le_abs_self _) (by rw [← Real.sqrt_sq_eq_abs];exact Real.sqrt_le_sqrt bnd)

theorem budget (x y z a b c L : ℝ)
    (unit : a^2+b^2+c^2 ≤ 1) (h : x^2+y^2+z^2 ≤ L^2) (hl : 0 ≤ L) :
    x*a+y*b+z*c ≤ L := by
  have p := pauli x y z a b c unit
  exact p.trans (by simpa [Real.sqrt_sq hl] using Real.sqrt_le_sqrt h)

theorem transfer (n scalar x y z de dx dy dz a b c L rhs : ℝ)
    (unit : a^2+b^2+c^2 ≤ 1) (n0 : 0 ≤ n)
    (he : de ≤ n) (hx : |dx| ≤ n) (hy : |dy| ≤ n) (hz : |dz| ≤ n)
    (room : L=rhs-scalar-3*n) (pos : 0 ≤ L)
    (squares : x^2+y^2+z^2 ≤ L^2) :
    scalar+de+(x+dx)*a+(y+dy)*b+(z+dz)*c ≤ rhs := by
  have e : dx^2+dy^2+dz^2 ≤ (2*n)^2 := by
    rw [abs_le] at hx hy hz
    nlinarith [mul_nonneg (sub_nonneg.mpr hx.2) (by linarith [hx.1] : 0 ≤ n+dx),
      mul_nonneg (sub_nonneg.mpr hy.2) (by linarith [hy.1] : 0 ≤ n+dy),
      mul_nonneg (sub_nonneg.mpr hz.2) (by linarith [hz.1] : 0 ≤ n+dz)]
  linarith only [room,he,budget x y z a b c L unit squares pos,
    budget dx dy dz a b c (2*n) unit e (by linarith)]

-- If interpolation between two endpoint columns misses the target column by
-- at most eta, the same edge capacities suffice throughout the interval.
theorem interpolate {I E : Type} [Fintype I] [Fintype E] [DecidableEq I]
    (l r : E → I) (u v err : I → ℝ) (t a η : ℝ) (ht : 0 ≤ t) (hb : t ≤ 1)
    (ha : 0 ≤ a)
    (left : ∀ y, EdgeProof.ternary y →
      EdgeProof.dot y u + η*(∑ i,|y i|) ≤ a * EdgeProof.cap l r y)
    (right : ∀ y, EdgeProof.ternary y →
      EdgeProof.dot y v + η*(∑ i,|y i|) ≤ a * EdgeProof.cap l r y)
    (bounds : ∀ i, |err i| ≤ η) :
    ∃ b : E → ℝ, (∀ e, |b e| ≤ a) ∧
      EdgeProof.edges l r b = (fun i => (1-t)*u i+t*v i) + err := by
  apply EdgeProof.robust l r _ err a η ha _ bounds
  intro y hy
  have h : EdgeProof.dot y (fun i => (1-t)*u i+t*v i) =
      (1-t)*EdgeProof.dot y u+t*EdgeProof.dot y v := by
    unfold EdgeProof.dot
    rw [mul_sum,mul_sum,← sum_add_distrib]
    apply sum_congr rfl
    intro i _
    ring
  rw [h]
  linarith only [mul_le_mul_of_nonneg_left (left y hy) (sub_nonneg.mpr hb),
    mul_le_mul_of_nonneg_left (right y hy) ht]

theorem scoreProtection (x w e : ℝ) (hx : 67172/100000 ≤ x) (hw : w ≤ 4/1000)
    (he : x-w ≤ e) : 2/3 < e := by linarith

theorem repairRadius (r z : ℝ) (h : |r-z| ≤ 1/80) :
    |80*(r-z)| ≤ 1 ∧ z+(1/20)*(2/8)*(80*(r-z))=r := by
  rw [abs_le] at h
  constructor
  · rw [abs_le];constructor <;> linarith
  · ring

#print axioms cancel
#print axioms pauli
#print axioms transfer
#print axioms interpolate
#print axioms scoreProtection
#print axioms repairRadius
end
end DecoderCheck
