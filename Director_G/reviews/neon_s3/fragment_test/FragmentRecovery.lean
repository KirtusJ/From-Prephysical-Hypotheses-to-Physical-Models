import Std
namespace FragmentRecovery
abbrev Q := Fin 3
structure E where
  a : Int
  b : Int
deriving DecidableEq, Inhabited, Repr
def zero : E := ⟨0,0⟩
def one : E := ⟨1,0⟩
def plus (x y : E) : E := ⟨x.a+y.a,x.b+y.b⟩
def times (x y : E) : E := ⟨x.a*y.a-x.b*y.b,x.a*y.b+x.b*y.a-x.b*y.b⟩
def bar (x : E) : E := ⟨x.a-x.b,-x.b⟩
def norm (x : E) := x.a*x.a-x.a*x.b+x.b*x.b
def root (k : Nat) : E := [one,⟨0,1⟩,⟨-1,-1⟩][k%3]!
def delta (a b : Q) : E := if a=b then one else zero
def phase (j k : Q) := root (if j=k then 1 else 0)
def sum3 (f : Q → E) := ((List.finRange 3).map f).foldr plus zero
def three : E := ⟨3,0⟩
def density (i j k l : Q) := times (phase i k) (bar (phase j l))
-- The Gram omits the common factor 1/3.
theorem gram : ∀ i j : Q, sum3 (fun k => density i j k k) =
    (if i=j then three else zero) := by decide
-- Each lost fragment traces |k><l| to δkl. The string of r partial traces
-- therefore gives exactly one equality test as soon as r>0.
def traceFactor (k l : Q) : Nat → E
  | 0 => one
  | r+1 => times (delta k l) (traceFactor k l r)
theorem trace_positive (k l : Q) (r : Nat) : traceFactor k l (r+1)=delta k l := by
  induction r with
  | zero => by_cases h : k=l <;> simp [traceFactor,delta,h,times,one,zero]
  | succ r ih =>
    change times (delta k l) (traceFactor k l (r+1))=delta k l
    rw [ih]; by_cases h : k=l <;> simp [delta,h,times,one,zero]
-- A diagonal controlled inverse on system + any ONE surviving fragment
-- multiplies matrix unit |i,k><j,l| by conjugate phase(i,k) * phase(j,l).
def undo (i j k l : Q) := times (bar (phase i k)) (phase j l)
theorem factorized : ∀ i j k l : Q, times (undo i j k l) (density i j k l) = one := by decide
theorem after_loss (i j k l : Q) (r : Nat) :
    times (undo i j k l) (times (density i j k l) (traceFactor k l r)) = traceFactor k l r := by
  cases r with
  | zero => revert i j k l; decide
  | succ r => rw [trace_positive]; revert i j k l; decide
-- Tracing all surviving markers gives output coefficient exactly one
-- (3 prior to marker normalization), for every matrix unit of the input.
theorem system_identity : ∀ i j : Q,
    sum3 (fun k => times (undo i j k k) (density i j k k))=three := by decide
-- For copy tags, survival of an off-diagonal system unit requires equality
-- on every discarded copy. One loss is enough to make the coefficient zero.
theorem copy_offdiag (i j : Q) (h : i≠j) (r : Nat) : traceFactor i j (r+1)=zero := by
  simp [trace_positive,delta,h]
theorem copy_diagonal (i : Q) (r : Nat) : traceFactor i i (r+1)=one := by
  simp [trace_positive,delta]
-- A nonempty proper subsystem of a single phase tag has the same cat-basis
-- diagonal, independently of i (probability 1/3 per cat basis vector).
theorem identical_proper_fragment : ∀ i k l : Q,
    times (density i i k l) (delta k l)=delta k l := by decide
-- Every simultaneous permutation of label and fragment bases is a symmetry.
theorem equivariant (p : Q → Q) (hp : ∀ x y, p x = p y ↔ x=y) (i k : Q) :
    phase (p i) (p k) = phase i k := by simp [phase,hp]
#print axioms after_loss
#print axioms copy_offdiag
#print axioms system_identity
end FragmentRecovery
namespace FragmentRecovery
-- In Z[ω] a general S_n-symmetric two-entry phase matrix over μ3 has
-- only one off-diagonal Gram formula: (n-2) + z + conj z for a phase ratio z.
def grams (m t : Nat) := plus ⟨m,0⟩ (plus (root t) (bar (root t)))
theorem mu3_offdiag (m t : Nat) : grams m t = zero ↔ m=1 ∧ t%3≠0 := by
  have hb := Nat.mod_lt t (by decide : 0<3)
  have h : t%3=0 ∨ t%3=1 ∨ t%3=2 := by omega
  rcases h with h|h|h <;> simp [grams,plus,zero,root,h,bar,one] <;> omega
end FragmentRecovery
