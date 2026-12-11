/-
Z5-10 Theorem 6 (ACT, WRITE and the coin H generate bit gates), finite part, Lean 4.12.0 core only.
Director Z6, 11 December 2026.

Correspondence with the note. The rail a and the bits are Booleans; rail +1 is `false`, rail -1 is `true`
("bit value 0 is matched with rail +1"). The site x is untouched by every operation here and is omitted.
  ACT(j)  : reverses the rail when bit j is 1          (a, c) |-> (a xor c_j, c)
  D_j     : WRITE(j, [a = -1])                         (a, c) |-> (a, c with c_j := c_j xor a)
Words are applied left to right. For (iii) operators on the four basis states (a, c_j) are integer matrices
`M out inp`; the coin is taken as sqrt 2 times the Hadamard matrix, H2 = [[1, 1], [1, -1]] on the rail (the note's
coin H up to the scalar; a different sign convention for the coin is NOT covered by this file).
Statements proved:
  act_write_act_swaps  : ACT(j), D_j, ACT(j) sends (a, c_j) to (c_j, a)                        [Theorem 6 (i)]
  adds_bit_j_to_bit_k  : ACT(j), D_k, ACT(j), D_k sends (a, c_j, c_k) to (a, c_j, c_k xor c_j) [Theorem 6 (ii)]
  conj_hadamard        : L * (H2 on the rail) * L = (H2 on bit j), L the permutation matrix of (i) [Theorem 6 (iii)]
What is not formalized: the Hilbert-space setting, the scalar 1/sqrt 2, the other bits and the site as tensor
factors (they are untouched by these words, which is argued in the note and not here).
-/
def act (s : Bool × Bool) : Bool × Bool := (xor s.1 s.2, s.2)
def wr (s : Bool × Bool) : Bool × Bool := (s.1, xor s.2 s.1)

theorem act_write_act_swaps : ∀ a c : Bool, act (wr (act (a, c))) = (c, a) := by decide

def act3j (s : Bool × Bool × Bool) : Bool × Bool × Bool := (xor s.1 s.2.1, s.2.1, s.2.2)
def wr3k (s : Bool × Bool × Bool) : Bool × Bool × Bool := (s.1, s.2.1, xor s.2.2 s.1)

theorem adds_bit_j_to_bit_k :
    ∀ a cj ck : Bool, wr3k (act3j (wr3k (act3j (a, cj, ck)))) = (a, cj, xor ck cj) := by decide

def h2 (o i : Bool) : Int := if o && i then -1 else 1
/-- sqrt 2 times the coin on the rail, identity on the bit -/
def hRail (o i : Bool × Bool) : Int := if o.2 = i.2 then h2 o.1 i.1 else 0
/-- sqrt 2 times a Hadamard matrix on the bit, identity on the rail -/
def hBit (o i : Bool × Bool) : Int := if o.1 = i.1 then h2 o.2 i.2 else 0
/-- permutation matrix of the word L = ACT(j), D_j, ACT(j) -/
def lMat (o i : Bool × Bool) : Int := if o = act (wr (act i)) then 1 else 0
def all4 : List (Bool × Bool) := [(false, false), (false, true), (true, false), (true, true)]
def mul (A B : Bool × Bool → Bool × Bool → Int) (o i : Bool × Bool) : Int :=
  (all4.map (fun m => A o m * B m i)).foldl (· + ·) 0

theorem conj_hadamard :
    ∀ o1 o2 i1 i2 : Bool, mul lMat (mul hRail lMat) (o1, o2) (i1, i2) = hBit (o1, o2) (i1, i2) := by decide

#print axioms act_write_act_swaps
#print axioms adds_bit_j_to_bit_k
#print axioms conj_hadamard
