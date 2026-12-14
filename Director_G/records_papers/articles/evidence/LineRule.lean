import Counterfactual

/- A line is a pair of consecutive rows at each integer site.
   Only the finite certificates use a periodic representation. -/
namespace InfiniteFilm
open Counterfactual
set_option maxHeartbeats 20000000
set_option maxRecDepth 16384

abbrev Line := Int → Bool × Bool
def tick (p : Line) : Line := fun x =>
  ((p x).2, xor (xor (p x).1 (p x).2) ((p (x-1)).2 || (p (x+1)).2))
def run (p : Line) : Nat → Line
  | 0 => p
  | n+1 => tick (run p n)
def move (p : Line) (j : Int) : Line := fun x => p (x+j)
def cut (c : Int) (u v : Line) : Line := fun x => if x ≤ c then u x else v x

theorem localCone {p q : Line} (t : Nat) (x : Int)
    (h : ∀ i, x-t ≤ i → i ≤ x+t → p i = q i) : run p t x = run q t x := by
  induction t generalizing x with
  | zero => exact h x (by omega) (by omega)
  | succ t ih =>
    have k (y : Int) (r : x-1 ≤ y) (s : y ≤ x+1) : run p t y = run q t y :=
      ih y (by intro j a b; apply h <;> omega)
    simp only [run,tick,k x (by omega) (by omega),k (x-1) (by omega) (by omega),
      k (x+1) (by omega) (by omega)]

theorem splitBlock (p q : Line) (c : Int)
    (h : ∀ x, c-12 ≤ x → x ≤ c+12 → p x = q x) :
    run (cut c p q) 12 = cut c (run p 12) (run q 12) := by
  funext x
  unfold cut
  split
  · apply localCone
    intro i lo hi
    split
    · rfl
    · exact (h i (by omega) (by omega)).symm
  · apply localCone
    intro i lo hi
    split
    · exact h i (by omega) (by omega)
    · rfl

theorem addRun (p : Line) (a b : Nat) : run p (a+b) = run (run p a) b := by
  induction b with
  | zero => rfl
  | succ b ih => rw [Nat.add_succ,run,run,ih]

theorem moved (p : Line) (j : Int) (t : Nat) : run (move p j) t = move (run p t) j := by
  induction t with
  | zero => rfl
  | succ n ih =>
    rw [run,ih,run]
    funext x
    simp only [move,tick,show x-1+j = x+j-1 by omega,show x+1+j = x+j+1 by omega]

def idx (x : Int) : Nat := ((x+1200)%2400).toNat
def bits (p : Pair) (j : Nat) : Bool × Bool := (p.1.testBit j,p.2.testBit j)
def tile (p : Pair) : Line := fun x => bits p (idx x)
def G := tile background
def paper (p : Pair) : Line := fun x =>
  if -500 ≤ x ∧ x ≤ 500 then tile p x else G x
def fits (p : Pair) : Prop :=
  window p 0 700 = window background 0 700 ∧ window p 1701 699 = window background 1701 699
instance (p) : Decidable (fits p) := by unfold fits; infer_instance

theorem win {p q : Pair} {a b : Nat} (h : window p a b = window q a b)
    (j : Nat) (lo : a ≤ j) (hi : j < a+b) : bits p j = bits q j := by
  have eq := congrArg (fun v : Pair => bits v (j-a)) h
  simp only [bits,window,Nat.testBit_mod_two_pow,Nat.testBit_shiftRight,
    show j-a < b by omega,decide_true,Bool.true_and,show a+(j-a)=j by omega] at eq
  exact eq

theorem tiled (p : Pair) (n : Nat) : run (tile p) n = tile (evolve p n) := by
  induction n with
  | zero => rfl
  | succ n ih =>
    rw [run,ih,evolve]
    funext x
    have hin : idx x < 2400 := by unfold idx; omega
    have hleft : idx (x-1) = (if idx x=0 then 2399 else idx x-1) := by
      unfold idx
      split <;> omega
    have hright : idx (x+1) = (if idx x=2399 then 0 else idx x+1) := by
      unfold idx
      split <;> omega
    simp only [tick,tile,bits,step,siteLaw _ _ _ hin,hleft,hright]

theorem gshift (x : Int) : G (x+6) = G x := by
  have eq : window background 6 2394 = window background 0 2394 := by decide +kernel
  have wrap : window background 0 6 = window background 2394 6 := by decide +kernel
  have shift {a b n : Nat} (h : window background a n = window background b n)
      {k : Nat} (hk : k < n) : bits background (a+k) = bits background (b+k) := by
    have e := congrArg (fun v : Pair => bits v k) h
    simpa only [bits,window,Nat.testBit_mod_two_pow,Nat.testBit_shiftRight,hk,
      decide_true,Bool.true_and] using e
  change bits background (idx (x+6)) = bits background (idx x)
  by_cases hb : idx x < 2394
  · rw [show idx (x+6)=6+idx x by unfold idx at *; omega]
    simpa using shift eq hb
  · have tt : idx (x+6)<6 := by unfold idx at *; omega
    simpa only [Nat.zero_add,show 2394+idx (x+6)=idx x by unfold idx at *; omega] using shift wrap tt

theorem phase (x : Int) (k : Nat) : G (x+6*k) = G x := by
  induction k with
  | zero => simp
  | succ k ih => rw [show x+6*((k.succ:Nat):Int)=x+6*k+6 by omega,gshift,ih]

theorem backgroundRun : run G 6 = G := by
  unfold G
  rw [tiled,show evolve background 6 = background by decide +kernel]

theorem tileOn {p : Pair} (fit : fits p) (x : Int) (lo : -1800 ≤ x) (hi : x ≤ 1800) :
    paper p x = tile p x := by
  unfold paper
  split
  · rfl
  · change bits background (idx x) = bits p (idx x)
    symm
    by_cases a : idx x < 700
    · exact win fit.1 _ (by omega) a
    · exact win fit.2 _ (by unfold idx at *; omega) (by unfold idx at *; omega)

theorem bridge {p : Pair} (fit : fits p) (n : Nat) (hn : n ≤ 600)
    (x : Int) (lo : -1200 ≤ x) (hi : x < 1200) :
    run (paper p) n x = tile (evolve p n) x := by
  rw [← tiled]
  exact localCone _ _ (fun i _ _ => tileOn fit i (by omega) (by omega))

theorem far (p : Pair) (n : Nat) (hn : n ≤ 600) (x : Int) (h : x < -1200 ∨ 1200 ≤ x) :
    run (paper p) n x = run G n x := by
  apply localCone
  intro j lo hi
  rw [paper,if_neg (by omega)]

theorem quiet (t : Nat) : run G (6*t)=G := by
  induction t with
  | zero => rfl
  | succ t ih => rw [Nat.mul_succ,addRun,ih,backgroundRun]

theorem farEq {p q : Pair} (n : Nat) (hn : n ≤ 600)
    (x : Int) (h : x < -1200 ∨ 1200 ≤ x) :
    run (paper p) n x = run (paper q) n x :=
  (far p n hn x h).trans (far q n hn x h).symm

theorem sameRegion {p q : Pair} {c m : Nat} (h : agree c m p q = true)
    (t : Nat) (ht : t ≤ m) (i : Nat) (hi : c ≤ i) :
    (evolve p t).1.testBit i = (evolve q t).1.testBit i := by
  induction m generalizing p q t with
  | zero =>
    have z : t=0 := by omega
    subst t
    simp only [agree,Bool.and_eq_true,beq_iff_eq] at h
    have e := congrArg (fun a : Nat => a.testBit (i-c)) h.1
    simpa only [Nat.testBit_shiftRight,show c+(i-c)=i by omega] using e
  | succ m ih =>
    simp only [agree,Bool.and_eq_true,beq_iff_eq] at h
    cases t with
    | zero =>
      have e := congrArg (fun a : Nat => a.testBit (i-c)) h.1
      simpa only [Nat.testBit_shiftRight,show c+(i-c)=i by omega] using e
    | succ t =>
      have e (r : Pair) (n : Nat) : evolve r (n+1) = evolve (step r) n := by
        induction n with
        | zero => rfl
        | succ j hj => rw [evolve,hj]; rfl
      rw [e,e]
      exact ih h.2 _ (by omega)

def visible (p q : Line) : Prop :=
  ∀ (t : Nat) (x : Int), (if t<30 then 5 else -13) ≤ x →
    (run p t x).1 = (run q t x).1

theorem seen {p q : Pair} (hp : fits p) (hq : fits q) (m : Nat) (hm : m+30 ≤ 600)
    (h1 : agree 1205 29 p q = true)
    (h2 : agree 1187 m (evolve p 30) (evolve q 30) = true)
    (t : Nat) (ht : t ≤ m+30) (x : Int) (hx : (if t<30 then 5 else -13) ≤ x) :
    (run (paper p) t x).1 = (run (paper q) t x).1 := by
  by_cases z : x < 1200
  · have lo : -1200 ≤ x := by split at hx <;> omega
    rw [bridge hp t (by omega) x lo z,bridge hq t (by omega) x lo z]
    by_cases k : t<30
    · rw [if_pos k] at hx
      exact sameRegion h1 t (by omega) (idx x) (by unfold idx; omega)
    · rw [if_neg k] at hx
      have e (r : Pair) (n : Nat) : evolve r (30+n) = evolve (evolve r 30) n := by
        induction n with
        | zero => rfl
        | succ n ih => rw [Nat.add_succ,evolve,ih]; rfl
      have g := sameRegion h2 (t-30) (by omega) (idx x) (by unfold idx; omega)
      rw [← e,← e,show 30+(t-30)=t by omega] at g
      exact g
  · rw [farEq (q:=q) t (by omega) x (by omega)]

-- A single finite test on a length-2400 pair supplies equality on any subinterval.
def slice (u v : Pair) (a b : Nat) := window u a (b-a) = window v a (b-a)
instance (u v a b) : Decidable (slice u v a b) := by unfold slice; infer_instance

theorem inSlice {u v : Pair} {a b : Nat} (h : slice u v a b)
    (x : Int) (lo : -1200 ≤ x) (hi : x < 1200) (l : a ≤ x+1200) (r : x+1200 < b) :
    tile u x = tile v x := by
  exact win h (idx x) (by unfold idx; omega) (by unfold idx; omega)

def gap (c : Int) (p q : Line) : Prop :=
  (∀ i, c-12 ≤ i → p i = G i) ∧ (∀ i, i ≤ c+12 → q i = G i)

-- Fixed split. The part on the left goes six sites left each block.
-- The rest need only stay clear of the split on its left edge.
theorem splice (c : Int) (p q : Line) (g : gap c p q) :
    run (cut c p q) 12 = cut c (run p 12) (run q 12) :=
  splitBlock _ _ _ (fun i l h => (g.1 i l).trans (g.2 i h).symm)

def state (p m r : Line) (c : Int) (k : Nat) : Line :=
  cut c (move p (6*k)) (cut 210 m (move r (-(12*k))))

structure Parts (p m r : Line) (c : Int) : Prop where
  sep : c ≤ -13
  l : ∀ i, c-12 ≤ i → p i = G i
  ml : ∀ i, i ≤ c+12 → m i = G i
  mr : ∀ i, 198 ≤ i → m i = G i
  rgt : ∀ i, i ≤ 222 → r i = G i
  sl : run p 12 = move p 6
  mid : run m 12 = m
  sr : run r 12 = move r (-12)

theorem blocks {p m r : Line} {c : Int} (a : Parts p m r c) (k : Nat) :
    run (cut c p (cut 210 m r)) (12*k) = state p m r c k := by
  induction k with
  | zero =>
    simp [state,show ∀ q, move q 0 = q by intro q;funext i;simp [move],run]
  | succ k ih =>
    have lt := a.sep
    have s : gap c (move p (6*k)) (cut 210 m (move r (-(12*k)))) := by
      constructor
      · intro i h
        rw [move,a.l _ (by omega),phase]
      · intro i h
        rw [cut,if_pos (by omega),a.ml _ h]
    have t : gap 210 m (move r (-(12*k))) := by
      refine ⟨a.mr,?_⟩
      intro i h
      rw [move,a.rgt _ (by omega)]
      have b := phase (i + -(12*k)) (2*k)
      rw [show i + -(12*(k:Int)) + 6*((2*k:Nat):Int) = i by omega] at b
      exact b.symm
    rw [Nat.mul_succ,addRun,ih,state,splice _ _ _ s,splice _ _ _ t,
      moved,moved,a.sl,a.mid,a.sr,state]
    have eq1 : move (move p 6) (6*k) = move p (6*((k+1:Nat):Int)) := by
      funext i; unfold move; congr 1;omega
    have eq2 : move (move r (-12)) (-(12*k)) = move r (-(12*((k+1:Nat):Int))) := by
      funext i; unfold move; congr 1;omega
    rw [eq1,eq2]

theorem forever {p q m r : Line} {c : Int} (a : Parts p m r c) (b : Parts q m r c)
    (n : Nat) (x : Int) (hx : -13 ≤ x) :
    run (cut c p (cut 210 m r)) n x = run (cut c q (cut 210 m r)) n x := by
  have h := a.sep
  rw [← Nat.div_add_mod n 12,addRun,addRun,blocks a,blocks b]
  apply localCone
  intro i lo _
  unfold state cut
  split
  · rw [move,move,a.l _ (by omega),b.l _ (by omega)]
  · rfl
#print axioms localCone
#print axioms splitBlock
#print axioms tiled
#print axioms bridge
#print axioms seen
#print axioms blocks
#print axioms forever
end InfiniteFilm
