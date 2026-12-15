import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith

/- Projection of point targets away from finitely many forbidden directions.
The maps from tests to jets and their surjectivity are analytic inputs.
Assume the total diagonal charge for the listed orthonormal targets.
It is bounded by the rank of each forbidden-space projection. -/
namespace WindowProjection
open Finset
variable {ι J : Type*}

noncomputable def loss (s : Finset ι) (P : ι → ι → ℝ) (i : ι) : ℝ :=
  ∑ a ∈ s, (P a i)^2

theorem debit (s : Finset ι) (P : ι → ι → ℝ) (i : ι)
    (symm : ∀ a ∈ s, P a i = P i a)
    (idem : ∑ a ∈ s, P i a * P a i = P i i) :
    loss s P i = P i i := by
  unfold loss
  refine Eq.trans ?_ idem
  exact sum_congr rfl fun a h => by rw [sq,← symm a h]

theorem twoProjections (t : Finset J) (c d : J → ℝ) {M ε : ℝ}
    (first : ∑ j ∈ t, c j ≤ M) (second : ∑ j ∈ t, d j ≤ M)
    (size : 2*M < t.card * ε) : ∃ j ∈ t, c j+d j < ε := by
  by_contra! bad
  have h : ∑ _j ∈ t, ε ≤ ∑ j ∈ t, c j + ∑ j ∈ t, d j := by
    rw [← sum_add_distrib]
    exact sum_le_sum fun j hj => bad j hj
  rw [sum_const,nsmul_eq_mul] at h
  linarith

theorem nearby (s : Finset ι) (P : ι → ι → ℝ) (i a : ι) (ha : a ∈ s) :
    (P a i)^2 ≤ loss s P i := by
  exact single_le_sum (f:=fun x => (P x i)^2) (fun _ _ => sq_nonneg _) ha

theorem orient (a b c d : ℝ) (ha : a^2 ≤ 1/64) (hb : b^2 ≤ 1/64)
    (hc : c^2 ≤ 1/64) (hd : d^2 ≤ 1/64) :
    1/2 < (1-a)*(1-d) - b*c := by
  have A : a ≤ 1/8 := by nlinarith [sq_nonneg (a-1/8)]
  have D : d ≤ 1/8 := by nlinarith [sq_nonneg (d-1/8)]
  nlinarith [sq_nonneg (b-c),mul_nonneg (sub_nonneg.mpr A) (sub_nonneg.mpr D)]

/-- Both images remain transverse at the same index after projection. -/
theorem commonTarget (s : Finset ι) (t : Finset J) (x y : J → ι)
    (P Q : ι → ι → ℝ) {M : ℝ}
    (hx : ∀ j ∈ t, x j ∈ s) (hy : ∀ j ∈ t, y j ∈ s)
    (p : ∑ j ∈ t, loss s P (x j) ≤ M)
    (q : ∑ j ∈ t, loss s Q (y j) ≤ M)
    (size : 128*M < t.card) :
    ∃ j ∈ t, 1/2 < (1-P (x j) (x j))*(1-Q (y j) (y j))
        - P (y j) (x j)*Q (x j) (y j) := by
  obtain ⟨j,hj,v⟩ := twoProjections t (fun j => loss s P (x j))
      (fun j => loss s Q (y j)) p q (ε:=1/64) (by linarith)
  have np : 0 ≤ loss s P (x j) := sum_nonneg fun _ _ => sq_nonneg _
  have nq : 0 ≤ loss s Q (y j) := sum_nonneg fun _ _ => sq_nonneg _
  have a : loss s P (x j) ≤ 1/64 := by linarith
  have b : loss s Q (y j) ≤ 1/64 := by linarith
  refine ⟨j,hj,orient _ _ _ _ ?_ ?_ ?_ ?_⟩
  · exact (nearby s P _ _ (hx j hj)).trans a
  · exact (nearby s P _ _ (hy j hj)).trans a
  · exact (nearby s Q _ _ (hx j hj)).trans b
  · exact (nearby s Q _ _ (hy j hj)).trans b

/-- Impose the constraints on a fixed bounded lift, before projection. -/
theorem safeLift {X Y : Type*} (T : X → Y) (R : Y → X)
    (admitTest : X → Prop) (cost : X → ℝ) (radius : Y → ℝ) (B : ℝ)
    (right : ∀ v, T (R v) = v) (bound : ∀ v, cost (R v) ≤ B * radius v)
    (v : Y) (inRestricted : (admitTest ∘ R) v) :
    ∃ x, T x = v ∧ admitTest x ∧ cost x ≤ B * radius v :=
  ⟨R v,right v,inRestricted,bound v⟩

/-- Range alone gives no uniform control. Restrict the coordinate
projection to the graph y=(B+1)x. Its image is still the full line. -/
theorem unstable (B : ℝ) (p : 0 < B) :
    (∀ x : ℝ, ∃ y : ℝ, y = (B+1)*x) ∧
    (∀ x y : ℝ, x = 1 → y = (B+1)*x → B^2 < x^2 + y^2) := by
  refine ⟨fun x => ⟨_,rfl⟩,?_⟩
  intro x y hx hy
  rw [hy,hx]
  nlinarith

#print axioms debit
#print axioms twoProjections
#print axioms nearby
#print axioms orient
#print axioms commonTarget
#print axioms safeLift
#print axioms unstable
end WindowProjection
