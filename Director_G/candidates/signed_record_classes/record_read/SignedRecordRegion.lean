import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Fintype.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/- G6 candidate ontology — givens and stipulations: normalized finite real
   ensembles of three signed classes, and the four-vertex converse. -/
namespace SignedRecordRegion

def sign (s : Bool) : ℤ := if s then -1 else 1

def pair {α : Type*} [DecidableEq α] (a b : α) (s t : Bool) : ℤ :=
  if a = b then sign s * sign t else 0

def Faces (x y z : ℝ) : Prop :=
  0 ≤ 1+x+y+z ∧ 0 ≤ 1+x-y-z ∧ 0 ≤ 1-x+y-z ∧ 0 ≤ 1-x-y+z

def FourVertexLaw (x y z : ℝ) : Prop :=
  ∃ a b c d : ℝ, 0 ≤ a ∧ 0 ≤ b ∧ 0 ≤ c ∧ 0 ≤ d ∧
    a+b+c+d=1 ∧ x=a+b-c-d ∧ y=a-b+c-d ∧ z=a-b-c+d

theorem region (x y z : ℝ) : FourVertexLaw x y z ↔ Faces x y z := by
  constructor
  · rintro ⟨a,b,c,d,ha,hb,hc,hd,h1,hx,hy,hz⟩
    unfold Faces
    exact ⟨by linarith, by linarith, by linarith, by linarith⟩
  · rintro ⟨h1,h2,h3,h4⟩
    refine ⟨(1+x+y+z)/4,(1+x-y-z)/4,(1-x+y-z)/4,(1-x-y+z)/4,?_⟩
    exact ⟨by linarith, by linarith, by linarith, by linarith,
           by ring, by ring, by ring, by ring⟩

theorem atom {α : Type*} [DecidableEq α] (a b c : α) (s t u : Bool) :
    Faces (pair b c t u) (pair c a u s) (pair a b s t) := by
  by_cases hab : a = b <;> by_cases hbc : b = c <;> by_cases hca : c = a <;>
    cases s <;> cases t <;> cases u <;> simp_all [Faces, pair, sign, eq_comm] <;> norm_num

theorem average_face {ι : Type*} [Fintype ι] (p x y z : ι → ℝ) (s t u : ℝ)
    (hp : ∀ i, 0 ≤ p i) (total : ∑ i, p i = 1)
    (face : ∀ i, 0 ≤ 1+s*x i+t*y i+u*z i) :
    0 ≤ 1+s*(∑ i, p i*x i)+t*(∑ i, p i*y i)+u*(∑ i, p i*z i) := by
  have h : 0 ≤ ∑ i, p i*(1+s*x i+t*y i+u*z i) :=
    Finset.sum_nonneg fun i _ => mul_nonneg (hp i) (face i)
  have eqn : (∑ i, p i*(1+s*x i+t*y i+u*z i)) =
      ∑ i, (p i+s*(p i*x i)+t*(p i*y i)+u*(p i*z i)) :=
    Finset.sum_congr rfl fun i _ => by ring
  rw [eqn] at h
  simpa only [Finset.sum_add_distrib, ← Finset.mul_sum, total] using h

theorem any_mixture {ι : Type*} [Fintype ι] (p x y z : ι → ℝ)
    (hp : ∀ i, 0 ≤ p i) (total : ∑ i, p i = 1) (h : ∀ i, Faces (x i) (y i) (z i)) :
    FourVertexLaw (∑ i, p i*x i) (∑ i, p i*y i) (∑ i, p i*z i) := by
  apply (region _ _ _).mpr
  unfold Faces
  refine ⟨?_,?_,?_,?_⟩
  · simpa using average_face p x y z 1 1 1 hp total (fun i => by simpa using (h i).1)
  · simpa [sub_eq_add_neg] using average_face p x y z 1 (-1) (-1) hp total
      (fun i => by simpa [sub_eq_add_neg] using (h i).2.1)
  · simpa [sub_eq_add_neg] using average_face p x y z (-1) 1 (-1) hp total
      (fun i => by simpa [sub_eq_add_neg] using (h i).2.2.1)
  · simpa [sub_eq_add_neg] using average_face p x y z (-1) (-1) 1 hp total
      (fun i => by simpa [sub_eq_add_neg] using (h i).2.2.2)

#print axioms region
#print axioms atom
#print axioms any_mixture
end SignedRecordRegion
