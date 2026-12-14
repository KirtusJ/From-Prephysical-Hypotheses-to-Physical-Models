import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity

/- A separable preparation may correlate all local trials.
   The interface is a bound on the product of Bell projectors
   for every subset. No factorization into iid null trials. -/
namespace PairedEvidence
open Finset
variable {ι : Type} [DecidableEq ι]

theorem tensor (s : Finset ι) (p : Finset ι → ℝ)
    (h : ∀ t ⊆ s, p t ≤ (1/2:ℝ)^t.card)
    {a b : ℝ} (ha : 0 ≤ a) (hb : 0 ≤ b) :
    ∑ t ∈ s.powerset, a^t.card * b^(s \ t).card * p t ≤ (a/2+b)^s.card := by
  have e := prod_add (fun _ : ι => a * (1/2:ℝ)) (fun _ => b) s
  simp only [prod_const,mul_pow] at e
  rw [show a/2+b = a * (1/2:ℝ) + b by ring, e]
  apply sum_le_sum
  intro t ht
  refine le_trans (mul_le_mul_of_nonneg_left (h t (mem_powerset.mp ht)) (by positivity)) ?_
  exact le_of_eq (by ring)

theorem wins (s : Finset ι) (p : Finset ι → ℝ)
    (h : ∀ t ⊆ s, p t ≤ (1/2:ℝ)^t.card) :
    ∑ t ∈ s.powerset, (2/3:ℝ)^t.card * (1/3:ℝ)^(s \ t).card * p t ≤ (2/3:ℝ)^s.card := by
  have e := tensor s p h (a:=2/3) (b:=1/3) (by norm_num) (by norm_num)
  norm_num at e
  exact e

theorem filter_product (s : Finset ι) (p : Finset ι → ℝ)
    (h : ∀ t ⊆ s, p t ≤ (1/2:ℝ)^t.card)
    {u v : ℝ} (hv : 0 ≤ v) (hu : v ≤ u) :
    ∑ t ∈ s.powerset, (u-v)^t.card * v^(s \ t).card * p t ≤ ((u+v)/2)^s.card := by
  have e := tensor s p h (sub_nonneg.mpr hu) hv
  rwa [show (u-v)/2+v=(u+v)/2 by ring] at e

theorem fidelity {u v r : ℝ} (hu : u^2=1+r) (hv : v^2=1-r) :
    ((u+v)/2)^2=(1+u*v)/2 ∧ (u*v)^2=1-r^2 := by
  constructor
  · linarith
  · rw [mul_pow,hu,hv]
    ring

theorem filter_corners {a b p c e : ℝ}
    (trace1 : a+2*p+b=1) (half : a+b+2*c=1)
    (corner : c^2 ≤ a*b) (middle : e^2 ≤ p^2) :
    c=p ∧ e^2 ≤ a*b ∧ c^2 ≤ p^2 := by
  have h : c=p := by linarith
  rw [h] at corner
  exact ⟨h,le_trans middle corner,by rw [h]⟩

theorem success (r : ℝ) :
    (1+2*((1+r)/2))/3=(2+r)/3 ∧
    (2+r)/3-(2/3+r/6)=r/6 := by constructor <;> ring

omit [DecidableEq ι] in
theorem mgf (s : Finset ι) (w : Finset ι → ℝ)
    (h : ∀ t ⊆ s, w t ≤ (2/3:ℝ)^t.card)
    {x : ℝ} (hx : 0 ≤ x) :
    ∑ t ∈ s.powerset, x^t.card * w t ≤ (1+2*x/3)^s.card := by
  have e := prod_one_add (f:= fun _ : ι => x*(2/3:ℝ)) s
  simp only [prod_const,mul_pow] at e
  rw [show 1+2*x/3=1+x*(2/3:ℝ) by ring,e]
  exact sum_le_sum fun t ht => mul_le_mul_of_nonneg_left (h t (mem_powerset.mp ht)) (by positivity)

#print axioms tensor
#print axioms wins
#print axioms filter_product
#print axioms fidelity
#print axioms filter_corners
#print axioms success
#print axioms mgf

end PairedEvidence
