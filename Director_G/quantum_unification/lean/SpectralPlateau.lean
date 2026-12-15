import Mathlib.Data.Real.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring
import Mathlib.MeasureTheory.Integral.IntervalIntegral.FundThmCalculus
import Mathlib.Analysis.Calculus.Deriv.Pow

namespace SpectralPlateau

open intervalIntegral MeasureTheory
noncomputable section

/- Adjacent polynomials have sum H and difference D.  After division
   by u, the two changes in the positivity certificate are derivatives.
   n is the upper index, R = H/(2(1-u)) by polynomial division. -/
def even (n H : ℝ) := H^2/(2*n)
def odd (n H D : ℝ) := (H^2-H*D)/(4*n)
def de (n H h : ℝ) := H*h/n
def dq (n H D h d : ℝ) := (2*H*h-h*D-H*d)/(4*n)

theorem certificates {u H D h d R n : ℝ}
    (hn : 0 < n) (hs : u*h = n*D) (hd : d = -2*n*R) (hr : H = 2*(1-u)*R) :
    u * de n H h = ((H+D)/2)^2 - ((H-D)/2)^2 ∧
    u * dq n H D h d = (1-u)*R^2 - ((H-D)/2)^2 := by
  unfold de dq
  constructor
  · field_simp
    linarith [congrArg (fun v => v*H) hs]
  · subst d
    field_simp
    have eq : H*R = 2*(1-u)*R^2 := by rw [hr]; ring
    linarith [congrArg (fun v => v*H) hs, congrArg (fun v => v*D) hs,
      congrArg (fun v => v*H*n) hr, congrArg (fun v => v*n) eq]

theorem derivative {x : ℝ} {H D : ℝ → ℝ} {h d : ℝ}
    (a : HasDerivAt H h x) (b : HasDerivAt D d x) (n : ℝ) :
    HasDerivAt (fun u => even n (H u)) (de n (H x) h) x ∧
    HasDerivAt (fun u => odd n (H u) (D u)) (dq n (H x) (D x) h d) x := by
  unfold even odd de dq
  constructor
  · convert ((a.pow 2).div_const (2*n)) using 1
    push_cast
    ring
  · convert (((a.pow 2).sub (a.mul b)).div_const (4*n)) using 1
    push_cast
    ring

theorem integrals {H D h d : ℝ → ℝ} {n : ℝ} (a : ∀ u, HasDerivAt H (h u) u)
    (b : ∀ u, HasDerivAt D (d u) u) (h0 : H 0 = 2) (h1 : H 1 = 0)
    (d0 : D 0 = 0)
    (he : IntervalIntegrable (fun u => de n (H u) (h u)) volume 0 1)
    (hq : IntervalIntegrable (fun u => dq n (H u) (D u) (h u) (d u)) volume 0 1) :
    (∫ u in (0:ℝ)..1, de n (H u) (h u)) = -2/n ∧
    (∫ u in (0:ℝ)..1, dq n (H u) (D u) (h u) (d u)) = -1/n := by
  constructor
  · rw [integral_eq_sub_of_hasDerivAt (fun u _ => (derivative (a u) (b u) n).1) he]
    unfold even
    rw [h0,h1]
    ring
  · rw [integral_eq_sub_of_hasDerivAt (fun u _ => (derivative (a u) (b u) n).2) hq]
    unfold odd
    rw [h0,h1,d0]
    ring

def harmonic : ℕ → ℝ
  | 0 => 0
  | k+1 => harmonic k + 1 / ((k:ℝ)+1)

theorem evenBudget {k : ℕ} {v : ℕ → ℝ} (step : ∀ i < k,
    v (i+1) - v i = -2/((i:ℝ)+1)) : v k = v 0 - 2 * harmonic k := by
  induction k with
  | zero => simp [harmonic]
  | succ n ih =>
    rw [harmonic]
    have h := ih (fun i hi => step i (Nat.lt_succ_of_lt hi))
    have g := step n (Nat.lt_succ_self _)
    rw [neg_div] at g
    rw [show (2:ℝ)/((n:ℝ)+1) = 2*(1/((n:ℝ)+1)) by ring] at g
    linarith

theorem both {k : ℕ} {v : ℕ → ℝ} {w : ℝ}
    (step : ∀ i < k, v (i+1) - v i = -2/((i:ℝ)+1))
    (extra : w - v k = -1/((k:ℝ)+1)) (hv : 0 ≤ v k) (hw : 0 ≤ w) :
    2*harmonic k ≤ v 0 ∧ harmonic k + harmonic (k+1) ≤ v 0 := by
  rw [harmonic]
  rw [neg_div] at extra
  have h := evenBudget step
  constructor <;> linarith
end

#print axioms certificates
#print axioms derivative
#print axioms integrals
#print axioms evenBudget
#print axioms both
end SpectralPlateau
