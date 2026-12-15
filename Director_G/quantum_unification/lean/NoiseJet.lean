import Mathlib.Algebra.MvPolynomial.CommRing
import Mathlib.Algebra.Polynomial.Div
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Ring

/- Finite algebra for the inverse stress problem. A coefficient and one
neighbor decide two unknown coefficients of multiaffine polynomials.
The analytic duplication limit and the determinant representation of
the connected Wick contractions are separate inputs to this lemma. -/
namespace NoiseJet
open MvPolynomial
noncomputable section
variable {ι : Type}
abbrev R (ι : Type) := MvPolynomial ι ℝ

def flat (e : ι →₀ ℕ) (x : R ι) : Prop :=
  ∀ a ≤ e, coeff a x = 0

variable {d e : ι →₀ ℕ} {x y : R ι}

theorem flat.add (a : flat e x) (b : flat e y) : flat e (x+y) := by
  intro u hu
  rw [coeff_add,a u hu,b u hu,zero_add]

theorem flat.mul (a : flat e x) (y : R ι) : flat e (x*y) := by
  classical
  intro u hu
  rw [coeff_mul]
  apply Finset.sum_eq_zero
  intro v hv
  have h : v.1 + v.2 = u := Finset.mem_antidiagonal.mp hv
  have hl : v.1 ≤ u := by rw [← h]; exact le_self_add
  rw [a v.1 (hl.trans hu),zero_mul]

/-- All Taylor truncations of N log(1+p)+q/(1+p) of degree at least
two in p,q have this form. U and V contain the remaining terms. -/
def gen (n : ℝ) (U V : Polynomial (R ι)) (p q : R ι) :=
  C n*p + q - p*q + p^2 * (U.eval p + q * V.eval p)

variable {p q P Q : R ι} {a b n : ℝ} {U V : Polynomial (R ι)}

theorem remainder (hp : flat e p) (hP : flat e P)
    (h : P-p = monomial d 1 * C a) (k : Q-q = monomial d 1 * C b) :
    ∃ r : R ι, flat e r ∧
    gen n U V P Q - gen n U V p q =
       monomial d 1 * (C (n*a+b) - C a*q + r) := by
  obtain ⟨u,hu⟩ := Polynomial.sub_dvd_eval_sub P p U
  obtain ⟨v,hv⟩ := Polynomial.sub_dvd_eval_sub P p V
  let m : R ι := monomial d 1
  let A := U.eval P + Q * V.eval P
  let w : R ι := C a*u + C b * V.eval P + q*C a*v
  have hw : A - (U.eval p + q * V.eval p) = m*w := by
    change P-p=m*C a at h
    change Q-q=m*C b at k
    unfold A w
    rw [h] at hu hv
    rw [show U.eval P = m*C a*u + U.eval p from sub_eq_iff_eq_add.mp hu,
        show Q = m*C b+q from sub_eq_iff_eq_add.mp k,
        show V.eval P = m*C a*v+V.eval p from sub_eq_iff_eq_add.mp hv]
    ring
  refine ⟨P*(-C b) + (P+p)*(C a*A) + p*(p*w),
    ((hP.mul _).add ((hP.add hp).mul _)).add (hp.mul _), ?_⟩
  change P-p=m*C a at h
  change Q-q=m*C b at k
  unfold gen
  change C n*P + Q - P*Q + P^2 * A - _ =
      m * (C (n*a+b) - C a*q + (P*(-C b) + (P+p)*(C a*A) + p*(p*w)))
  rw [show U.eval p + q * V.eval p = A-m*w by rw [← hw,sub_sub_cancel],
      show P = m*C a+p from sub_eq_iff_eq_add.mp h,
      show Q = m*C b+q from sub_eq_iff_eq_add.mp k,
      map_add, map_mul]
  ring

theorem step (hp : flat e p) (hP : flat e P)
    (h : P-p = monomial d 1 * C a) (k : Q-q = monomial d 1 * C b)
    (hq : coeff 0 q = 0)
    (first : coeff d (gen n U V P Q) = coeff d (gen n U V p q))
    (twice : coeff (d+e) (gen n U V P Q) = coeff (d+e) (gen n U V p q)) :
    n*a+b = 0 ∧ a*coeff e q = 0 := by
  classical
  obtain ⟨r,hr,eq⟩ := remainder (n:=n) (U:=U) (V:=V) hp hP h k
  have H (i : ι →₀ ℕ) (hi : i ≤ e)
      (test : coeff (d+i) (gen n U V P Q) = coeff (d+i) (gen n U V p q)) :
      coeff i (C (n*a+b)) - a*coeff i q = 0 := by
    have hh := congrArg (coeff (d+i)) eq
    rwa [coeff_sub,test,sub_self,coeff_monomial_mul,one_mul,coeff_add,hr i hi,
        add_zero,coeff_sub,coeff_C_mul,eq_comm] at hh
  have g := H 0 (zero_le _) (by simpa using first)
  have f := H e le_rfl twice
  rw [coeff_zero_C,hq,mul_zero,sub_zero] at g
  rw [g,map_zero,coeff_zero,zero_sub,neg_eq_zero] at f
  exact ⟨g,f⟩

theorem unique (hn : n ≠ 0) (hp : flat e p) (hP : flat e P)
    (h : P-p = monomial d 1 * C a) (k : Q-q = monomial d 1 * C b)
    (hq : coeff 0 q = 0)
    (nondeg : coeff e q ≠ 0 ∨ b=0)
    (first : coeff d (gen n U V P Q) = coeff d (gen n U V p q))
    (twice : coeff (d+e) (gen n U V P Q) = coeff (d+e) (gen n U V p q)) :
    P=p ∧ Q=q := by
  obtain ⟨ha,hb⟩ := step hp hP h k hq first twice
  have a0 : a=0 := by
    rcases nondeg with hd | hd
    · exact (mul_eq_zero.mp hb).resolve_right hd
    · rw [hd,add_zero] at ha
      exact (mul_eq_zero.mp ha).resolve_left hn
  rw [a0,mul_zero,zero_add] at ha
  rw [a0,map_zero,mul_zero] at h
  rw [ha,map_zero,mul_zero] at k
  exact ⟨sub_eq_zero.mp h,sub_eq_zero.mp k⟩

#print axioms flat.add
#print axioms flat.mul
#print axioms remainder
#print axioms step
#print axioms unique
end
end NoiseJet
