import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity

open scoped BigOperators
namespace RampBounds

-- y = 1/(b+t), a = the strength-weighted mean of y. H(y) = 1/b.
noncomputable def H (t y : ℝ) := y/(1-t*y)
theorem transform (b t : ℝ) (hb : 0<b) (ht : 0<t) :
    H t (1/(b+t))=1/b := by
  have h : b+t≠0 := by positivity
  have hd : 1-t*(1/(b+t)) ≠ 0 := by
    intro e
    field_simp [h] at e
    linarith
  unfold H; field_simp [hd,h,ne_of_gt hb]
theorem tangent (t y a : ℝ) (hy : 1-t*y ≠ 0) (ha : 1-t*a ≠ 0) :
    H t y-H t a-(y-a)/(1-t*a)^2 =
      t*(y-a)^2/((1-t*y)*(1-t*a)^2) := by
  unfold H; field_simp [hy,ha]; ring
theorem chord (g t y : ℝ) (hg : g≠0) (hy : 1-t*y ≠ 0) :
    (1+t/g)*y - H t y = t*y*(1-(g+t)*y)/(g*(1-t*y)) := by
  unfold H; field_simp [hg,hy]; ring

-- The finite theorem uses normalized weights w_i=f_i/S and a=A/S.
theorem finite_bounds {n : ℕ} (w y : Fin n → ℝ) (g t a : ℝ)
    (hg : 0<g) (ht : 0<t) (hw : ∀ i, 0≤w i) (hy : ∀ i, 0≤y i)
    (gap : ∀ i, (g+t)*y i ≤ 1) (sw : ∑ i, w i = 1)
    (mean : ∑ i, w i * y i = a) (ha : 0<1-t*a) :
    H t a ≤ ∑ i, w i*H t (y i) ∧
      (∑ i, w i*H t (y i)) ≤ (1+t/g)*a := by
  have hd (i) : 0<1-t*y i := by
    by_cases hz : y i=0
    · simp [hz]
    · have hp := mul_pos hg (lt_of_le_of_ne (hy i) (Ne.symm hz))
      nlinarith [gap i]
  have low (i) : w i*(H t a + (y i-a)/(1-t*a)^2) ≤ w i*H t (y i) := by
    apply mul_le_mul_of_nonneg_left _ (hw i)
    have h := tangent t (y i) a (hd i).ne' ha.ne'
    have p : 0≤t*(y i-a)^2/((1-t*y i)*(1-t*a)^2) :=
      div_nonneg (mul_nonneg ht.le (sq_nonneg _)) (mul_nonneg (hd i).le (sq_nonneg _))
    linarith
  have hi (i) : w i*H t (y i) ≤ w i*((1+t/g)*y i) := by
    apply mul_le_mul_of_nonneg_left _ (hw i)
    have h := chord g t (y i) hg.ne' (hd i).ne'
    have p : 0≤t*y i*(1-(g+t)*y i)/(g*(1-t*y i)) :=
      div_nonneg (mul_nonneg (mul_nonneg ht.le (hy i)) (sub_nonneg.mpr (gap i))) (mul_nonneg hg.le (hd i).le)
    linarith
  have h1 := Finset.sum_le_sum (s:=Finset.univ) (fun i _ => low i)
  have h2 := Finset.sum_le_sum (s:=Finset.univ) (fun i _ => hi i)
  have e1 (i) : w i*(H t a + (y i-a)/(1-t*a)^2) =
      w i*H t a + (w i*y i - w i*a)/(1-t*a)^2 := by ring
  have e2 (i) : w i*((1+t/g)*y i) = (1+t/g)*(w i*y i) := by ring
  simp only [e1] at h1
  simp only [Finset.sum_add_distrib,div_eq_mul_inv,←Finset.sum_mul,Finset.sum_sub_distrib,
    ←Finset.sum_mul,sw,mean,one_mul,sub_self,zero_mul,add_zero] at h1
  simpa only [e2,←Finset.mul_sum,mean] using And.intro h1 h2

-- For two atoms at inverse shifted poles c=1/(g+t), z=1/(B+t),
-- choose p=(a-z)/(c-z) on c. Keep the measured a fixed as z tends to zero.
theorem two_atom_mean (a c z : ℝ) (hne : c≠z) :
    ((a-z)/(c-z))*c+(1-(a-z)/(c-z))*z=a := by
  field_simp [sub_ne_zero.mpr hne]; ring
theorem two_atom_chord_gap (t a c z : ℝ) (hcz : c≠z)
    (hc : 1-t*c≠0) (hz : 1-t*z≠0) :
    a/(1-t*c)-((a-z)/(c-z)*H t c+(1-(a-z)/(c-z))*H t z) =
    t*z*(c-a)/((1-t*c)*(1-t*z)) := by
  unfold H; field_simp [sub_ne_zero.mpr hcz,hc,hz]; ring
#print axioms finite_bounds
#print axioms two_atom_chord_gap
end RampBounds
