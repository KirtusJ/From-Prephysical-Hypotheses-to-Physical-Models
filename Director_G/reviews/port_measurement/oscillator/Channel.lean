import Mathlib

/-! Finite and scalar steps of the channel comparison. The solver is external. -/
namespace PointerChannel
open Finset

/-- For detectors that independently retain each excitation with probability η,
    the conditional parity expectation at input n is this binomial sum. -/
theorem thinnedParity (η : ℝ) (n : ℕ) :
    (∑ k ∈ range (n+1), (-η)^k * (1-η)^(n-k) * (n.choose k : ℝ))
        = (1-2*η)^n := by
  rw [← add_pow]
  congr 1
  ring

/-- A contraction measured against a dual vector. The first premise is
    the weighted Hilbert-Schmidt inequality squared. -/
theorem response (v t q r e y : ℝ)
    (hv : v^2 ≤ t*q) (hr : |r| ≤ e) (hy : y = v+r) :
    y ≤ Real.sqrt (t*q) + e := by
  have h : |v| ≤ Real.sqrt (t*q) := by
    rw [← Real.sqrt_sq_eq_abs]
    exact Real.sqrt_le_sqrt hv
  linarith [le_abs_self v, le_abs_self r]

def form {n : ℕ} (G : Fin n → Fin n → ℝ) (x : Fin n → ℝ) : ℝ :=
  ∑ i, ∑ j, G i j * (x i * x j)

/-- Complete two orthogonal directions to a frame in dimension three.
    Given its resolution of identity, the last direction consumes at least r. -/
theorem plane (G : Fin 3 → Fin 3 → ℝ) (x y z : Fin 3 → ℝ) (r : ℝ)
    (frame : ∀ i j, x i*x j + y i*y j + z i*z j = if i = j then 1 else 0)
    (floor : r ≤ form G z) :
    form G x + form G y ≤ (∑ i, G i i) - r := by
  have h : form G x + form G y + form G z = ∑ i, G i i := by
    unfold form
    simp only [← sum_add_distrib, ← mul_add, frame]
    simp
  linarith

/-- The two measurement directions are weighted by cos and sin of the
    half-angle of the spin settings. -/
theorem chsh (a b x y u v t q r k e : ℝ)
    (ha : 0 ≤ a) (hb : 0 ≤ b) (h : a^2+b^2 = 1)
    (h1 : x ≤ u+e) (h2 : y ≤ v+e)
    (hu : u^2 ≤ t*q) (hv : v^2 ≤ t*r)
    (ht : 0 ≤ t) (hqr : q+r ≤ k) (he : 0 ≤ e) :
    2*(a*x+b*y) ≤ 2*Real.sqrt (t*k) + 2*Real.sqrt 2*e := by
  have hh : (a*u+b*v)^2 ≤ t*k := by
    have w : (a*u+b*v)^2 ≤ u^2+v^2 := by
      nlinarith [sq_nonneg (a*v-b*u), congrArg (fun z => z*(u^2+v^2)) h]
    nlinarith [mul_le_mul_of_nonneg_left hqr ht]
  have bound (s c : ℝ) (hs : s^2 ≤ c) : s ≤ Real.sqrt c := by
    exact le_trans (le_abs_self _) ((Real.sqrt_sq_eq_abs s) ▸ Real.sqrt_le_sqrt hs)
  have sum : a+b ≤ Real.sqrt 2 := bound _ _ (by nlinarith [sq_nonneg (a-b)])
  nlinarith [bound _ _ hh, mul_le_mul_of_nonneg_left h1 ha,
    mul_le_mul_of_nonneg_left h2 hb, mul_le_mul_of_nonneg_right sum he]

/-- If the pointer outcomes have a joint record, condition on that record.
    The spin at each setting may still be randomized. -/
theorem simultaneous (a b c d : ℝ) (ha : |a| ≤ 1) (hb : |b| ≤ 1)
    (hc : c=1 ∨ c = -1) (hd : d=1 ∨ d = -1) :
    a*(c+d)+b*(c-d) ≤ 2 := by
  rw [abs_le] at ha hb
  rcases hc with h|h <;> rcases hd with j|j <;> rw [h,j] <;> linarith

#print axioms thinnedParity
#print axioms response
#print axioms plane
#print axioms chsh
#print axioms simultaneous
/-- Independent symmetric arms with no-click marginal p and joint
    no-click mass b. Equal signs score +1. No discarded trials. -/
theorem clicks (none left right both p b : ℝ)
    (h : none + left + right + both = 1)
    (l : none + left = p) (r : none + right = p) (h0 : none = b) :
    none - left - right + both = 1 - 4*(p-b) := by
  linarith

/-- A bounded score on a fixed state can lose at most twice the
    mass of trials whose binary response is changed. -/
theorem flipCost (a b p : ℝ) (ha : |a| ≤ p) (hb : |b| ≤ p) :
    |a - b| ≤ 2*p := by
  rw [abs_le] at ha hb ⊢
  constructor <;> linarith

#print axioms clicks
#print axioms flipCost
end PointerChannel
