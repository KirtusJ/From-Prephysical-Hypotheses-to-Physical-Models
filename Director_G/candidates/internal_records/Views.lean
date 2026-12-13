import Std

namespace Views

-- Spatial reflection reverses all three horizontal triples simultaneously.
def mirror (v : Nat) := (v%2)*4 + ((v/2)%2)*2 + (v/4)%2
def key (a b c : Nat) := min (64*a+8*b+c) (64*mirror a+8*mirror b+mirror c)
def rev (u : Nat) := key (u%8) ((u/8)%8) (u/64)
def next (p q : Nat) := p ^^^ q ^^^ ((q <<< 1) ||| (q >>> 1))
def envelope (a b : Nat) := key ((a/2)%8) ((b/2)%8) (((next a b)/2)%8)
def free (v : Nat) := (v &&& (v >>> 1)) == 0

-- One edge and its two outer neighbors. A doubly active edge shared
-- by two consecutive rows is an invariant of the update.
def step (p l c r : Bool) := xor p (xor c (l || r))
theorem square : ∀ a b l x y r : Bool,
   (a && b && x && y) =
   (x && y && step a l x y && step b x y r) := by decide

def turn (n : Nat) (pair : Nat × Nat) : Nat × Nat :=
  let (p,q) := pair
  (q, (p ^^^ q ^^^ ((q <<< 1) ||| (q >>> 1) ||| (q <<< (n-1)) ||| (q >>> (n-1)))) % 2^n)

def pairAt (n v : Nat) : Nat → Nat × Nat
  | 0 => (0,v)
  | t+1 => turn n (pairAt n v t)

structure Sample where
  code : Nat
  n : Nat
  seed : Nat
  t : Nat

def check (w : Sample) : Bool :=
  let (a,b) := pairAt w.n w.seed (w.t-1)
  let c := (turn w.n (a,b)).2
  [8,10,12,13,14,15].contains w.n &&
    decide (0 < w.seed ∧ w.seed < 2^w.n ∧ 2 ≤ w.t ∧ w.t ≤ 13) &&
    free w.seed && !(w.seed.testBit 0 && w.seed.testBit (w.n-1)) &&
    (key (a%8) (b%8) (c%8) == w.code)

def archive : List Sample := [
  ⟨0,8,32,2⟩,
  ⟨1,8,16,2⟩,
  ⟨5,8,80,2⟩,
  ⟨10,8,8,2⟩,
  ⟨11,8,16,3⟩,
  ⟨14,8,72,2⟩,
  ⟨15,10,144,3⟩,
  ⟨23,8,18,5⟩,
  ⟨28,8,10,5⟩,
  ⟨42,8,136,2⟩,
  ⟨43,8,21,5⟩,
  ⟨47,8,80,3⟩,
  ⟨56,8,2,5⟩,
  ⟨64,8,72,7⟩,
  ⟨65,8,9,4⟩,
  ⟨68,8,20,7⟩,
  ⟨69,12,264,8⟩,
  ⟨74,8,10,7⟩,
  ⟨75,12,162,9⟩,
  ⟨78,10,144,6⟩,
  ⟨79,10,34,9⟩,
  ⟨86,8,8,3⟩,
  ⟨93,8,1,2⟩,
  ⟨98,10,65,7⟩,
  ⟨99,8,21,8⟩,
  ⟨102,8,1,7⟩,
  ⟨103,10,146,7⟩,
  ⟨106,8,8,8⟩,
  ⟨107,13,336,11⟩,
  ⟨110,10,138,7⟩,
  ⟨111,13,137,10⟩,
  ⟨112,8,72,3⟩,
  ⟨121,8,9,2⟩,
  ⟨130,8,18,4⟩,
  ⟨131,8,10,4⟩,
  ⟨135,8,2,4⟩,
  ⟨136,10,72,7⟩,
  ⟨137,8,40,7⟩,
  ⟨140,10,8,7⟩,
  ⟨141,8,8,7⟩,
  ⟨149,8,136,4⟩,
  ⟨158,8,8,4⟩,
  ⟨168,8,136,5⟩,
  ⟨169,12,33,8⟩,
  ⟨173,8,32,7⟩,
  ⟨186,8,2,2⟩,
  ⟨194,8,81,6⟩,
  ⟨195,8,72,4⟩,
  ⟨198,10,73,7⟩,
  ⟨199,12,288,6⟩,
  ⟨200,8,33,7⟩,
  ⟨201,10,136,10⟩,
  ⟨204,8,21,7⟩,
  ⟨205,12,136,10⟩,
  ⟨212,8,8,6⟩,
  ⟨224,8,72,6⟩,
  ⟨225,8,42,6⟩,
  ⟨228,8,10,6⟩,
  ⟨229,10,138,6⟩,
  ⟨232,8,33,3⟩,
  ⟨233,12,144,5⟩,
  ⟨236,8,1,3⟩,
  ⟨237,8,16,5⟩,
  ⟨242,8,8,5⟩,
  ⟨320,10,69,9⟩,
  ⟨321,13,545,9⟩,
  ⟨325,8,5,4⟩,
  ⟨330,12,272,10⟩,
  ⟨331,12,69,9⟩,
  ⟨334,8,17,4⟩,
  ⟨335,8,1,4⟩,
  ⟨338,8,136,3⟩,
  ⟨345,8,21,6⟩,
  ⟨362,8,16,6⟩,
  ⟨363,10,16,6⟩,
  ⟨367,8,5,9⟩,
  ⟨381,8,5,2⟩,
  ⟨450,8,2,6⟩,
  ⟨451,10,34,6⟩,
  ⟨455,8,34,6⟩,
  ⟨456,8,9,3⟩,
  ⟨457,10,144,5⟩,
  ⟨460,8,1,6⟩,
  ⟨461,8,20,10⟩,
  ⟨464,8,2,3⟩,
  ⟨488,8,5,3⟩,
  ⟨489,14,8360,13⟩,
  ⟨493,8,80,5⟩]

def bits : List Sample → Nat
  | [] => 0
  | w::ws => (1 <<< w.code) ||| bits ws

def mask : Nat := 0x23000001338c000000000000000020008c000204cc23000000000000000000043333001033cc040023004020338c0201cccc2040cc3301008c001080cc23
set_option maxHeartbeats 3000000
set_option maxRecDepth 5000

theorem checked : archive.all check = true ∧ bits archive = mask := by decide

theorem covers : ∀ a b : Fin 32, free (a.val &&& b.val) = true →
    let u := envelope a.val b.val
    mask.testBit u = true ∧ mask.testBit (rev u) = true := by decide

theorem lookup (ws : List Sample) (u : Nat) (h : (bits ws).testBit u = true) :
    ∃ w ∈ ws, w.code = u := by
  induction ws with
  | nil => simp [bits] at h
  | cons w xs ih =>
    rw [bits, Nat.testBit_or, Bool.or_eq_true] at h
    rcases h with one | many
    · rw [Nat.testBit_shiftLeft, Bool.and_eq_true, decide_eq_true_eq,
          Nat.testBit_one_eq_true_iff_self_eq_zero] at one
      exact ⟨w, List.mem_cons_self, by omega⟩
    · obtain ⟨v,hv,e⟩ := ih many
      exact ⟨v, List.mem_cons_of_mem w hv,e⟩

theorem reachable {u : Nat} (h : mask.testBit u = true) :
    ∃ w : Sample, check w = true ∧ w.code = u := by
  rw [← checked.2] at h
  obtain ⟨w,hw,e⟩ := lookup archive u h
  exact ⟨w,List.all_eq_true.mp checked.1 w hw,e⟩

inductive Call where
  | near | far | pass
open Call

def flip : Call → Call
  | near => far
  | far => near
  | pass => pass

-- Every permitted local two-row input has its view and its reversed
-- view realized on small sparse rings within layers 2 through 13.
theorem abstain (o : Nat → Call) (equivariant : ∀ k, o (rev k) = flip (o k))
    (sound : ∀ w, check w = true → o w.code ≠ far)
    (a b : Fin 32) (noSquare : free (a.val &&& b.val) = true) :
    o (envelope a.val b.val) = pass := by
  have good {k : Nat} (h : mask.testBit k = true) : o k ≠ far := by
    obtain ⟨w,hw,e⟩ := reachable h
    exact e ▸ sound w hw
  obtain ⟨p,q⟩ := covers a b noSquare
  have l := good p
  have r := good q
  rw [equivariant] at r
  cases e : o (envelope a.val b.val) <;> simp_all [flip]

#print axioms square
#print axioms checked
#print axioms covers
#print axioms abstain
end Views
