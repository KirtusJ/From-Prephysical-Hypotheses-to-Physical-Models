import Mathlib.Data.Int.Basic
import Mathlib.Data.Nat.Basic
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum

namespace WindingPair

def step (p : ℤ × ℤ) : ℤ × ℤ :=
  (3*p.1-4*p.2,4*p.1+3*p.2)
def mode (j : ℕ) : ℤ × ℤ :=
  step^[j] (1,0)

theorem length (j : ℕ) :
    (mode j).1^2 + (mode j).2^2 = (25:ℤ)^j := by
  induction j with
  | zero => norm_num [mode]
  | succ j h =>
    have e : mode (j+1) = step (mode j) := Function.iterate_succ_apply' _ _ _
    rw [e,pow_succ]
    unfold step
    simp only
    linear_combination 25*h

theorem residues (j : ℕ) :
    ∃ a b : ℤ, (mode (j+1)).1=5*a+3 ∧ (mode (j+1)).2=5*b+4 := by
  induction j with
  | zero => exact ⟨0,0,by decide,by decide⟩
  | succ j ih =>
    obtain ⟨a,b,e,f⟩ := ih
    have eq : mode (j+1+1) = step (mode (j+1)) := Function.iterate_succ_apply' _ _ _
    refine ⟨3*a-4*b-2,4*a+3*b+4,?_,?_⟩ <;> rw [eq] <;> simp [step,e,f] <;> ring

-- For a common multiplier d≠0 the lattice stays out of (5d)ℤ².
theorem distinguish (j : ℕ) (d : ℤ) (hd : d ≠ 0) :
    ¬ 5*d ∣ d*(mode (j+1)).1 := by
  obtain ⟨a,b,e,_⟩ := residues j
  rw [e]
  rintro ⟨t,ht⟩
  have g : (3:ℤ) = 5*(t-a) := by
    apply mul_left_cancel₀ hd
    linear_combination ht
  exact (by decide : ¬(5:ℤ) ∣ 3) ⟨_,g⟩

-- Any integral change at the source and target still has both
-- first-row components divisible by the common content.
theorem content (s x y a b c d u v : ℤ) (entry : ℤ)
    (h : entry=s*(a*u+b*v)*x + s*(c*u+d*v)*y) : s ∣ entry := by
  exact ⟨(a*u+b*v)*x+(c*u+d*v)*y,by rw [h]; ring⟩

#print axioms length
#print axioms residues
#print axioms distinguish
#print axioms content
end WindingPair
