import Mathlib.Data.Real.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring
import Mathlib.Analysis.Calculus.Deriv.MeanValue
import Mathlib.Analysis.Calculus.Deriv.Mul

namespace CrossContinuity

open Set

/- No differentiability at zero. The coefficient of a simple pole in a
   continuous scalar solution vanishes, by the mean value theorem. -/
theorem pole {L : ℝ} (hL : 0 < L) (x z : ℝ → ℝ)
    (cx : ContinuousOn x (Icc 0 L)) (cz : ContinuousOn z (Icc 0 L))
    (ode : ∀ s ∈ Ioo (0 : ℝ) L, HasDerivAt x (z s/s) s) : z 0 = 0 := by
  by_contra h
  let e := |z 0| / 2
  have he : 0 < e := half_pos (abs_pos.mpr h)
  have ho : (0 : ℝ) ∈ Icc (0 : ℝ) L := ⟨le_rfl,hL.le⟩
  obtain ⟨dx,dxp,dxh⟩ := Metric.continuousWithinAt_iff.mp (cx 0 ho) e he
  obtain ⟨dz,dzp,dzh⟩ := Metric.continuousWithinAt_iff.mp (cz 0 ho) e he
  let b := min L (min dx dz)
  have bp : 0 < b := lt_min hL (lt_min dxp dzp)
  have bl : b ≤ L := min_le_left _ _
  have bx : b ≤ dx := (min_le_right _ _).trans (min_le_left _ _)
  have bz : b ≤ dz := (min_le_right _ _).trans (min_le_right _ _)
  let t := b/2
  have ht : 0 < t := half_pos bp
  have tb : t < b := half_lt_self bp
  have tl : t < L := lt_of_lt_of_le tb bl
  have hc := cx.mono (Icc_subset_Icc le_rfl tl.le)
  have hd : ∀ s ∈ Ioo (0 : ℝ) t, HasDerivAt x (z s/s) s :=
    fun s hs => ode s ⟨hs.1, hs.2.trans tl⟩
  obtain ⟨s,hs,hder⟩ := exists_hasDerivAt_eq_slope x (fun r => z r/r) ht hc hd
  have small := @dxh t ⟨ht.le,tl.le⟩ (by simpa [Real.dist_eq, abs_of_pos ht] using tb.trans_le bx)
  have close := @dzh s ⟨hs.1.le, (hs.2.trans tl).le⟩
    (by simpa [Real.dist_eq, abs_of_pos hs.1] using (hs.2.trans tb).trans_le bz)
  rw [Real.dist_eq] at small close
  rw [sub_zero,div_eq_div_iff hs.1.ne' ht.ne'] at hder
  have eq := congrArg abs hder
  rw [abs_mul,abs_mul,abs_of_pos ht,abs_of_pos hs.1] at eq
  have tiny := mul_lt_mul_of_pos_right small hs.1
  have v : |z s| < e := by
    apply lt_of_mul_lt_mul_right _ ht.le
    exact lt_of_eq_of_lt eq (tiny.trans (mul_lt_mul_of_pos_left hs.2 he))
  have r := abs_sub_abs_le_abs_sub (z 0) (z s)
  rw [abs_sub_comm] at r
  unfold e at close v
  linarith

/- For two continuous solutions, the determinant vanishes at the
   ordinary end. No power-series assumption on either solution. -/
theorem oneLine {L : ℝ} (hL : 0 < L) (a b x p y q : ℝ → ℝ)
    (ca : ContinuousOn a (Icc 0 L)) (na : a 0 ≠ 0)
    (cx : ContinuousOn x (Icc 0 L)) (cp : ContinuousOn p (Icc 0 L))
    (cy : ContinuousOn y (Icc 0 L)) (cq : ContinuousOn q (Icc 0 L))
    (dx : ∀ t ∈ Ioo (0 : ℝ) L, HasDerivAt x (-(a t)*p t/t) t)
    (dp : ∀ t ∈ Ioo (0 : ℝ) L, HasDerivAt p (b t*x t) t)
    (dy : ∀ t ∈ Ioo (0 : ℝ) L, HasDerivAt y (-(a t)*q t/t) t)
    (dq : ∀ t ∈ Ioo (0 : ℝ) L, HasDerivAt q (b t*y t) t) :
    x L*q L - p L*y L = 0 := by
  have po := pole hL x (fun t => -a t*p t) cx (ca.neg.mul cp) dx
  have qo := pole hL y (fun t => -a t*q t) cy (ca.neg.mul cq) dy
  have pz : p 0 = 0 := (mul_eq_zero.mp po).resolve_left (neg_ne_zero.mpr na)
  have qz : q 0 = 0 := (mul_eq_zero.mp qo).resolve_left (neg_ne_zero.mpr na)
  let f : ℝ → ℝ := fun t => x t * q t - p t * y t
  have cf : ContinuousOn f (Icc 0 L) := (cx.mul cq).sub (cp.mul cy)
  have df : ∀ t ∈ Ioo (0 : ℝ) L, HasDerivAt f 0 t := by
    intro t ht
    have r := ((dx t ht).mul (dq t ht)).sub ((dp t ht).mul (dy t ht))
    convert r using 1
    ring
  obtain ⟨t,_,h⟩ := exists_hasDerivAt_eq_slope f (fun _ => 0) hL cf df
  simp only [f,pz,qz,mul_zero,zero_mul,sub_zero] at h
  exact (div_eq_zero_iff.mp h.symm).resolve_right hL.ne'

#print axioms pole
#print axioms oneLine
end CrossContinuity
