import Mathlib

namespace MovingWitness

def bit (x : Bool) : ℤ := if x then 1 else 0
def orient (e : Bool) : ℤ := if e then -1 else 1
def kick (e a b : Bool) : ℤ := bit (e ^^ (a ^^ b)) - bit e

theorem echo : ∀ x a : Bool, ((x ^^ a) ^^ a) = x := by decide
theorem oneMeeting : ∀ e a b : Bool,
    kick e a b = orient e * bit (a ^^ b) := by decide
theorem paired : ∀ e a b : Bool, kick e a b + kick (!e) a b = 0 := by decide

theorem sweep {ι : Type} [Fintype ι] (e : Bool) (a b : ι → Bool)
    (p : Equiv.Perm ι) :
    ∑ i, kick e (a (p i)) (b (p i)) =
      orient e * ∑ i, bit (a i ^^ b i) := by
  simp only [oneMeeting, ← Finset.mul_sum]
  exact congrArg (orient e * ·) (Equiv.sum_comp p (fun i => bit (a i ^^ b i)))

/- Over a full product space an ensemble initially covering every state
   has zero summed accumulated current if the one-step current sums to zero. -/
theorem ensemble {α : Type} [Fintype α] (F : Equiv.Perm α) (J : α → ℤ)
    (bal : ∑ x, J x = 0) (T : ℕ) :
    ∑ x, ∑ i ∈ Finset.range T, J ((F^i) x) = 0 := by
  rw [Finset.sum_comm]
  apply Finset.sum_eq_zero
  intro i _
  exact (Equiv.sum_comp (F^i) J).trans bal

theorem noDirectedGain {α : Type} [Fintype α] (F : Equiv.Perm α) (J : α → ℤ)
    (bal : ∑ x, J x = 0) (T : ℕ)
    (nonneg : ∀ x, 0 ≤ ∑ i ∈ Finset.range T, J ((F^i) x)) (x : α) :
    ∑ i ∈ Finset.range T, J ((F^i) x) = 0 := by
  have hs := ensemble F J bal T
  exact (Finset.sum_eq_zero_iff_of_nonneg (fun y _ => nonneg y)).mp hs x
    (Finset.mem_univ x)

#print axioms echo
#print axioms oneMeeting
#print axioms paired
#print axioms sweep
#print axioms ensemble
#print axioms noDirectedGain
end MovingWitness
