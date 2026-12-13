import Std
namespace OuterColumn
abbrev Pos := Int × Int
def score (p : Pos) := 2*p.1-p.2
def swSource (p : Pos) : Pos := (p.1+1,p.2+1)
def northSource (p : Pos) : Pos := (p.1,p.2-1)
def eastTarget (p : Pos) : Pos := (p.1+1,p.2)

-- Local consequences of the eigenvector equation with nonzero eigenvalue,
-- rail-preserving translations, and a nonzero east-to-east junction entry.
structure SupportRules (A : Type) [Zero A] where
  east : Pos → A
  north : Pos → A
  sw : Pos → A
  occupied : Pos → Prop
  active : ∀ p, occupied p → east p ≠ 0 ∨ north p ≠ 0 ∨ sw p ≠ 0
  swSourceNeeded : ∀ p, sw p ≠ 0 → occupied (swSource p)
  northSourceNeeded : ∀ p, north p ≠ 0 → occupied (northSource p)
  eastOnlyAdvances : ∀ p, east p ≠ 0 → north p = 0 → sw p = 0 → occupied (eastTarget p)

variable {A : Type} [Zero A]
theorem escape_step (R : SupportRules A) (p : Pos) (present : R.occupied p) :
    ∃ q, R.occupied q ∧ score p+1 ≤ score q := by
  by_cases hs : R.sw p = 0
  · by_cases hn : R.north p = 0
    · have he : R.east p ≠ 0 := by
        rcases R.active p present with he | hn' | hs'
        · exact he
        · exact False.elim (hn' hn)
        · exact False.elim (hs' hs)
      exact ⟨eastTarget p, R.eastOnlyAdvances p he hn hs, by unfold score eastTarget; dsimp; omega⟩
    · exact ⟨northSource p, R.northSourceNeeded p hn, by unfold score northSource; dsimp; omega⟩
  · exact ⟨swSource p, R.swSourceNeeded p hs, by unfold score swSource; dsimp; omega⟩

theorem arbitrary_score (R : SupportRules A) (p : Pos) (hp : R.occupied p) (n : Nat) :
    ∃ q, R.occupied q ∧ score p+(n:Int) ≤ score q := by
  induction n with
  | zero => exact ⟨p,hp,by simp⟩
  | succ n ih =>
    obtain ⟨q,hq,h⟩ := ih
    obtain ⟨q',hq',h'⟩ := escape_step R q hq
    exact ⟨q',hq',by omega⟩

theorem bounded_support_empty (R : SupportRules A) (B : Int)
    (bound : ∀ p, R.occupied p → score p ≤ B) (p : Pos) : ¬ R.occupied p := by
  intro hp
  obtain ⟨q,hq,h⟩ := arbitrary_score R p hp (B-score p+1).toNat
  have hb := bound q hq
  omega

-- Cleared numerator identities on the rightmost column. These integer
-- identities also hold coordinatewise for real/imaginary amplitudes.
theorem boundary_scatter (a b : Int) (eastNull : -a+2*b=0) :
    a=2*b ∧ 2*a-b=3*b := by omega

-- A norm squared that propagates unchanged up the column is constant on a ray.
theorem column_persists {V : Type} (mass : Int → V)
    (propagate : ∀ y, mass (y+1)=mass y) (y : Int) (n : Nat) :
    mass (y+(n:Int)) = mass y := by
  induction n with
  | zero => simp
  | succ n ih =>
    have hs := propagate (y+(n:Int))
    rw [show y+((n+1:Nat):Int)=y+(n:Int)+1 by omega, hs, ih]

#print axioms bounded_support_empty
#print axioms boundary_scatter
#print axioms column_persists
end OuterColumn
