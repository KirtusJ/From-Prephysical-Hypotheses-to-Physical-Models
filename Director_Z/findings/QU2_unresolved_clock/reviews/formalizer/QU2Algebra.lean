import Mathlib

/-! QU2 unresolved clock: algebraic steps L1-L6.
Halves are the scalar `(1/2 : k)`, `k` a field with `2 ≠ 0`; this covers ℚ, ℝ and
every field of characteristic 0. -/

open Matrix
open scoped Kronecker

namespace QU2

section Ring
variable {k R : Type*} [Field k] [Ring R] [Algebra k R]

/-- The part of `X` commuting with `J` when `J * J = -1`. -/
def lin (k : Type*) {R : Type*} [Field k] [Ring R] [Algebra k R] (J X : R) : R :=
  (1/2 : k) • (X - J * X * J)

/-- The part of `X` anticommuting with `J` when `J * J = -1`. -/
def anti (k : Type*) {R : Type*} [Field k] [Ring R] [Algebra k R] (J X : R) : R :=
  (1/2 : k) • (X + J * X * J)

/-- L1, sum. No hypothesis on `J` is needed. -/
theorem L1_sum (h2 : (2 : k) ≠ 0) (J X : R) : lin k J X + anti k J X = X := by
  unfold lin anti
  rw [← smul_add, show X - J * X * J + (X + J * X * J) = (2 : k) • X by
    rw [two_smul]; abel, smul_smul, one_div, inv_mul_cancel₀ h2, one_smul]

/-- L1, the linear part commutes with `J`. -/
theorem L1_comm (J X : R) (hJ : J * J = -1) : J * lin k J X = lin k J X * J := by
  unfold lin
  rw [mul_smul_comm, smul_mul_assoc]
  congr 1
  have h1 : J * (J * X * J) = -(X * J) := by
    rw [mul_assoc J X J, ← mul_assoc J J, hJ, neg_one_mul]
  have h2 : J * X * J * J = -(J * X) := by
    rw [mul_assoc (J * X), hJ, mul_neg_one]
  rw [mul_sub, sub_mul, h1, h2]; abel

/-- L1, the antilinear part anticommutes with `J`. -/
theorem L1_anticomm (J X : R) (hJ : J * J = -1) :
    J * anti k J X = -(anti k J X * J) := by
  unfold anti
  rw [mul_smul_comm, smul_mul_assoc, ← smul_neg]
  congr 1
  have h1 : J * (J * X * J) = -(X * J) := by
    rw [mul_assoc J X J, ← mul_assoc J J, hJ, neg_one_mul]
  have h2 : J * X * J * J = -(J * X) := by
    rw [mul_assoc (J * X), hJ, mul_neg_one]
  rw [mul_add, add_mul, h1, h2]; abel

/-- L2: both identities, for `L = lin k J P` and `A = anti k J P`. -/
theorem L2 (h2 : (2 : k) ≠ 0) (J P : R) (hJ : J * J = -1) (hP : P * P = P) :
    lin k J P * lin k J P + anti k J P * anti k J P = lin k J P ∧
    lin k J P * anti k J P + anti k J P * lin k J P = anti k J P := by
  have hq : (1/2 : k) * (1/2) * 2 = 1/2 := by field_simp
  have a3 : (J * P * J) * (J * P * J) = -(J * P * J) := by
    calc (J * P * J) * (J * P * J) = J * P * (J * J) * P * J := by noncomm_ring
      _ = -(J * (P * P) * J) := by rw [hJ]; noncomm_ring
      _ = _ := by rw [hP]
  unfold lin anti
  simp only [smul_mul_smul_comm]
  constructor
  · rw [← smul_add]
    have : (P - J * P * J) * (P - J * P * J) + (P + J * P * J) * (P + J * P * J)
        = (2 : k) • (P - J * P * J) := by
      calc _ = 2 • (P * P) + 2 • ((J * P * J) * (J * P * J)) := by noncomm_ring
        _ = _ := by rw [hP, a3, two_smul k]; abel
    rw [this, smul_smul, hq]
  · rw [← smul_add]
    have : (P - J * P * J) * (P + J * P * J) + (P + J * P * J) * (P - J * P * J)
        = (2 : k) • (P + J * P * J) := by
      calc _ = 2 • (P * P) - 2 • ((J * P * J) * (J * P * J)) := by noncomm_ring
        _ = _ := by rw [hP, a3, two_smul k]; abel
    rw [this, smul_smul, hq]

end Ring

section Clocks
variable {R : Type*} [Ring R]

/-- L4: `K = -(J1 * J2)` squares to one. -/
theorem L4_sq (J1 J2 : R) (hc : J1 * J2 = J2 * J1) (h1 : J1 * J1 = -1) (h2 : J2 * J2 = -1) :
    (-(J1 * J2)) * (-(J1 * J2)) = 1 := by
  calc _ = J1 * (J2 * J1) * J2 := by noncomm_ring
    _ = (J1 * J1) * (J2 * J2) := by rw [← hc]; noncomm_ring
    _ = 1 := by rw [h1, h2]; noncomm_ring

/-- L4: what commutes with `J1` and `J2` commutes with `K`. -/
theorem L4_comm (J1 J2 A : R) (h1 : A * J1 = J1 * A) (h2 : A * J2 = J2 * A) :
    A * (-(J1 * J2)) = (-(J1 * J2)) * A := by
  calc _ = -((A * J1) * J2) := by noncomm_ring
    _ = -(J1 * (A * J2)) := by rw [h1]; noncomm_ring
    _ = _ := by rw [h2]; noncomm_ring

/-- L4: what anticommutes with `J1` and commutes with `J2` anticommutes with `K`. -/
theorem L4_anticomm (J1 J2 A : R) (h1 : A * J1 = -(J1 * A)) (h2 : A * J2 = J2 * A) :
    A * (-(J1 * J2)) = -((-(J1 * J2)) * A) := by
  calc _ = -((A * J1) * J2) := by noncomm_ring
    _ = J1 * (A * J2) := by rw [h1]; noncomm_ring
    _ = _ := by rw [h2]; noncomm_ring

end Clocks

section Trace
variable {k : Type*} [Field k] {n m : Type*} [Fintype n] [DecidableEq n] [Fintype m]

/-- L3. -/
theorem L3 (h2 : (2 : k) ≠ 0) (J Y Z : Matrix n n k) (hJ : J * J = -1)
    (hY : Y * J = J * Y) (hZ : Z * J = -(J * Z)) : trace (Y * Z) = 0 := by
  have e : trace (Y * Z) = -trace (Y * Z) := by
    calc trace (Y * Z) = -trace (Y * Z * (J * J)) := by rw [hJ]; simp
      _ = -trace (J * (Y * Z * J)) := by rw [← mul_assoc, trace_mul_comm]
      _ = -trace (J * Y * (Z * J)) := by simp only [mul_assoc]
      _ = trace (J * Y * J * Z) := by rw [hZ]; simp [mul_assoc]
      _ = trace (Y * (J * J) * Z) := by rw [← hY]; simp only [mul_assoc]
      _ = -trace (Y * Z) := by rw [hJ]; simp
  have : (2 : k) * trace (Y * Z) = 0 := by linear_combination e
  exact (mul_eq_zero.mp this).resolve_left h2

omit [DecidableEq n] in
/-- L5, one factor. -/
theorem L5 (h2 : (2 : k) ≠ 0) (J S : Matrix n n k) (hJ : Jᵀ = -J) (hS : Sᵀ = S) :
    trace (J * S) = 0 := by
  have e : trace (J * S) = -trace (J * S) := by
    calc trace (J * S) = trace ((J * S)ᵀ) := (trace_transpose _).symm
      _ = -trace (J * S) := by rw [transpose_mul, hJ, hS, trace_mul_comm]; simp
  have : (2 : k) * trace (J * S) = 0 := by linear_combination e
  exact (mul_eq_zero.mp this).resolve_left h2

omit [DecidableEq n] in
/-- L5, Kronecker: skewness of `J1` and symmetry of `X` suffice; `J2`, `Y` are arbitrary. -/
theorem L5_kronecker_general (h2 : (2 : k) ≠ 0) (J1 X : Matrix n n k) (J2 Y : Matrix m m k)
    (hJ1 : J1ᵀ = -J1) (hX : Xᵀ = X) : trace ((J1 ⊗ₖ J2) * (X ⊗ₖ Y)) = 0 := by
  rw [← mul_kronecker_mul, trace_kronecker, L5 h2 J1 X hJ1 hX, zero_mul]

omit [DecidableEq n] in
/-- L5, Kronecker, as asked. -/
theorem L5_kronecker (J1 X : Matrix n n ℝ) (J2 Y : Matrix m m ℝ)
    (hJ1 : J1ᵀ = -J1) (_hJ2 : J2ᵀ = -J2) (hX : Xᵀ = X) (_hY : Yᵀ = Y) :
    trace ((J1 ⊗ₖ J2) * (X ⊗ₖ Y)) = 0 :=
  L5_kronecker_general two_ne_zero J1 X J2 Y hJ1 hX

omit [DecidableEq n] in
/-- A skew form vanishes on the diagonal. -/
theorem skew_form (h2 : (2 : k) ≠ 0) (J : Matrix n n k) (v : n → k) (hJ : Jᵀ = -J) :
    v ⬝ᵥ (J *ᵥ v) = 0 := by
  have e : v ⬝ᵥ (J *ᵥ v) = -(v ⬝ᵥ (J *ᵥ v)) := by
    calc v ⬝ᵥ (J *ᵥ v) = (Jᵀ *ᵥ v) ⬝ᵥ v := by rw [dotProduct_mulVec, mulVec_transpose]
      _ = -(v ⬝ᵥ (J *ᵥ v)) := by rw [hJ, neg_mulVec, neg_dotProduct, dotProduct_comm]
  have : (2 : k) * (v ⬝ᵥ (J *ᵥ v)) = 0 := by linear_combination e
  exact (mul_eq_zero.mp this).resolve_left h2

/-- L6. -/
theorem L6 (h2 : (2 : k) ≠ 0) (J : Matrix n n k) (v : n → k) (hJ : Jᵀ = -J)
    (hJ2 : J * J = -1) (hv : v ⬝ᵥ v = 1) :
    ((1/2 : k) • (vecMulVec v v + vecMulVec (J *ᵥ v) (J *ᵥ v))) *
      ((1/2 : k) • (vecMulVec v v + vecMulVec (J *ᵥ v) (J *ᵥ v))) =
    (1/2 : k) • ((1/2 : k) • (vecMulVec v v + vecMulVec (J *ᵥ v) (J *ᵥ v))) := by
  have o : v ⬝ᵥ (J *ᵥ v) = 0 := skew_form h2 J v hJ
  have o' : (J *ᵥ v) ⬝ᵥ v = 0 := by rw [dotProduct_comm]; exact o
  have u : (J *ᵥ v) ⬝ᵥ (J *ᵥ v) = 1 := by
    rw [dotProduct_mulVec, ← mulVec_transpose, hJ, neg_mulVec, mulVec_mulVec, hJ2,
      neg_mulVec, one_mulVec, neg_neg, hv]
  have key : ∀ a b c d : n → k,
      vecMulVec a b * vecMulVec c d = (b ⬝ᵥ c) • vecMulVec a d := by
    intro a b c d
    ext i j
    simp only [mul_apply, vecMulVec_apply, smul_apply, smul_eq_mul, dotProduct,
      Finset.sum_mul]
    exact Finset.sum_congr rfl fun x _ => by ring
  rw [smul_mul_smul_comm, smul_smul]
  congr 1
  rw [add_mul, mul_add, mul_add, key, key, key, key, hv, o, o', u]
  simp

end Trace
end QU2

#print axioms QU2.L1_sum
#print axioms QU2.L1_comm
#print axioms QU2.L1_anticomm
#print axioms QU2.L2
#print axioms QU2.L3
#print axioms QU2.L4_sq
#print axioms QU2.L4_comm
#print axioms QU2.L4_anticomm
#print axioms QU2.L5
#print axioms QU2.L5_kronecker_general
#print axioms QU2.L5_kronecker
#print axioms QU2.skew_form
#print axioms QU2.L6
