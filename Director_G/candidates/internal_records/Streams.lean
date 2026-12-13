import Std

namespace Streams
set_option maxHeartbeats 4000000
set_option maxRecDepth 9000

abbrev Signal := Int → Bool
abbrev Site := Bool × Bool
abbrev Field := Int → Site

def localStep (l c r : Site) : Site := (c.2, xor c.1 (xor c.2 (l.2 || r.2)))
def tick (v : Field) : Field := fun i => localStep (v (i-1)) (v i) (v (i+1))
def three (v : Field) := tick (tick (tick v))
def offset {α : Type} (n : Int) (x : Int → α) (i : Int) := x (n+i)
def mid : Site := (false,true)
def center (r l : Bool) : Site := (r == l, r && l)
def side (b : Bool) : Site := (false,b)
def code (r l : Signal) : Field := fun i =>
  let j := i/4
  if i%4=0 then center (r j) (l j) else if i%4=1 then side (r j)
  else if i%4=2 then mid else side (l (j+1))

theorem slide (v : Field) (n : Int) : tick (offset n v) = offset n (tick v) := by
  funext i
  simp only [tick, offset,show n+(i-1)=n+i-1 by omega, show n+(i+1)=n+i+1 by omega]

theorem three_slide (v : Field) (n : Int) : three (offset n v) = offset n (three v) := by
  simp only [three,slide]

theorem shift (j : Int) (r l : Signal) :
    offset (4*j) (code r l) = code (offset j r) (offset j l) := by
  funext i
  simp only [code,offset,show (4*j+i)/4=j+i/4 by omega,
     show (4*j+i)%4=i%4 by omega,show j+i/4+1=j+(i/4+1) by omega]

def trip (a b c d e f g : Site) : Site :=
  let t := localStep a b c
  let u := localStep b c d
  let v := localStep c d e
  let w := localStep d e f
  let x := localStep e f g
  localStep (localStep t u v) (localStep u v w) (localStep v w x)

theorem cross : ∀ a b c d e : Bool,
    trip (side a) mid (side b) (center c b) (side c) mid (side d) = mid ∧
    trip mid (side b) (center c b) (side c) mid (side d) (center e d) = side d ∧
    trip (side b) (center c b) (side c) mid (side d) (center e d) (side e) = center c d ∧
    trip (center c b) (side c) mid (side d) (center e d) (side e) mid = side c := by decide

theorem base (r l : Signal) (i : Int) (lo : 0≤i) (hi : i<4) :
    three (code r l) i = code r (offset 1 l) (i-2) := by
  obtain ⟨a,b,c,d⟩ := cross (r (-1)) (l 0) (r 0) (l 1) (r 1)
  have cases4 : i=0 ∨ i=1 ∨ i=2 ∨ i=3 := by omega
  rcases cases4 with h|h|h|h <;> subst i
  · exact a
  · exact b
  · exact c
  · exact d

theorem progress (r l : Signal) :
    three (code r l) = offset (-2) (code r (offset 1 l)) := by
  funext i
  let j := i/4
  let u := i%4
  have step := base (offset j r) (offset j l) u (by unfold u;omega) (by unfold u;omega)
  rw [← shift, three_slide] at step
  have comm : offset 1 (offset j l) = offset j (offset 1 l) := by
    funext h
    simp only [offset,show j+(1+h)=1+(j+h) by omega]
  rw [comm,← shift] at step
  unfold offset at step
  rw [show 4*j+u=i by unfold j u;omega,show 4*j+(u-2)= -2+i by unfold j u;omega] at step
  exact step

def six (v : Field) := three (three v)
theorem free (r l : Signal) : six (code r l) = code (offset (-1) r) (offset 1 l) := by
  rw [six,progress,three_slide,progress]
  have h (v : Field) : offset (-2) (offset (-2) v) = offset (4*(-1)) v := by
    funext i
    simp only [offset,show -2+(-2+i)=4*(-1)+i by omega]
  rw [h,shift]
  have eq : offset (-1) (offset 1 (offset 1 l)) = offset 1 l := by
    funext i
    simp only [offset,show 1+(1+(-1+i))=1+i by omega]
  rw [eq]

theorem decode (r l : Signal) (j : Int) :
    ((code r l (4*j+1)).2,(code r l (4*j-1)).2) = (r j,l j) := by
  simp [code,side,show (4*j+1)%4=1 by omega,show (4*j-1)%4=3 by omega,
    show (4*j+1)/4=j by omega,show (4*j-1)/4+1=j by omega]

def run (v : Field) : Nat → Field
  | 0 => v
  | n+1 => six (run v n)

theorem stream (r l : Signal) (n : Nat) :
    run (code r l) n = code (offset (-(n:Int)) r) (offset n l) := by
  induction n with
  | zero =>
    have zero (u : Signal) : offset 0 u = u := by funext i; simp [offset]
    simp [run,zero]
  | succ n ih =>
    rw [run,ih,free]
    have a : offset (-1) (offset (-(n:Int)) r) = offset (-((n+1:Nat):Int)) r := by
      funext i
      simp only [offset,show -(n:Int)+(-1+i)= -((n+1:Nat):Int)+i by omega]
    have b : offset 1 (offset n l) = offset ((n+1:Nat):Int) l := by
      funext i
      simp only [offset,show (n:Int)+(1+i)=((n+1:Nat):Int)+i by omega]
    rw [a,b]

-- On the left of a fixed wall, u(1),u(2),... arrive in that order.
-- u(-1),u(-2),... are earlier responses, u(0) is at the turnaround.
def wall : Site := (true,true)
def rev (u : Signal) : Signal := fun i => u (-i)
def bank (u : Signal) : Field := fun i =>
  if 0 ≤ i then wall else if i = -1 then side false
  else if i = -2 then (u 0,true) else code (rev u) u i

theorem stays (v : Field) (h : ∀ i : Int, 0≤i → v i=wall) (i : Int) (hi : 0≤i) :
    tick v i=wall := by
  rw [tick,h i hi,h (i+1) (by omega)]
  simp [localStep,wall]

theorem far (v w : Field) (n : Int) (h : ∀ i, i≤n → v i=w i)
    (i : Int) (hi : i≤n-1) : tick v i=tick w i := by
  rw [tick,tick,h (i-1) (by omega),h i (by omega),h (i+1) (by omega)]

theorem away (u : Signal) (i : Int) (hi : i≤ -9) :
    six (bank u) i = bank (offset 1 u) i := by
  have h : ∀ j : Int, j≤ -3 → bank u j=code (rev u) u j := by
    intro j hj
    simp [bank,show ¬0≤j by omega,show j≠ -1 by omega,show j≠ -2 by omega]
  have f := far _ _ _ (far _ _ _ (far _ _ _ (far _ _ _ (far _ _ _ (far _ _ _ h))))) i (by omega)
  have a : six (bank u) i = six (code (rev u) u) i := f
  have r : offset (-1) (rev u) = rev (offset 1 u) := by
    funext j
    simp only [offset,rev,show -(-1+j)=1+ -j by omega]
  rw [a,free,r,bank,if_neg (by omega),if_neg (by omega),if_neg (by omega)]

def stencil (a b c d e f g h i j k l m : Site) : Site :=
  trip (trip a b c d e f g) (trip b c d e f g h) (trip c d e f g h i)
    (trip d e f g h i j) (trip e f g h i j k) (trip f g h i j k l) (trip g h i j k l m)

set_option maxHeartbeats 30000000 in
theorem boundary : ∀ a b c d e f g : Bool, (e=false ∨ (d=false ∧ f=false)) →
    stencil mid (side a) (center g a) (side g) mid (side b) (center f b) (side f) mid (side c) (center e c) (side e) (d,true) = (center g c) ∧
    stencil (side a) (center g a) (side g) mid (side b) (center f b) (side f) mid (side c) (center e c) (side e) (d,true) (side false) = (side g) ∧
    stencil (center g a) (side g) mid (side b) (center f b) (side f) mid (side c) (center e c) (side e) (d,true) (side false) wall = mid ∧
    stencil (side g) mid (side b) (center f b) (side f) mid (side c) (center e c) (side e) (d,true) (side false) wall wall = (side d) ∧
    stencil mid (side b) (center f b) (side f) mid (side c) (center e c) (side e) (d,true) (side false) wall wall wall = (center f d) ∧
    stencil (side b) (center f b) (side f) mid (side c) (center e c) (side e) (d,true) (side false) wall wall wall wall = (side f) ∧
    stencil (center f b) (side f) mid (side c) (center e c) (side e) (d,true) (side false) wall wall wall wall wall = (e,true) ∧
    stencil (side f) mid (side c) (center e c) (side e) (d,true) (side false) wall wall wall wall wall wall = (side false) := by decide

theorem jam : ∀ b c d e f : Bool, (e=true ∧ (d=true ∨ f=true)) →
    stencil (side b) (center f b) (side f) mid (side c) (center e c) (side e) (d,true) (side false) wall wall wall wall = (true, f && !d) := by decide

theorem link8 (v : Field) : six v (-8) = stencil (v (-14)) (v (-13)) (v (-12)) (v (-11)) (v (-10)) (v (-9)) (v (-8)) (v (-7)) (v (-6)) (v (-5)) (v (-4)) (v (-3)) (v (-2)) := by rfl
theorem link7 (v : Field) : six v (-7) = stencil (v (-13)) (v (-12)) (v (-11)) (v (-10)) (v (-9)) (v (-8)) (v (-7)) (v (-6)) (v (-5)) (v (-4)) (v (-3)) (v (-2)) (v (-1)) := by rfl
theorem link6 (v : Field) : six v (-6) = stencil (v (-12)) (v (-11)) (v (-10)) (v (-9)) (v (-8)) (v (-7)) (v (-6)) (v (-5)) (v (-4)) (v (-3)) (v (-2)) (v (-1)) (v (0)) := by rfl
theorem link5 (v : Field) : six v (-5) = stencil (v (-11)) (v (-10)) (v (-9)) (v (-8)) (v (-7)) (v (-6)) (v (-5)) (v (-4)) (v (-3)) (v (-2)) (v (-1)) (v (0)) (v (1)) := by rfl
theorem link4 (v : Field) : six v (-4) = stencil (v (-10)) (v (-9)) (v (-8)) (v (-7)) (v (-6)) (v (-5)) (v (-4)) (v (-3)) (v (-2)) (v (-1)) (v (0)) (v (1)) (v (2)) := by rfl
theorem link3 (v : Field) : six v (-3) = stencil (v (-9)) (v (-8)) (v (-7)) (v (-6)) (v (-5)) (v (-4)) (v (-3)) (v (-2)) (v (-1)) (v (0)) (v (1)) (v (2)) (v (3)) := by rfl
theorem link2 (v : Field) : six v (-2) = stencil (v (-8)) (v (-7)) (v (-6)) (v (-5)) (v (-4)) (v (-3)) (v (-2)) (v (-1)) (v (0)) (v (1)) (v (2)) (v (3)) (v (4)) := by rfl
theorem link1 (v : Field) : six v (-1) = stencil (v (-7)) (v (-6)) (v (-5)) (v (-4)) (v (-3)) (v (-2)) (v (-1)) (v (0)) (v (1)) (v (2)) (v (3)) (v (4)) (v (5)) := by rfl

theorem mirror (u : Signal) :
    six (bank u) = bank (offset 1 u) ↔ u 1=false ∨ (u 0=false ∧ u 2=false) := by
  constructor
  · intro h
    by_cases e : u 1=false
    · exact Or.inl e
    right
    apply Classical.byContradiction
    intro bad
    have t : u 1=true ∧ (u 0=true ∨ u 2=true) := by
      revert bad e
      clear h
      generalize u 1 = a
      generalize u 2 = b
      generalize u 0 = c
      cases a <;> cases b <;> cases c <;> decide
    have v := jam (u (-2)) (u (-1)) (u 0) (u 1) (u 2) t
    have z := (link3 (bank u)).trans v
    have eq := (congrFun h (-3)).symm.trans z
    have contra := congrArg Prod.fst eq
    exact Bool.false_ne_true contra
  · intro test
    funext i
    by_cases farLeft : i ≤ -9
    · exact away u i farLeft
    by_cases right : 0 ≤ i
    · have h : ∀ j : Int, 0 ≤ j → bank u j=wall := by intro j a; simp [bank,a]
      have q : six (bank u) i=wall :=
        stays _ (stays _ (stays _ (stays _ (stays _ (stays _ h))))) i right
      exact q.trans (by simp [bank,right])
    obtain ⟨a,b,c,d,e,f,g,h⟩ :=
      boundary (u (-3)) (u (-2)) (u (-1)) (u 0) (u 1) (u 2) (u 3) test
    have all : i= -8 ∨ i= -7 ∨ i= -6 ∨ i= -5 ∨ i= -4 ∨ i= -3 ∨ i= -2 ∨ i= -1 := by omega
    rcases all with z|z|z|z|z|z|z|z <;> subst i
    · exact (link8 (bank u)).trans a
    · exact (link7 (bank u)).trans b
    · exact (link6 (bank u)).trans c
    · exact (link5 (bank u)).trans d
    · exact (link4 (bank u)).trans e
    · exact (link3 (bank u)).trans f
    · exact (link2 (bank u)).trans g
    · exact (link1 (bank u)).trans h

def spaced (u : Signal) := ∀ i, u i=true → u (i+1)=false

theorem repeats (u : Signal) (gap : spaced u) (n : Nat) :
    run (bank u) n = bank (offset n u) := by
  induction n with
  | zero =>
    have e : offset 0 u = u := by funext i; simp [offset]
    rw [show ((0:Nat):Int)=0 by rfl,e]; rfl
  | succ n ih =>
    have good : offset n u 1=false ∨ (offset n u 0=false ∧ offset n u 2=false) := by
      simp only [offset,Int.add_zero]
      cases e : u ((n:Int)+1)
      · exact Or.inl rfl
      · have a := gap _ e
        have b := gap (n:Int)
        rw [e] at b
        rw [show (n:Int)+1+1=n+2 by omega] at a
        cases f : u (n:Int)
        · exact Or.inr ⟨rfl,a⟩
        · exact False.elim (Bool.false_ne_true (b f).symm)
    have b : offset 1 (offset n u) = offset ((n+1:Nat):Int) u := by
      funext i
      simp only [offset,show (n:Int)+(1+i)=((n+1:Nat):Int)+i by omega]
    rewrite [run,ih,(mirror _).mpr good,b]
    rfl

#print axioms stream
#print axioms decode
#print axioms mirror
#print axioms repeats
end Streams
