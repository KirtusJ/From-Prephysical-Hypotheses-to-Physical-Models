import Mathlib

namespace RelativeRead
open Finset

/-- The promised source rectangle, five pump levels, and two local references
    can be supplied out of one fixed number sector. -/
theorem sector (n y a b r s L : ℕ) (hn : n ≤ 67) (hy : y ≤ 47) (ha : a ≤ 1)
    (hb : b ≤ 4) (hr : r < L) (hs : s < L) :
    let K := 171 + 3*(L-1)
    let v := n+2*y+2*a+2*b+r+2*s
    (K-v)+v=K := by dsimp; omega

/-- Orthogonal residual numbers erase exactly unequal total charges. -/
theorem traceSupply (x y K : ℕ) (hx : x ≤ K) (hy : y ≤ K) :
    K-x = K-y ↔ x=y := by omega

/-- A local transition with a compensating reference shift is invariant. -/
theorem matching (i j r s : ℕ) (h : i ≤ j) :
    i+r = j+s ↔ r = s+(j-i) := by omega

/-- Each tangent intersection dominates the unit direction in its arc. -/
theorem tangent (a t b : ℝ) (ha : a ≤ t) (hb : t ≤ b) (hp : 0 < 1+a*b) :
    1 ≤ ((1-t^2)*(1-a*b)+2*t*(a+b))/((1+t^2)*(1+a*b)) := by
  rw [le_div_iff₀ (mul_pos (by positivity) hp)]
  nlinarith [mul_nonneg (sub_nonneg.mpr ha) (sub_nonneg.mpr hb)]

/-- Every direction in the closed right semicircle admits this parameter. -/
theorem parametrise (x y : ℝ) (h : x^2+y^2=1) (hx : 0 ≤ x) :
    ∃ t : ℝ, -1 ≤ t ∧ t ≤ 1 ∧ x=(1-t^2)/(1+t^2) ∧ y=2*t/(1+t^2) := by
  have p : 0 < 1+x := by linarith
  refine ⟨y/(1+x), ?_, ?_, ?_, ?_⟩
  · rw [le_div_iff₀ p]; nlinarith [sq_nonneg (y+1),sq_nonneg x]
  · rw [div_le_iff₀ p]; nlinarith [sq_nonneg (y-1),sq_nonneg x]
  · rw [eq_div_iff (by positivity)]
    field_simp
    ring_nf
    nlinarith [congrArg (fun z => x*z) h]
  · rw [eq_div_iff (by positivity)]
    field_simp
    ring_nf
    nlinarith [congrArg (fun z => y*z) h]

/-- Signed score is bounded by the variation of the count weights. -/
theorem variation {ι : Type} (I : Finset ι) (v f : ι → ℝ)
    (h : ∀ i ∈ I, |f i| ≤ 1) :
    |∑ i ∈ I, v i * f i| ≤ ∑ i ∈ I, |v i| := by
  refine le_trans (abs_sum_le_sum_abs _ _) (sum_le_sum ?_)
  intro i hi
  rw [abs_mul]
  simpa using mul_le_mul_of_nonneg_left (h i hi) (abs_nonneg (v i))

/-- Post-processing cannot increase signed variation. In particular each
    additional independent dark arm acts as a count convolution on the
    zero vs one transmitted quantum subexperiment. -/
theorem contract {ι κ : Type} [Fintype ι] [Fintype κ]
    (v : ι → ℝ) (P : ι → κ → ℝ) (pos : ∀ i j, 0 ≤ P i j)
    (mass : ∀ i, ∑ j, P i j = 1) :
    (∑ j, |∑ i, v i*P i j|) ≤ ∑ i, |v i| := by
  calc
    _ ≤ ∑ j, ∑ i, |v i * P i j| := sum_le_sum fun j _ => abs_sum_le_sum_abs _ _
    _ = _ := by
      rw [sum_comm]
      refine sum_congr rfl ?_
      intro i _
      simp_rw [abs_mul, abs_of_nonneg (pos i _)]
      rw [← mul_sum, mass, mul_one]

/-- If the one-quantum term dominates on the nonempty counts, only the
    empty count remains positive. -/
theorem overlap (u v empty : ℝ) (he : 0 ≤ empty) (hn : u-v-empty ≤ 0) :
    |empty|+|u-v-empty| = u+v-2*(u-empty) := by
  rw [abs_of_nonneg he, abs_of_nonpos hn]
  ring

#print axioms sector
#print axioms traceSupply
#print axioms matching
#print axioms tangent
#print axioms parametrise
#print axioms variation
#print axioms contract
#print axioms overlap

/-- A proper marginal has an omitted local flip. The character changes
    sign there but the observable is unchanged. The even-parity weight
    (1+chi) and the independent weight 1 thus give the same sum. -/
theorem marginal {ι : Type} [Fintype ι] (e : Equiv.Perm ι) (chi f : ι → ℝ)
    (flip : ∀ i, chi (e i) = -chi i) (unchanged : ∀ i, f (e i) = f i) :
    ∑ i, (1 + chi i)*f i = ∑ i, f i := by
  have h := Equiv.sum_comp e (fun i => chi i * f i)
  simp only [flip, unchanged, neg_mul, sum_neg_distrib] at h
  simp only [add_mul, one_mul, sum_add_distrib]
  linarith

/-- An odd four-factor product is unchanged by the even ensemble and
    vanishes in the uniform ensemble whenever the character is balanced. -/
theorem contrast {ι : Type} [Fintype ι] (chi : ι → ℝ) (x : ℝ)
    (sq : ∀ i, chi i * chi i = 1) (balanced : ∑ i, chi i = 0) :
    (∑ i, (1 + chi i)*(chi i*x)) = ∑ _i : ι, x ∧ (∑ i, chi i*x) = 0 := by
  have zero : ∑ i, chi i*x = 0 := by rw [← sum_mul, balanced, zero_mul]
  refine ⟨?_, zero⟩
  simp only [add_mul, one_mul, ← mul_assoc, sq, sum_add_distrib, zero, zero_add]

#print axioms marginal
#print axioms contrast
end RelativeRead
