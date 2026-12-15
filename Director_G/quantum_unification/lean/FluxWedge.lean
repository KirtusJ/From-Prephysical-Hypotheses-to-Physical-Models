import Mathlib.Data.Real.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring
import Mathlib.Algebra.BigOperators.Ring.Finset

namespace FluxWedge

/- Tensor numerator for two null covectors. The metric can be any
diagonal real bilinear form for the contraction identity. -/
open Finset
variable {ι : Type*} [Fintype ι]

noncomputable def ip (w k l : ι → ℝ) := ∑ i, w i*k i*l i
noncomputable def u (k l : ι → ℝ) (a b : ι) := k a*l b - k b*l a

omit [Fintype ι] in
theorem antisymmetric (k l : ι → ℝ) (a b : ι) : u k l b a = -u k l a b := by
  unfold u
  ring

omit [Fintype ι] in
theorem algebraic (k l : ι → ℝ) (a b c d : ι) :
    u k l a b*u k l c d + u k l b c*u k l a d + u k l c a*u k l b d = 0 := by
  unfold u
  ring

omit [Fintype ι] in
theorem bianchi (k l : ι → ℝ) (a b c : ι) :
    (k a+l a)*u k l b c+(k b+l b)*u k l c a+(k c+l c)*u k l a b = 0 := by
  unfold u
  ring

theorem general (w k l : ι → ℝ) (b d : ι) :
    ∑ i, w i * u k l i b * u k l i d =
      ip w k k * (l b*l d) + ip w l l * (k b*k d) -
        ip w k l * (k b*l d + l b*k d) := by
  unfold u ip
  simp only [sum_mul, ← sum_add_distrib, ← sum_sub_distrib]
  apply sum_congr rfl
  intro i _
  ring

theorem ricci (w k l : ι → ℝ) (b d : ι) (hk : ip w k k = 0)
    (hl : ip w l l = 0) (hp : ip w k l ≠ 0) :
    (∑ i, w i * u k l i b * u k l i d)/(2*ip w k l) =
      -(k b*l d + l b*k d)/2 := by
  rw [general, hk, hl]
  field_simp
  ring

theorem euclideanGram (k l : ι → ℝ) :
    ∑ b, ∑ i, u k l i b ^ 2 =
      2 * (ip (fun _ => 1) k k * ip (fun _ => 1) l l - ip (fun _ => 1) k l ^ 2) := by
  let w : ι → ℝ := fun _ => 1
  have term : ∀ b, (∑ i, u k l i b ^ 2) =
       ip w k k * (w b*l b*l b) + ip w l l * (w b*k b*k b) -
       (2*ip w k l) * (w b*k b*l b) := by
    intro b
    have g := general w k l b b
    simp only [w, one_mul] at g ⊢
    simp only [pow_two]
    rw [g]
    ring
  simp_rw [term]
  rw [sum_sub_distrib, sum_add_distrib, ← mul_sum, ← mul_sum, ← mul_sum]
  change ip w k k * ip w l l + ip w l l * ip w k k - 2*ip w k l * ip w k l =
    2*(ip w k k * ip w l l - ip w k l ^ 2)
  ring

theorem collinear_estimate (u v x : ℝ) :
    u^2*v^2 * (2*(1-x)+(1-x^2)) ≤ 4*u^2*v^2*(1-x) := by
  have h := sq_nonneg (u*v*(1-x))
  linarith only [h]

#print axioms antisymmetric
#print axioms algebraic
#print axioms bianchi
#print axioms general
#print axioms ricci
#print axioms euclideanGram
#print axioms collinear_estimate
end FluxWedge
