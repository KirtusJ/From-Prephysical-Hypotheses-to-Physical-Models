import SheetRoute

/- Rooted coordinates on the integer cover. All words act on the RIGHT.
   In the finite quotient reduce only the second coordinate modulo m. -/
namespace Atlas
open Route
set_option maxHeartbeats 64000000
set_option maxRecDepth 32768

abbrev W := List Nat
def gate : W := [0,1,2,1,2,0]
def T : W := [0,2,0,2,1,0,2,1]
def A : W := [0,2,0]
def B : W := [0,1,2,0]
def C : W := [0,1,0]
def U : List W := [[], A, B, C]
def D : List W := [[], [0], [2], [2,0]]

-- From the base anchor, the new anchor path and final offset word are
-- concatenated. Each row lists the three colored neighbors.
def neighbors (even : Bool) : List (List W) := [
  [[0], if even then C else A++T++[2,0], [2]],
  [[], C++[0], A++[0]],
  [[2,0], if even then B++T++[2,0] else C++[2], []],
  [[2], if even then B++T++[2] else A++T, C++[2,0]]]

def valid (s i : Nat) : Bool :=
  let x : Pt := (i,0)
  let f := path (3*s) 0 x
  if f gate != x then (f gate).1 != i else
  let r := f T
  let z := U.flatMap fun u => D.map fun d => (f (u++d)).1
  let rows := neighbors (s % 2 == 0)
  (r.1 == i) && (r.2 == 1 || r.2 == -1) &&
  (f (A++A) == x) && (f (B++B) == x) &&
  (f (A++B) == f C) && (f (B++A) == f C) &&
  (f (A++T++A) == f T.reverse) && (f (B++T++B) == f T.reverse) &&
  (U.all fun u => f (u++gate) == f u) &&
  ((List.range 16).all fun j => z.contains j) &&
  (D.zip rows).all fun dr =>
    (List.range 3).all fun c => f (dr.1++[c]) == f (dr.2.getD c [])

def enough (s : Nat) : Bool :=
  ((List.range 16).filter fun i => path (3*s) 0 (i,0) gate == (i,0)).length == 4

theorem tables : ∀ s : Fin 16, enough s.val = true ∧
    ∀ i : Fin 16, valid s.val i.val = true := by
  decide +kernel

-- Read a single bit at initialization. Then update once every frame
-- even though T's physical realization changes. Values are word indices.
def syncBit : W := [0,1,0,1,2,1]
def schedule : List Nat := [0,0,3,1,0,3,3,3,1,1,2,0,1,2,2,2]
def words : List W := [T,T.reverse,[1,0,2,1,0,2,0,2],[2,0,2,0,1,2,0,1]]
def carry (s i : Nat) : Bool :=
  let x : Pt := (i,0)
  let f := path (3*s) 0 x
  if f gate != x then true else
  let b := f syncBit
  let h := if b == x then 1 else 0
  (b.1 != i || b.2 == 0) && (h == s%2) &&
    (List.range 16).all fun j =>
      let w := words.getD (schedule.getD ((h+j)%16) 0) []
      let r := path (3*(s+j)) 0 x
      r w == f T && r w.reverse == f T.reverse

theorem stablePorts : ∀ s : Fin 16, ∀ i : Fin 16, carry s.val i.val = true := by
  decide +kernel

#print axioms stablePorts

-- A direction can be reversed by a right word. Left multiplication still
-- preserves every ordered slot, without commuting two arbitrary factors.
section
variable {G I X : Type} (mul : G → G → G)
    (assoc : ∀ a b c, mul (mul a b) c = mul a (mul b c))
    (inv : G → G)
    (cancel : ∀ a b, mul (inv a) (mul a b) = b)

include assoc cancel in
theorem tied (b : G → I → X) (g h : G)
    (tie : ∀ w d, b (mul g w) d = b (mul h w) d) :
    ∀ y d, b (mul (mul h (inv g)) y) d = b y d := by
  intro y d
  rw [assoc, ← tie (mul (inv g) y) d]
  have aux : ∀ a z, mul a (mul (inv a) z) = z := by
    intro a z
    have q := cancel (inv a) (mul a (mul (inv a) z))
    rw [cancel a] at q
    exact q.symm.trans (cancel (inv a) z)
  rw [aux g y]

include assoc in
theorem symmetric (b : G → I → X) (k g : G)
    (preserve : ∀ y d, b (mul k y) d = b y d) :
    ∀ w d, b (mul (mul k g) w) d = b (mul g w) d := by
  intro w d
  rw [assoc, preserve]

end
-- After markers stabilize, measure j along one destination block in
-- destination rest coordinates. Two one-bit physical lanes give one
-- space-time step (j,t) -> (j+1,t+2). No hypotheses before s.
section
variable (s p : Nat) (emit : Nat → Nat → Prop) (matched : Nat → Prop)

theorem nextMeeting (a b t p : Int) (hp : 0 < p) :
    ∃ u k : Int, t ≤ u ∧ u < t+p ∧ u-a = b+p*k := by
  let r := (a+b-t) % p
  have h : 0 ≤ r := Int.emod_nonneg _ (by omega)
  have h' : r < p := Int.emod_lt_of_pos _ hp
  have eq : r + p * ((a+b-t)/p) = a+b-t := Int.emod_add_ediv _ _
  refine ⟨t+r, -((a+b-t)/p), by omega, by omega, ?_⟩
  rw [Int.mul_neg]
  omega

theorem stride (j t k : Int) :
    (t+2*k)-(j+k) = (t-j)+k ∧ (t+2*k+1)-(j+k+1) = (t-j)+k := by
  omega

-- Necessity and sufficiency exclude residual false pulses on this block.
theorem diagonal
    (launch : ∀ t, s ≤ t → (emit t 0 ↔ matched t))
    (move : ∀ t j, s ≤ t → j+1 < p → (emit (t+2) (j+1) ↔ emit t j))
    (v j : Nat) (ready : s ≤ v) (inside : j < p) :
    emit (v+2*j) j ↔ matched v := by
  induction j with
  | zero => simpa using launch v ready
  | succ j ih =>
    rw [show v+2*(j+1) = v+2*j+2 by omega, move (v+2*j) j (by omega) inside]
    exact ih (by omega)

theorem overwritten {X : Type}
    (launch : ∀ t, s ≤ t → (emit t 0 ↔ matched t))
    (move : ∀ t j, s ≤ t → j+1 < p → (emit (t+2) (j+1) ↔ emit t j))
    (period : ∃ v, s ≤ v ∧ v < s+p ∧ matched v)
    (src buf : Nat → Nat → X) (target : Nat → X)
    (sample : ∀ v j, s ≤ v → matched v → j < p → src (v+2*j) j = target j)
    (write : ∀ t j, (emit t j → buf (t+1) j = src t j) ∧
                       (¬emit t j → buf (t+1) j = buf t j))
    (t j : Nat) (inside : j < p) (late : s+3*p ≤ t) :
    buf t j = target j := by
  obtain ⟨v,hv,hi,yes⟩ := period
  have steady : ∀ u, buf (v+2*j+1+u) j = target j := by
    intro u
    induction u with
    | zero =>
      have e := (diagonal s p emit matched launch move v j hv inside).mpr yes
      exact ((write (v+2*j) j).1 e).trans (sample v j hv yes inside)
    | succ u ih =>
      let w := v+1+u
      have hw : s ≤ w := by unfold w; omega
      rw [show v+2*j+1+u.succ = w+2*j+1 by unfold w; omega]
      by_cases e : emit (w+2*j) j
      · have h := (diagonal s p emit matched launch move w j hw inside).mp e
        exact ((write (w+2*j) j).1 e).trans (sample w j hw h inside)
      · rw [(write (w+2*j) j).2 e, show w+2*j = v+2*j+1+u by unfold w; omega]
        exact ih
  rw [show t = v+2*j+1+(t-(v+2*j+1)) by omega]
  apply steady
end

#print axioms nextMeeting
#print axioms stride
#print axioms diagonal
#print axioms overwritten
#print axioms tables
#print axioms tied
#print axioms symmetric
end Atlas
