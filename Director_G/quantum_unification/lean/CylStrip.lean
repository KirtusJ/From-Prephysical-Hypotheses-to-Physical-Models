import Mathlib.Data.Real.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring
import Mathlib.Algebra.Group.Subgroup.Basic
import Mathlib.Logic.Function.Iterate

namespace CylStrip

/- Coefficient extraction for an arbitrary sequence of leading powers.
   The local separation premise is explicit. The state sequence supplies
   the convergent remainders; no inverse on a dense domain is assumed. -/
open Function
variable {E C : Type*} [AddCommGroup E] [Zero C]

structure Strip (E C : Type*) [AddCommGroup E] [Zero C] where
  L : E →+ E
  inj : Injective L
  D : AddSubgroup E
  damp : ∀ v, L v ∈ D
  act : C → E
  unit : act 0 = 0
  sep : ∀ c, act c ∈ D → c = 0
  v : ℕ → E
  c : ℕ → C
  step : ∀ j, v j = act (c j) + L (v (j+1))

variable (s : Strip E C)

theorem head (i : ℕ) (h : s.v i ∈ s.D) : s.c i = 0 := by
  apply s.sep
  rw [s.step i] at h
  simpa using s.D.sub_mem h (s.damp (s.v (i+1)))

theorem remove (i : ℕ) (v : E) (h : s.v i = s.L v) :
    s.c i = 0 ∧ s.v (i+1) = v := by
  have h0 := head s i (h.symm ▸ s.damp v : s.v i ∈ s.D)
  refine ⟨h0,s.inj ?_⟩
  rw [s.step i,h0,s.unit,zero_add] at h
  exact h

theorem all_zero (h : s.v 0 = 0) (i : ℕ) : s.v i = 0 ∧ s.c i = 0 := by
  have a : s.v i = 0 := by
    induction i with
    | zero => exact h
    | succ i ih => exact (remove s i 0 (by rw [ih,map_zero])).2
  exact ⟨a,head s i (by rw [a]; exact s.D.zero_mem)⟩

theorem power (n i : ℕ) :
    (∃ v, s.v i = (s.L^[n]) v) ↔ ∀ k : ℕ, k < n → s.c (i+k) = 0 := by
  induction n generalizing i with
  | zero => simp
  | succ n ih =>
    constructor
    · rintro ⟨v,hv⟩
      rw [iterate_succ_apply'] at hv
      obtain ⟨hc,hh⟩ := remove s i _ hv
      rintro (_|k) hk
      · exact hc
      · rw [show i + k.succ = i+1+k by omega]
        exact (ih (i+1)).mp ⟨v,hh⟩ k (by omega)
    · intro h
      have hc : s.c i = 0 := h 0 (by omega)
      obtain ⟨v,hv⟩ := (ih (i+1)).mpr (fun k hk => by
        rw [show i+1+k = i+(k+1) by omega]
        exact h (k+1) (by omega))
      exact ⟨v,by rw [s.step i,hc,s.unit,zero_add,hv,iterate_succ_apply']⟩

theorem exact_order (j : ℕ) (early : ∀ i, i < j → s.c i = 0) (later : s.c j ≠ 0) :
    (∃ v, s.v 0 = s.L^[j] v) ∧ ¬(∃ v, s.v 0 = s.L^[j+1] v) := by
  rw [power,power]
  simp only [zero_add]
  exact ⟨early,fun h => later (h j (Nat.lt_succ_self _))⟩

theorem fractional (j : ℕ) (h : s.c j ≠ 0) :
    s.v j ∉ s.D := fun hD => h (head s j hD)

theorem sharp (n : ℕ) (h : s.c n ≠ 0) :
    ¬ ∃ v ∈ s.D, s.v 0 = s.L^[n] v := by
  rintro ⟨v, hv, e⟩
  have aux : ∀ m i : ℕ, s.v i = s.L^[m] v → s.v (i+m) = v := by
    intro m
    induction m with
    | zero => intro i hi; exact hi
    | succ m ih =>
      intro i hi
      rw [iterate_succ_apply'] at hi
      rw [show i + m.succ = i+1+m by omega]
      exact ih (i+1) (remove s i _ hi).2
  have eq := aux n 0 e
  rw [zero_add] at eq
  apply fractional s n h
  rw [eq]
  exact hv

#print axioms sharp
#print axioms head
#print axioms remove
#print axioms all_zero
#print axioms power
#print axioms exact_order
#print axioms fractional
end CylStrip
