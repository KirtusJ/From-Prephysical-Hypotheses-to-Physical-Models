import Std

namespace Junction

abbrev Row := Int → Bool
def step (p l c r : Bool) := xor p (xor c (l || r))
def law (x : Nat → Row) := ∀ t i, x (t+2) i =
  step (x t i) (x (t+1) (i-1)) (x (t+1) i) (x (t+1) (i+1))

-- For one incoming front, j=0 is its leading bit and j increases back toward its source.
abbrev Age := Fin 8
def tick (u : Age) : Age := ⟨if u.val = 7 then 6 else u.val+1, by split <;> omega⟩
def age : Nat → Age
  | 0 => 0
  | t+1 => tick (age t)

def mask (u : Age) := [0,1,7,21,3,29,11,13][u.val]?.getD 0
def front (u : Age) (b : Bool) (j : Int) :=
  if j < 0 then false else b && (mask u).testBit j.toNat

theorem table : ∀ u : Age, ∀ b : Bool, ∀ j : Fin 5,
    front (tick (tick u)) b j.val =
    step (front u b (j.val-2 : Int)) (front (tick u) b (j.val-2 : Int))
       (front (tick u) b (j.val-1 : Int)) (front (tick u) b j.val) := by decide

theorem advance (u : Age) (b : Bool) (j : Int) (hj : j ≤ 4) :
    front (tick (tick u)) b j =
    step (front u b (j-2)) (front (tick u) b (j-2))
       (front (tick u) b (j-1)) (front (tick u) b j) := by
  by_cases neg : j < 0
  · simp [front, neg, show j-1<0 by omega, show j-2<0 by omega, step]
  · have h := table u b ⟨j.toNat, by omega⟩
    simpa only [Int.toNat_of_nonneg (by omega : 0 ≤ j)] using h

def start (x : Nat → Row) (d : Nat) (b : Bool) :=
  ∀ i : Int, -(d:Int)<i → i≤(d:Int)+4 → x 1 i = (b && decide (i=(d:Int)))

theorem two {motive : Nat → Prop} (zero : motive 0) (one : motive 1)
    (more : ∀ t, motive t → motive (t+1) → motive (t+2)) (t : Nat) : motive t := by
  have both (n : Nat) : motive n ∧ motive (n+1) := by
    induction n with
    | zero => exact ⟨zero,one⟩
    | succ n ih => exact ⟨ih.2,more n ih.1 ih.2⟩
  exact (both t).1

theorem incoming {x : Nat → Row} {d : Nat} {b : Bool}
    (h : law x) (zero : ∀ i, x 0 i = false) (seed : start x d b)
    (t : Nat) (ht : t ≤ d) (i : Int)
    (lo : (t:Int)-d ≤ i) (hi : i ≤ (d:Int)+5-t) :
    x t i = front (age t) b (i+t-d-1) := by
  induction t using two generalizing i with
  | zero => simp [zero, front, age, mask]
  | one =>
    rw [seed i (by omega) (by omega)]
    by_cases lt : i < (d:Int)
    · rw [front, if_pos (by omega)]
      simp [show i≠(d:Int) by omega]
    · have base : ∀ k : Fin 5, ∀ v : Bool,
          (v && decide ((k.val:Int)=0)) = front (age 1) v k.val := by decide
      have u := base ⟨(i+↑(1:Nat)-d-1).toNat, by omega⟩ b
      have eq : decide (i=(d:Int)) = decide (i+↑(1:Nat)-d-1=0) := by
        by_cases e : i=(d:Int) <;> simp [e] <;> omega
      rw [eq]
      simpa only [Int.toNat_of_nonneg (by omega : 0 ≤ i+↑(1:Nat)-d-1)] using u
  | more t ih ih' =>
    rw [h t i, ih (by omega) i (by omega) (by omega),
        ih' (by omega) (i-1) (by omega) (by omega),
        ih' (by omega) i (by omega) (by omega),
        ih' (by omega) (i+1) (by omega) (by omega)]
    let j := i+↑(t+2:Nat)-d-1
    rw [show i+(t:Int)-d-1=j-2 by omega, show i-1+↑(t+1:Nat)-d-1=j-2 by omega,
        show i+↑(t+1:Nat)-d-1=j-1 by omega, show i+1+↑(t+1:Nat)-d-1=j by omega]
    exact (advance (age t) b j (by omega)).symm


def reflect (x : Nat → Row) (t : Nat) (i : Int) := x t (-i)

theorem reflected {x : Nat → Row} (h : law x) : law (reflect x) := by
  intro t i
  simp only [reflect,h t,show -(i-1) = -i+1 by omega,show -(i+1) = -i-1 by omega, step]
  rw [Bool.or_comm]

def evolve (p q : Row) : Nat → Row
  | 0 => p
  | 1 => q
  | t+2 => fun i => step (evolve p q t i) (evolve p q (t+1) (i-1))
        (evolve p q (t+1) i) (evolve p q (t+1) (i+1))

theorem cone {x : Nat → Row} (h : law x) (k : Nat) (p q : Row)
    (hp : ∀ i : Int, -6 ≤ i → i ≤ 6 → x k i = p i)
    (hq : ∀ i : Int, -5 ≤ i → i ≤ 5 → x (k+1) i = q i)
    (t : Nat) (i : Int) (lo : (t:Int)-6 ≤ i) (hi : i ≤ 6-(t:Int)) :
    x (k+t) i = evolve p q t i := by
  induction t using two generalizing i with
  | zero => exact hp i (by omega) (by omega)
  | one => exact hq i (by omega) (by omega)
  | more t ih ih' =>
    rw [show k+(t+2)=k+t+2 by omega, h (k+t) i,
        ih i (by omega) (by omega),show k+t+1=k+(t+1) by omega,
        ih' (i-1) (by omega) (by omega),ih' i (by omega) (by omega),
        ih' (i+1) (by omega) (by omega)]
    rfl

def join (a b : Bool) (u : Age) (m i : Int) :=
  if i < 0 then front u a (-i-m) else front u b (i-m)

set_option maxHeartbeats 10000000 in
set_option maxRecDepth 8000 in
theorem combine : ∀ u : Age, 2 ≤ u.val → ∀ a b : Bool,
    let y := evolve (join a b u 2) (join a b (tick u) 1)
    y 1 (-1) = a ∧ y 1 1 = b ∧ y 2 0 = (a || b) ∧ y 6 0 = (a && b) := by decide


theorem old (k : Nat) (h : 2 ≤ k) : 2 ≤ (age k).val := by
  match k with
  | 0 | 1 => omega
  | t+2 =>
    have test : ∀ u : Age, 2 ≤ (tick (tick u)).val := by decide
    exact test (age t)

-- The two incoming profiles are independently fixed. The outside is unconstrained.
theorem assemble {x : Nat → Row} {d : Nat} {a b : Bool}
    (h : law x) (z : ∀ i, x 0 i = false)
    (left : start (reflect x) d a) (right : start x d b)
    (t : Nat) (ht : t ≤ d) (i : Int) (lo : (t:Int)-d-5 ≤ i) (hi : i ≤ (d:Int)+5-t) :
    x t i = join a b (age t) ((d:Int)-t+1) i := by
  rw [join]
  split
  · have w := incoming (reflected h) (fun k => z (-k)) left t ht (-i) (by omega) (by omega)
    rw [reflect,show - -i=i by omega,show -i+(t:Int)-d-1= -i-((d:Int)-t+1) by omega] at w
    exact w
  · rw [incoming h z right t ht i (by omega) hi,show i+(t:Int)-d-1= i-((d:Int)-t+1) by omega]

theorem gate {x : Nat → Row} {d : Nat} {a b : Bool}
    (h : law x) (z : ∀ i, x 0 i = false) (hd : 3 ≤ d)
    (left : start (reflect x) d a) (right : start x d b) :
    x d (-1) = a ∧ x d 1 = b ∧ x (d+1) 0 = (a || b) ∧ x (d+5) 0 = (a && b) := by
  let k := d-1
  have hk : k+1=d := by omega
  have p (i : Int) (u : -6 ≤ i) (v : i ≤ 6) :
      x k i = join a b (age k) 2 i := by
    rw [assemble h z left right k (by omega) i (by omega) (by omega),
        show (d:Int)-k+1 = 2 by omega]
  have q (i : Int) (u : -5 ≤ i) (v : i ≤ 5) :
      x (k+1) i = join a b (tick (age k)) 1 i := by
    rw [assemble h z left right (k+1) (by omega) i (by omega) (by omega),
        show (d:Int)-↑(k+1:Nat)+1 = 1 by omega]
    rfl
  have e := cone h k _ _ p q
  rw [← hk, show k+1+1=k+2 by omega, show k+1+5=k+6 by omega,
      e 1 (-1) (by omega) (by omega),e 1 1 (by omega) (by omega),
      e 2 0 (by omega) (by omega),e 6 0 (by omega) (by omega)]
  exact combine (age k) (old k (by omega)) a b

#print axioms table
#print axioms incoming
#print axioms cone
#print axioms combine
#print axioms gate

end Junction
