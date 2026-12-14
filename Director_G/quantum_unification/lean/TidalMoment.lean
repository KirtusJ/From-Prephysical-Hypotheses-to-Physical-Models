import Mathlib.MeasureTheory.Integral.IntervalIntegral.IntegrationByParts
import Mathlib.Analysis.Calculus.Deriv.Pow
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum

/- Time pairing for the fourth solid harmonic. Here g 0 is f',
   the normalized derivative of the step. -/
namespace TidalMoment
open MeasureTheory intervalIntegral

theorem shifted (g : ℕ → ℝ → ℝ) (a b s : ℝ)
    (d : ∀ k x, HasDerivAt (g k) (g (k+1) x) x)
    (za : ∀ k, g k a = 0) (zb : ∀ k, g k b = 0)
    (n : ℕ) :
    (∫ t in a..b, (t-s)^n * g n t) =
    (-1:ℝ)^n * n.factorial * (∫ t in a..b, g 0 t) := by
  induction n with
  | zero => simp
  | succ n ih =>
    have hd (x : ℝ) : HasDerivAt (fun t => (t-s)^(n+1))
        (((n:ℝ)+1)*(x-s)^n) x := by
      simpa using ((hasDerivAt_id' x).sub_const s).pow (n+1)
    have hc : Continuous (fun t : ℝ => ((n:ℝ)+1)*(t-s)^n) :=
      continuous_const.mul ((continuous_id'.sub continuous_const).pow n)
    have hg : Continuous (g (n+1)) := continuous_iff_continuousAt.mpr
      (fun x => (d (n+1) x).continuousAt)
    rw [integral_mul_deriv_eq_deriv_mul
        (u' := fun t => ((n:ℝ)+1)*(t-s)^n) (v := g n)
        (fun x _ => hd x) (fun x _ => d n x)
        (hc.intervalIntegrable a b) (hg.intervalIntegrable a b)]
    simp only [za,zb,mul_zero,sub_zero,zero_sub,mul_assoc,intervalIntegral.integral_const_mul]
    rw [ih,Nat.factorial_succ,pow_succ]
    push_cast
    ring

theorem plateau (g : ℕ → ℝ → ℝ) (a b s : ℝ)
    (d : ∀ k x, HasDerivAt (g k) (g (k+1) x) x)
    (za : ∀ k, g k a = 0) (zb : ∀ k, g k b = 0)
    (unitArea : (∫ t in a..b, g 0 t) = 1) :
    -256/315 * (∫ t in a..b, (t-s)^8 * g 8 t) = -32768 := by
  rw [shifted g a b s d za zb,unitArea]
  norm_num [Nat.factorial]

#print axioms shifted
#print axioms plateau
end TidalMoment
