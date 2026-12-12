import Mathlib.Tactic.Linarith

/-! Four-vertex signed walk: all positive clock numerators are strictly
between zero and their probability denominator. The analytic density of the
irrational rotation is separate. -/
namespace SignedFourReturn

abbrev V := Int × Int × Int × Int

def tick : V → V
  | (a,b,c,d) => (a-b-c,a+b+d,a+c-d,-b+c+d)

def walk (s : V) : Nat → V
  | 0 => s
  | n+1 => tick (walk s n)

def ab : Nat → Int × Int
  | 0 => (1,0)
  | n+1 => let (a,b) := ab n; (a-2*b,a+b)

theorem physically (n : Nat) :
    walk (1,0,0,0) n = ((ab n).1,(ab n).2,(ab n).2,0) ∧
    walk (0,0,0,1) n = (0,(ab n).2,-(ab n).2,(ab n).1) := by
  induction n with
  | zero => decide
  | succ n h =>
    obtain ⟨v,w⟩ := h
    simp only [walk, ab, v, w, tick, Prod.mk.injEq]
    exact ⟨⟨by omega, by omega, by omega, by omega⟩,
           ⟨by omega, by omega, by omega, by omega⟩⟩

theorem normIdentity (n : Nat) : (ab n).1^2 + 2*(ab n).2^2 = (3:Int)^n := by
  induction n with
  | zero => decide
  | succ n h =>
    simp only [ab,pow_succ]
    nlinarith only [h]

theorem nonzeroResidues (n : Nat) :
    ((ab (n+1)).1%3=1 ∧ (ab (n+1)).2%3=1) ∨
    ((ab (n+1)).1%3=2 ∧ (ab (n+1)).2%3=2) := by
  induction n with
  | zero => decide
  | succ n h =>
    change (((ab (n+1)).1-2*(ab (n+1)).2)%3=1 ∧
              ((ab (n+1)).1+(ab (n+1)).2)%3=1) ∨
           (((ab (n+1)).1-2*(ab (n+1)).2)%3=2 ∧
              ((ab (n+1)).1+(ab (n+1)).2)%3=2)
    rcases h with ⟨ha,hb⟩ | ⟨ha,hb⟩
    · right; constructor <;> omega
    · left; constructor <;> omega

theorem strictRead (n : Nat) :
    0 < (ab (n+1)).1 ^ 2 ∧ (ab (n+1)).1 ^ 2 < (3 : Int) ^ (n+1) := by
  obtain h | h := nonzeroResidues n <;>
    have ha : (ab (n+1)).1 ≠ 0 := by omega
  all_goals
    have hb : (ab (n+1)).2 ≠ 0 := by omega
    have norm := normIdentity (n+1)
    constructor
    · exact sq_pos_of_ne_zero ha
    · nlinarith only [norm, sq_pos_of_ne_zero hb]

#print axioms physically
#print axioms strictRead
end SignedFourReturn
