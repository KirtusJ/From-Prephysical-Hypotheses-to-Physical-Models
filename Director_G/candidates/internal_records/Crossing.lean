import Std

namespace Crossing
abbrev Edge := Nat × Nat

def act (c : Edge) (i : Nat) :=
  if i = c.1 then c.2 else if i = c.2 then c.1 else i

def cross (p c : Edge) : Edge :=
  let i := act c p.1
  let j := act c p.2
  (min i j, max i j)

def a : Edge := (0,1)
def b : Edge := (1,2)
def table (f : Edge → Edge → Edge) := [f a a, f a b, f b a, f b b]

def six (x y : Edge) : Edge :=
  [x,(1,4),y,(2,4),x,(1,3)].foldl cross (0,3)
def seven (c x y : Edge) : Edge :=
  [(0,3),x,(1,3),y,c,x,(1,4)].foldl cross (3,4)
def land (x y : Edge) : Edge :=
  [x,(1,4),y,(2,4),x,(0,2),(1,3)].foldl cross (0,3)

theorem nandSix : table six = [b,b,b,a] := by decide +kernel
theorem nandSeven : table (seven (2,3)) = [b,b,b,a] := by decide +kernel
theorem adverse : table (seven (2,4)) = [(2,3),(2,3),(2,4),(0,4)] := by decide +kernel
theorem andSeven : table land = [a,a,a,b] := by decide +kernel

/-- If calls to the first variable all precede calls to the second,
a bijective suffix cannot give a clean AND or NAND. -/
theorem noSeparatedQueries {Q : Type} (f g : Bool → Q → Q)
    (ig : ∀ u v, g false u = g false v → u = v) (q : Q)
    (h : g false (f false q) = g false (f true q)) :
    g true (f false q) = g true (f true q) :=
  congrArg (g true) (ig _ _ h)

#print axioms nandSix
#print axioms nandSeven
#print axioms adverse
#print axioms andSeven
#print axioms noSeparatedQueries
end Crossing
