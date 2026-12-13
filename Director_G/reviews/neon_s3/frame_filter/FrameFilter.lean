import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Positivity
namespace FrameFilter
abbrev Q := Fin 3
abbrev Pair := Q × Q
def perm (h : Fin 6) (x : Q) : Q :=
  Fin.ofNat' 3 (h.val + (if h.val < 3 then x.val else 3-x.val))
def act (h : Fin 6) (u : Pair) : Pair := (perm h u.1,perm h u.2)
def eqPair (u : Pair) : Bool := u.1 == u.2
theorem two_orbits : ∀ i j k l : Q, eqPair (i,j) = eqPair (k,l) ↔
    (List.finRange 6).any (fun h => act h (i,j) == (k,l)) = true := by decide
def pairs : List Pair := (List.finRange 3).flatMap (fun a => (List.finRange 3).map (fun b => (a,b)))
def orbit (e : Bool) := pairs.filter (fun u => eqPair u == e)
theorem sizes : (orbit true).length = 3 ∧ (orbit false).length=6 := by decide
def distance (u w : Pair) := (if u.1=w.1 then 0 else 1) + (if u.2=w.2 then 0 else 1)
def count (e d : Bool) (k : Nat) :=
 ((orbit e).flatMap fun u => (orbit d).filter (fun w => distance u w == k)).length
def histogram (e d : Bool) := (count e d 0, count e d 1, count e d 2)
theorem hist : histogram true true = (3,0,6) ∧ histogram true false=(0,12,6) ∧
    histogram false true=(0,12,6) ∧ histogram false false=(6,12,18) := by decide
-- Four local invariant filters give amplitude 1/|orbit|² for each input orbit.
-- σ_v^⊗2 supplies the density coefficient v^distance / 9.
noncomputable def entry (e d : Bool) (v : ℝ) :=
  ((count e d 0:ℝ) + count e d 1*v + count e d 2*v^2) /
    (9*((orbit e).length:ℝ)^2*((orbit d).length:ℝ)^2)
theorem matrix (v : ℝ) :
    11664*entry true true v=48+96*v^2 ∧ 11664*entry true false v=48*v+24*v^2 ∧
    11664*entry false true v=48*v+24*v^2 ∧ 11664*entry false false v=6+12*v+18*v^2 := by
  have calcEntry (e d : Bool) : entry e d v =
      (if e then (if d then (3+6*v^2)/729 else (12*v+6*v^2)/2916)
       else (if d then (12*v+6*v^2)/2916 else (6+12*v+18*v^2)/11664)) := by
    cases e <;> cases d
    · change (6+12*v+18*v^2)/(9*(6:ℝ)^2*6^2)=_
      norm_num
    · change (((0:ℕ):ℝ)+12*v+6*v^2)/(9*(6:ℝ)^2*3^2)=_
      norm_num
    · change (((0:ℕ):ℝ)+12*v+6*v^2)/(9*(3:ℝ)^2*6^2)=_
      norm_num
    · change (3+((0:ℕ):ℝ)*v+6*v^2)/(9*(3:ℝ)^2*3^2)=_
      norm_num
  simp only [calcEntry]
  norm_num <;> repeat' constructor <;> ring
noncomputable def p (v : ℝ) := entry true true v + entry false false v
noncomputable def bell (v : ℝ) := (p v + entry true false v + entry false true v)/(2*p v)
theorem success (v : ℝ) : 11664 * p v = 54+12*v+114*v^2 := by
  obtain ⟨h1,_,_,h2⟩ := matrix v
  unfold p; linarith
theorem threshold (v : ℝ) (hv : 0<v) : 1/2 < bell v := by
  obtain ⟨_,h1,h2,_⟩ := matrix v
  have hh := success v
  have hp : 0 < p v := by nlinarith [sq_nonneg v]
  unfold bell
  apply (lt_div_iff₀ (by positivity)).mpr
  nlinarith [sq_nonneg v]
#print axioms matrix
#print axioms threshold
end FrameFilter
