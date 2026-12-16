import Mathlib.Data.Real.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Positivity

namespace CentralMatter

/- Codes here are 0 for ++, 1 for +-, 2 for -+, 3 for --. -/
theorem character_pair (w f : ℕ) (hw : 1≤w ∧ w≤3) (hf : 1≤f ∧ f≤3)
    (ne : w≠f) : (w ^^^ f)≠w ∧ (w ^^^ f)≠f ∧ (w ^^^ f)≠0 := by
  have u : w=1 ∨ w=2 ∨ w=3 := by omega
  have v : f=1 ∨ f=2 ∨ f=3 := by omega
  rcases u with rfl|rfl|rfl <;> rcases v with rfl|rfl|rfl <;> first | contradiction | decide

def count (w f t : ℕ) :=
  3 - (if t=w then 1 else 0) - (if t=f then 1 else 0)

theorem multiplicity (w f : ℕ) (hw : 1≤w ∧ w≤3) (hf : 1≤f ∧ f≤3)
    (ne : w≠f) :
    count w f 0=3 ∧ count w f (w ^^^ f)=3 ∧ count w f w=2 ∧ count w f f=2 := by
  obtain ⟨p,q,_⟩ := character_pair w f hw hf ne
  have a : 0 ≠ w := by omega
  have b : 0 ≠ f := by omega
  simp [count,p,q,a,b,ne,Ne.symm ne]

theorem singlet (s t u : ℝ) (h : -3*(s^2+t^2+u^2)=0) :
    s=0 ∧ t=0 ∧ u=0 := by
  refine ⟨?_,?_,?_⟩ <;> nlinarith [sq_nonneg s,sq_nonneg t,sq_nonneg u]

theorem running (v h : ℝ) :
    h/27 < v/15 ↔ 15*h<27*v := by constructor <;> intro p <;> linarith

theorem order (A B : ℝ) (a : 0<A) (b : 0≤B) :
    0 < 27*(A+B)-15*(A-B) := by linarith

theorem hidden_degree (t W a : ℝ) (hw : W≠0) (h : t*a= -6*W) :
    a ≠ 0 := by
  intro z
  rw [z,mul_zero] at h
  apply hw
  linarith

#print axioms character_pair
#print axioms multiplicity
#print axioms singlet
#print axioms running
#print axioms order
#print axioms hidden_degree
end CentralMatter
