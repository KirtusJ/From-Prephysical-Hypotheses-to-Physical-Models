import Std
namespace TwoChannelFront
inductive Rail where
  | east | north | sw
  deriving DecidableEq, Repr
open Rail

def jump : Rail → Int
  | east | north => 1
  | sw => -2
def grade (w : List Rail) : Int := (w.map jump).sum
def noForward (r : Rail) : List Rail → Prop
  | [] => True
  | a::rest => a ≠ r ∧ noForward a rest
def flip : Rail → Rail
  | east => north
  | north => east
  | sw => sw
def zig (r : Rail) : Nat → List Rail
  | 0 => []
  | n+1 => flip r :: zig (flip r) n

theorem grade_bound (w : List Rail) : grade w ≤ (w.length : Int) := by
  induction w with
  | nil => decide
  | cons r w ih => cases r <;> simp [grade,jump] at * <;> omega

theorem forced (w : List Rail) (r : Rail) (hr : r ≠ sw)
    (maximal : grade w = (w.length : Int)) (nf : noForward r w) :
    w = zig r w.length := by
  induction w generalizing r with
  | nil => rfl
  | cons a w ih =>
    obtain ⟨different,hnf⟩ := nf
    have bound := grade_bound w
    have ha : a ≠ sw := by
      intro h
      subst a
      simp [grade,jump] at maximal bound
      omega
    have hf : a = flip r := by cases a <;> cases r <;> simp_all [flip]
    have tail : grade w = (w.length : Int) := by
      have hj : jump a = 1 := by cases a <;> simp_all [jump]
      simp [grade,hj] at maximal ⊢
      omega
    have h := ih a ha tail hnf
    simp [zig, ←hf, h.symm]


-- Eq. 5 at zero forward amplitude. The unconstrained parameter d represents
-- i*sin(phi); c is cos(phi). A separate arbitrary phase multiplies each link.
section Blocks
variable {K : Type} [Zero K] [Mul K]
def plusTurn (p d c : K) (a : K × K) : K × K := (p*(d*a.1),p*(c*a.1))
def minusTurn (p d c : K) (a : K × K) : K × K := (p*(c*a.2),p*(d*a.2))
theorem survivesPlus (nz : ∀ x y : K, x ≠ 0 → y ≠ 0 → x*y ≠ 0)
    (p d c : K) (a : K × K) (hp : p ≠ 0) (hc : c ≠ 0) (ha : a.1 ≠ 0) :
    (plusTurn p d c a).2 ≠ 0 := nz _ _ hp (nz _ _ hc ha)
theorem survivesMinus (nz : ∀ x y : K, x ≠ 0 → y ≠ 0 → x*y ≠ 0)
    (p d c : K) (a : K × K) (hp : p ≠ 0) (hc : c ≠ 0) (ha : a.2 ≠ 0) :
    (minusTurn p d c a).1 ≠ 0 := nz _ _ hp (nz _ _ hc ha)
end Blocks
abbrev Pos := Int × Int
def h (p : Pos) := p.1+p.2
def se (p : Pos) : Pos := (p.1-1,p.2)
def sn (p : Pos) : Pos := (p.1,p.2-1)
def ss (p : Pos) : Pos := (p.1+1,p.2+1)
def te (p : Pos) : Pos := (p.1+1,p.2)
def tn (p : Pos) : Pos := (p.1,p.2+1)

-- An E (or N) rail arriving from a southwest-free vertex is a scalar
-- multiple of its single deflection output vector. For nonzero cos(phi)
-- such an arrival excites its alternating continuation. These implications
-- permit arbitrary scalar link phases and nonzero eigenphase factors.
structure Rules where
  east : Pos → Prop
  north : Pos → Prop
  sw : Pos → Prop
  occupied : Pos → Prop
  active : ∀ p, occupied p → east p ∨ north p ∨ sw p
  swSource : ∀ p, sw p → occupied (ss p)
  eastThrough : ∀ p, east p → ¬sw (se p) → ¬sw p → occupied (tn p)
  northThrough : ∀ p, north p → ¬sw (sn p) → ¬sw p → occupied (te p)

theorem higher (R : Rules) (p : Pos) (hp : R.occupied p) :
    ∃ q, R.occupied q ∧ h p+1 ≤ h q := by
  by_cases w : R.sw p
  · exact ⟨ss p,R.swSource p w,by unfold h ss; dsimp; omega⟩
  · rcases R.active p hp with he | hn | w'
    · by_cases s : R.sw (se p)
      · exact ⟨ss (se p),R.swSource _ s,by unfold h ss se; dsimp; omega⟩
      · exact ⟨tn p,R.eastThrough p he s w,by unfold h tn; dsimp; omega⟩
    · by_cases s : R.sw (sn p)
      · exact ⟨ss (sn p),R.swSource _ s,by unfold h ss sn; dsimp; omega⟩
      · exact ⟨te p,R.northThrough p hn s w,by unfold h te; dsimp; omega⟩
    · exact False.elim (w w')

theorem unbounded (R : Rules) (p : Pos) (hp : R.occupied p) (n : Nat) :
    ∃ q, R.occupied q ∧ h p+(n:Int) ≤ h q := by
  induction n with
  | zero => exact ⟨p,hp,by simp⟩
  | succ n ih =>
    obtain ⟨q,hq,hh⟩ := ih
    obtain ⟨q',hq',hh'⟩ := higher R q hq
    exact ⟨q',hq',by omega⟩
theorem bounded_empty (R : Rules) (B : Int) (bound : ∀ p, R.occupied p → h p ≤ B)
    (p : Pos) : ¬R.occupied p := by
  intro hp
  obtain ⟨q,hq,hh⟩ := unbounded R p hp (B-h p+1).toNat
  have := bound q hq
  omega

#print axioms forced
#print axioms bounded_empty
end TwoChannelFront
