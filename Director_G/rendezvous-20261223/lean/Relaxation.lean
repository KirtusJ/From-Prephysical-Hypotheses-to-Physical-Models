import Mathlib.Analysis.Calculus.LocalExtr.Rolle
import Mathlib.Analysis.Calculus.MeanValue
import Mathlib.Analysis.SpecialFunctions.ExpDeriv
import Mathlib.Tactic.Ring

/- The continuous zero count. A chain of length n successively removes n
   real first-order factors. No distinctness of the factors is assumed. -/
namespace Relaxation

inductive Chain : ℕ → (ℝ → ℝ) → Prop where
  | nil {f} (h : ∀ t, f t = 0) : Chain 0 f
  | step {n : ℕ} {f g : ℝ → ℝ} (r : ℝ)
      (h : ∀ t, HasDerivAt f (g t + r * f t) t)
      (tail : Chain n g) : Chain (n+1) f

theorem rigid {n : ℕ} {f : ℝ → ℝ} (h : Chain n f)
    (x : Fin n → ℝ) (hm : StrictMono x) (hz : ∀ i, f (x i) = 0) :
    ∀ t, f t = 0 := by
  induction h with
  | nil h => exact h
  | @step n f g r h _ ih =>
    let w : ℝ → ℝ := fun t => Real.exp (-r*t)
    let F : ℝ → ℝ := fun t => w t * f t
    have hw (t : ℝ) : w t ≠ 0 := Real.exp_ne_zero _
    have hd (t : ℝ) : HasDerivAt F (w t * g t) t := by
      have he := (((hasDerivAt_id' t).const_mul (-r)).exp).mul (h t)
      convert he using 1
      unfold w
      ring
    have hc : Continuous F := continuous_iff_continuousAt.mpr fun t => (hd t).continuousAt
    have hf (i) : F (x i) = 0 := by simp [F, hz]
    have br (i : Fin n) : ∃ y, (x i.castSucc < y ∧ y < x i.succ) ∧ g y = 0 := by
      obtain ⟨y, hy, hzero⟩ := exists_hasDerivAt_eq_zero
        (f' := fun t => w t * g t) (hm (Fin.castSucc_lt_succ i))
        hc.continuousOn ((hf _).trans (hf _).symm) (fun z _ => hd z)
      exact ⟨y, hy, (mul_eq_zero.mp hzero).resolve_left (hw y)⟩
    choose y hy hzero using br
    have hmy : StrictMono y := by
      intro i j hij
      have hj : i.succ ≤ j.castSucc := hij
      exact ((hy i).2.trans_le (hm.monotone hj)).trans (hy j).1
    have hg := ih y hmy hzero
    have hconst := is_const_of_deriv_eq_zero (f := F)
      (fun t => (hd t).differentiableAt)
      (fun t => by rw [(hd t).deriv, hg t, mul_zero])
    intro t
    exact (mul_eq_zero.mp ((hconst t (x 0)).trans (hf 0))).resolve_left (hw t)

#print axioms rigid
end Relaxation
