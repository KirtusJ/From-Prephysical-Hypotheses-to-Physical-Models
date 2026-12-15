import Mathlib.Topology.Order.IntermediateValue
import Mathlib.Topology.Instances.Real.Lemmas
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/- In the angular scan, a is the ordered classical pairing, c is
the derivative covariance and n is the number of species. The data
contain noise, not the individual functions c and a. The estimates
only use one uniform error bound for the smooth part. -/
namespace NoisePole
open Set
noncomputable section
def noise (n c a : ℝ) := 2*n*c^2+4*c*a
variable {n A e c a c₀ a₀ : ℝ}

theorem complete : n*noise n c a + 2*a^2 = 2*(n*c+a)^2 := by
  unfold noise
  ring

theorem forced (h : n*c₀+a₀ = 0) : n*noise n c₀ a₀ = -2*a₀^2 := by
  have f := complete (n:=n) (a:=a₀) (c:=c₀)
  rw [h] at f
  linarith

/-- A minimizer (c,a) is compared with a single crossing of n*c+a.
No assumption of a unique minimizer or monotonicity. -/
theorem bracket (hA : 0 ≤ A) (ha : |a-A| ≤ e) (hb : |a₀-A| ≤ e)
    (h : n*c₀+a₀ = 0) (hm : n*noise n c a ≤ n*noise n c₀ a₀) :
    |n*noise n c a + 2*A^2| ≤ 4*A*e+2*e^2 := by
  obtain ⟨hl,hu⟩ := abs_le.mp ha
  have ba : 0 ≤ (A+e-a)*(A+e+a) :=
    mul_nonneg (by linarith) (by linarith)
  rw [forced h] at hm
  have l := (abs_le.mp hb).1
  have bb := mul_le_mul_of_nonneg_left l hA
  apply abs_le.mpr
  constructor
  · nlinarith [complete (n:=n) (c:=c) (a:=a), sq_nonneg (n*c+a)]
  · nlinarith [sq_nonneg (a₀-A),sq_nonneg e]

/-- Select the first zero of the measured function starting at a
positive covariance. The other algebraic root is harmless even if A=0. -/
theorem first (C B : ℝ → ℝ) (s : ℝ) (hs : 0 ≤ s) (hn : 0 < n)
    (hA : 0 ≤ A) (hb : |B s-A| ≤ e)
    (hc : ContinuousOn C (Icc 0 s)) (hp : 0 < C 0)
    (hz : noise n (C s) (B s) = 0)
    (earlier : ∀ t ∈ Ico 0 s, noise n (C t) (B t) ≠ 0) :
    |n*C s| ≤ 2*e := by
  have hcs : 0 ≤ C s := by
    by_contra! neg
    obtain ⟨t,ht,hz'⟩ := intermediate_value_Icc' hs hc
      (show (0:ℝ) ∈ Icc (C s) (C 0) from ⟨neg.le,hp.le⟩)
    have hne : t ≠ s := fun he => neg.ne (he ▸ hz')
    exact earlier t ⟨ht.1,lt_of_le_of_ne ht.2 hne⟩ (by simp [noise,hz'])
  rw [abs_of_nonneg (mul_nonneg hn.le hcs)]
  have he := (abs_nonneg _).trans hb
  have eq : C s * (n*C s + 2*B s) = 0 := by
    unfold noise at hz
    linarith
  rcases mul_eq_zero.mp eq with z|z
  · rw [z,mul_zero]
    linarith
  · linarith [(abs_le.mp hb).1]

#print axioms complete
#print axioms forced
#print axioms bracket
#print axioms first
end
end NoisePole
