import Std

namespace Wake
set_option maxHeartbeats 4000000
set_option maxRecDepth 8000

abbrev Row := Int → Bool
def step (p l c r : Bool) := xor p (xor c (l || r))
def law (x : Nat → Row) := ∀ t i, x (t+2) i =
  step (x t i) (x (t+1) (i-1)) (x (t+1) i) (x (t+1) (i+1))

-- Age is measured from a unit-speed front. A pulse has a special central column.
def tailBit (x a : Int) : Bool :=
  decide (0 < a) && (if x % 2 = 0 then decide (1 ≤ a % 6 ∧ a % 6 ≤ 4)
                     else decide (a % 3 = 1))
def single (t x : Int) : Bool :=
  if x = 0 then decide (0 < t ∧ (t % 6 = 1 ∨ t % 6 = 2 ∨ t % 6 = 3 ∨ t % 6 = 5))
  else tailBit x (t - max x (-x))
theorem period (t x : Int) (h : max x (-x) < t) :
    single (t+6) x = single t x := by
  simp only [single, tailBit, show (t+6)%6=t%6 by omega,
    show (t+6-max x (-x))%6=(t-max x (-x))%6 by omega,
    show (t+6-max x (-x))%3=(t-max x (-x))%3 by omega,
    show 0<t+6 by omega,show 0<t by omega,show 0<t+6-max x (-x) by omega,
    show 0<t-max x (-x) by omega]
theorem small (t : Int) (t0 : 0 ≤ t) (x : Int) (x0 : 0 ≤ x) (x1 : x ≤ 1) :
    single (t+2) x = step (single t x) (single (t+1) (x-1))
      (single (t+1) x) (single (t+1) (x+1)) := by
  by_cases lt : t < 8
  · have tab : ∀ i : Fin 8, ∀ j : Fin 2,
        let v := (i.val : Int)
        let w := (j.val : Int)
        single (v+2) w = step (single v w) (single (v+1) (w-1))
          (single (v+1) w) (single (v+1) (w+1)) := by decide
    have a := tab ⟨t.toNat,by omega⟩ ⟨x.toNat,by omega⟩
    simpa only [Int.toNat_of_nonneg t0, Int.toNat_of_nonneg x0] using a
  · have e := small (t-6) (by omega) x x0 x1
    rw [show t+2=t-6+2+6 by omega, show t+1=t-6+1+6 by omega,
       period _ x (by omega),period _ (x-1) (by omega),period _ x (by omega),
       period _ (x+1) (by omega)]
    rw [← period (t-6) x (by omega),show t-6+6=t by omega] at e
    exact e
termination_by t.toNat
decreasing_by omega

theorem sweep (x a : Int) :
    tailBit x (a+2) = step (tailBit x a) (tailBit (x-1) (a+2))
      (tailBit x (a+1)) (tailBit (x+1) a) := by
  let b := if a < -1 then -2 else if a ≤ 0 then a else (a-1)%6+1
  let y := x%2
  have eq (i j : Int) (hj : 0 ≤ j) (hk : j ≤ 2) :
      tailBit (x+i) (a+j) = tailBit (y+i) (b+j) := by
    by_cases h : a < -1
    · simp [tailBit,show ¬ 0 < a+j by omega,show ¬ 0 < b+j by unfold b;omega]
    · simp only [tailBit, show (x+i)%2=(y+i)%2 by unfold y;omega,
        show (a+j)%6=(b+j)%6 by unfold b;repeat' split <;> omega,
        show (a+j)%3=(b+j)%3 by unfold b;repeat' split <;> omega,
        show (0<a+j)=(0<b+j) by apply propext;unfold b;repeat' split <;> omega]
  have tab : ∀ i : Fin 2, ∀ j : Fin 9,
        let u := (i.val : Int)
        let v := (j.val : Int)-2
        tailBit u (v+2) = step (tailBit u v) (tailBit (u-1) (v+2))
          (tailBit u (v+1)) (tailBit (u+1) v) := by decide
  have q := tab ⟨y.toNat,by unfold y;omega⟩ ⟨(b+2).toNat,by unfold b;repeat' split <;> omega⟩
  simp only [Int.toNat_of_nonneg (by unfold y; omega : 0 ≤ y),
    Int.toNat_of_nonneg (by unfold b;repeat' split <;> omega : 0 ≤ b+2),Int.add_sub_cancel] at q
  have a0 := eq 0 0 (by decide) (by decide)
  have a1 := eq 0 1 (by decide) (by decide)
  have a2 := eq 0 2 (by decide) (by decide)
  have l := eq (-1) 2 (by decide) (by decide)
  have r := eq 1 0 (by decide) (by decide)
  simp only [Int.add_zero,← Int.sub_eq_add_neg] at a0 a1 a2 l r
  rw [a2,a0,l,a1,r]
  exact q

theorem solo (t x : Int) (ht : 0 ≤ t) :
    single (t+2) x = step (single t x) (single (t+1) (x-1))
      (single (t+1) x) (single (t+1) (x+1)) := by
  have pos (j : Int) (ge : 0 ≤ j) :
      single (t+2) j = step (single t j) (single (t+1) (j-1))
        (single (t+1) j) (single (t+1) (j+1)) := by
    by_cases high : 1 < j
    · simp only [single, if_neg (by omega : j≠0), if_neg (by omega : j-1≠0),
        if_neg (by omega : j+1≠0),Int.max_eq_left (by omega : -j ≤ j),
        Int.max_eq_left (by omega : -(j-1) ≤ j-1), Int.max_eq_left (by omega : -(j+1) ≤ j+1),
        show t+2-j=t-j+2 by omega,show t+1-(j-1)=t-j+2 by omega,
        show t+1-j=t-j+1 by omega,show t+1-(j+1)=t-j by omega]
      exact sweep j (t-j)
    · exact small t ht j ge (by omega)
  by_cases h : 0 ≤ x
  · exact pos x h
  · have sym (a b : Int) : single a (-b) = single a b := by
      simp only [single, tailBit, show (-b=0)=(b=0) by apply propext; omega, Int.neg_neg,
        show (-b)%2=b%2 by omega,show max (-b) b = max b (-b) by omega]
    have e := pos (-x) (by omega)
    rw [show -x-1= -(x+1) by omega,show -x+1= -(x-1) by omega,
      sym,sym,sym,sym,sym,step,Bool.or_comm] at e
    exact e

-- Measured from a seed, fold an odd gap at the half-integer midpoint.
def half (L t x : Int) := if 6*L ≤ t+2*x then decide (t%2=1) else single t x
def edge (r z : Int) : Bool :=
  if z ≥ 0 then decide (z%2=1) else
    (decide (0 < z+3*r) &&
      if r%2=0 then decide (1≤z%6 ∧ z%6≤4) else decide (z%3=1))
theorem edge_eq (L t x : Int) (pos : 0 < x) :
    half L t x = edge (2*L-x) (t+2*x-6*L) := by
  unfold half edge
  by_cases h : 6*L ≤ t+2*x
  · rw [if_pos h,if_pos (by omega),show (t+2*x-6*L)%2=t%2 by omega]
  rw [if_neg h,if_neg (by omega), single, if_neg (by omega), tailBit,
    Int.max_eq_left (by omega : -x≤x), show t+2*x-6*L+3*(2*L-x)=t-x by omega,
    show (2*L-x)%2=x%2 by omega,show (t+2*x-6*L)%3=(t-x)%3 by omega]
  split
  · rw [show (t+2*x-6*L)%6=(t-x)%6 by omega]
  · rfl

abbrev edgeLaw (r z : Int) (wall : Bool) :=
  edge r (z+2) = step (edge r z) (edge (r+1) (z-1))
    (edge r (z+1)) (if wall then edge r (z+1) else edge (r-1) (z+3))

theorem meet (r z : Int) (w : Bool) (r0 : 0 ≤ r) (hz : -3 ≤ z) (hz' : z ≤ 0)
    (hw : w = true → r ≤ 1) (hi : w = false → 1 ≤ r) : edgeLaw r z w := by
  let b := if r ≤ 1 then r else 2+r%2
  have rep (i j : Int) (lo : -1 ≤ i) (li : i ≤ 1) (hj : -1 ≤ j)
      (hh : i = -1 → j=3) : edge (r+i) (z+j) = edge (b+i) (z+j) := by
    unfold edge
    simp only [show (r+i)%2=(b+i)%2 by unfold b;split <;> omega,
        show (0<z+j+3*(r+i))=(0<z+j+3*(b+i)) by apply propext;unfold b;split <;> omega]
  have tab : ∀ i : Fin 4, ∀ j : Fin 4, ∀ u : Bool, (u=true → i.val ≤ 1) →
      (u=false → 1 ≤ i.val) → edgeLaw i.val ((j.val:Int)-3) u := by decide
  have h := tab ⟨b.toNat,by unfold b;split <;> omega⟩ ⟨(z+3).toNat,by omega⟩ w
    (by intro hw'; specialize hw hw';change b.toNat ≤ 1;unfold b;split <;> omega)
    (by intro hi'; specialize hi hi';change 1 ≤ b.toNat;unfold b;split <;> omega)
  simp only [Int.toNat_of_nonneg (by unfold b;split <;> omega : 0≤b),
    Int.toNat_of_nonneg (by omega : 0≤z+3), Int.add_sub_cancel] at h
  have v (j : Int) (hc : -1 ≤ j) := rep 0 j (by decide) (by decide) hc (by omega)
  have l := rep 1 (-1) (by decide) (by decide) (by decide) (by decide)
  have u := rep (-1) 3 (by decide) (by decide) (by decide) (by decide)
  have f := v 0 (by decide)
  simp only [Int.add_zero,← Int.sub_eq_add_neg] at v l u f
  unfold edgeLaw
  rw [v 2 (by decide),f,l,v 1 (by decide),u]
  exact h

theorem localFold (L h t x : Int) (ht : 0 ≤ t) (safe : t+2 ≤ 6*L-5)
    (hh : 2*L-1 ≤ h) (hh' : h ≤ 2*L) (hx : x ≤ h) :
    half L (t+2) x = step (half L t x) (half L (t+1) (x-1)) (half L (t+1) x)
      (half L (t+1) (if x=h then x else x+1)) := by
  by_cases early : t+2*x+3 < 6*L
  · have endVal : single (t+1) (if x=h then x else x+1) = single (t+1) (x+1) := by
      split
      · simp [single,tailBit,show x≠0 by omega,show x+1≠0 by omega,
          show ¬0<t+1-max x (-x) by omega,show ¬0<t+1-max (x+1) (-(x+1)) by omega]
      · rfl
    unfold half
    rw [if_neg (by omega),if_neg (by omega),if_neg (by omega),if_neg (by omega),
        if_neg (by split <;> omega),endVal]
    exact solo t x ht
  by_cases late : 6*L+1 ≤ t+2*x
  · unfold half
    rw [if_pos (by omega),if_pos (by omega),if_pos (by omega),if_pos (by omega),
        if_pos (by split <;> omega),show (t+2)%2=t%2 by omega]
    cases decide ((t+1)%2=1) <;> cases decide (t%2=1) <;> rfl
  let z := t+2*x-6*L
  let r := 2*L-x
  have e := meet r z (decide (x=h)) (by unfold r;omega) (by unfold z;omega)
    (by unfold z;omega) (by simp;unfold r;omega) (by simp;unfold r;omega)
  rw [edge_eq L _ x (by omega),edge_eq L _ x (by omega),edge_eq L _ (x-1) (by omega),
      edge_eq L _ x (by omega),show t+2+2*x-6*L=z+2 by unfold z;omega,
      show 2*L-(x-1)=r+1 by unfold r;omega,show t+1+2*(x-1)-6*L=z-1 by unfold z;omega,
      show t+1+2*x-6*L=z+1 by unfold z;omega]
  unfold edgeLaw at e
  by_cases endpt : x=h
  · rw [if_pos endpt,edge_eq L _ x (by omega),show t+1+2*x-6*L=z+1 by unfold z;omega]
    rw [if_pos (by simp [endpt])] at e
    exact e
  · rw [if_neg endpt,edge_eq L _ (x+1) (by omega),show 2*L-(x+1)=r-1 by unfold r;omega,
        show t+1+2*(x+1)-6*L=z+3 by unfold z;omega]
    rw [if_neg (by simp [endpt])] at e
    exact e

def shift (p D : Int) (q : Bool) (i : Int) :=
  if q then min (i-p) (D-i) else i-p
def pulse (k p : Int) (q : Bool) (t i : Int) :=
  if q then half (k-p/3) t (shift p (4*k) q i) else single t (i-p)
def seed (k p : Int) (q : Bool) (i : Int) :=
  decide (i=p) || (q && decide (i=4*k))

theorem two {motive : Nat → Prop} (zero : motive 0) (one : motive 1)
    (more : ∀ t, motive t → motive (t+1) → motive (t+2)) (t : Nat) : motive t := by
  have both (n : Nat) : motive n ∧ motive (n+1) := by
    induction n with
    | zero => exact ⟨zero,one⟩
    | succ n ih => exact ⟨ih.2,more n ih.1 ih.2⟩
  exact (both t).1

theorem exactProfile {x : Nat → Row} {k p : Int} {q : Bool}
    (hk : k ≥ 8) (hp : p=3 ∨ p= -3) (lawx : law x)
    (blank : ∀ i, x 0 i=false) (init : ∀ i, x 1 i=seed k p q i)
    (t : Nat) (ht : (t:Int) ≤ 6*k-11) (i : Int) : x t i = pulse k p q t i := by
  induction t using two generalizing i with
  | zero =>
    rw [blank]
    cases q <;> simp [pulse,half,shift,single,tailBit] <;> intros <;> omega
  | one =>
    rw [init]
    have first (j : Int) : single 1 j = decide (j=0) := by
      by_cases eq : j=0
      · subst j;decide
      · simp [single,eq,tailBit,show ¬0<1-max j (-j) by omega]
    cases q
    · simp only [pulse,seed, show ((1:Nat):Int)=1 by rfl, Bool.false_eq_true, if_false,
        Bool.false_and,Bool.or_false,first,show (i-p=0)=(i=p) by apply propext;omega]
    · simp only [pulse,seed,shift,show ((1:Nat):Int)=1 by rfl,if_true,Bool.true_and,half,
        if_neg (show ¬6*(k-p/3) ≤ 1+2*min (i-p) (4*k-i) by omega), first]
      apply Bool.eq_iff_iff.mpr
      simp only [Bool.or_eq_true,decide_eq_true_eq]
      omega
  | more t ih ih' =>
    rw [lawx,ih (by omega),ih' (by omega) (i-1),ih' (by omega) i,ih' (by omega) (i+1)]
    cases q
    · simp only [pulse, Bool.false_eq_true, if_false,Int.natCast_add,
        show i-1-p=i-p-1 by omega,show i+1-p=i-p+1 by omega]
      exact (solo t (i-p) (by omega)).symm
    · let h := (4*k-p-1)/2
      let u := min (i-p) (4*k-i)
      have c := localFold (k-p/3) h t u (by omega) (by omega)
        (by unfold h;omega) (by unfold h;omega) (by unfold h u;omega)
      simp only [pulse,shift,if_true,Int.natCast_add]
      by_cases side : i-p ≤ 4*k-i
      · rw [show min (i-1-p) (4*k-(i-1))=u-1 by unfold u;omega,
          show min (i+1-p) (4*k-(i+1))=(if u=h then u else u+1) by unfold u h;split <;> omega]
        exact c.symm
      · rw [show min (i+1-p) (4*k-(i+1))=u-1 by unfold u;omega,
          show min (i-1-p) (4*k-(i-1))=(if u=h then u else u+1) by unfold u h;split <;> omega]
        rw [step,Bool.or_comm]
        exact c.symm

-- At the two decisive rows the k-dependence disappears.
def cut (p : Int) (q : Bool) (d i : Int) :=
  if q && decide (12 ≤ d+2*i) then decide (d%2=1) else single (18+d) (i-p)
theorem freeze {k p s d i : Int} (hk : 8≤k) (hp : p=3 ∨ p= -3)
    (hs : s=6*k-12) (hd : 0≤d) (lo : -10 ≤ i) (hi : i ≤ 10) (q : Bool) :
    pulse k p q (s+d) i = cut p q d i := by
  have same : single (s+d) (i-p) = single (18+d) (i-p) := by
    simp only [single,tailBit,show 0<s+d by omega, show 0<18+d by omega,
      show 0<s+d-max (i-p) (-(i-p)) by omega,show 0<18+d-max (i-p) (-(i-p)) by omega,
      show (s+d)%6=(18+d)%6 by omega,show (s+d-max (i-p) (-(i-p)))%6=(18+d-max (i-p) (-(i-p)))%6 by omega,
      show (s+d-max (i-p) (-(i-p)))%3=(18+d-max (i-p) (-(i-p)))%3 by omega]
  cases q
  · exact same
  · simp only [pulse,shift,if_true,show min (i-p) (4*k-i)=i-p by omega,
      cut,half,Bool.true_and,decide_eq_true_eq,show (s+d)%2=d%2 by omega,
      show (6*(k-p/3) ≤ s+d+2*(i-p))=(12 ≤ d+2*i) by apply propext;omega,same]

theorem factor : ∀ d : Fin 2, ∀ j : Fin 21, ∀ q : Bool, ∀ a : Bool,
    let i := (j.val:Int)-10
    let b := (d.val:Int)
    let p : Int := if a then 3 else -3
    (xor (cut 3 q b i) (cut (-3) q b i) = decide (max i (-i) = 2-b)) ∧
    (i ≤ 5 → cut p true b i = cut p false b i) := by decide

def evolve (p q : Row) : Nat → Row
  | 0 => p
  | 1 => q
  | t+2 => fun i => step (evolve p q t i) (evolve p q (t+1) (i-1))
        (evolve p q (t+1) i) (evolve p q (t+1) (i+1))

theorem cone {x : Nat → Row} (h : law x) (k : Nat) (p q : Row)
    (hp : ∀ i : Int, -10 ≤ i → i ≤ 10 → x k i = p i)
    (hq : ∀ i : Int, -9 ≤ i → i ≤ 9 → x (k+1) i = q i)
    (t : Nat) (i : Int) (lo : (t:Int)-10 ≤ i) (hi : i ≤ 10-(t:Int)) :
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


set_option maxHeartbeats 20000000 in
theorem readout : ∀ a q : Bool, let p : Int := if a then 3 else -3
    evolve (cut p q 0) (cut p q 1) 10 0 = !(a && q) := by decide

theorem delayed {x : Nat → Row} {k s : Nat} {p : Int} {q : Bool}
    (hk : 8 ≤ k) (hp : p=3 ∨ p= -3) (hs : s=6*k-12) (h : law x)
    (blank : ∀ i, x 0 i=false) (init : ∀ i, x 1 i=seed k p q i) :
    x (6*k-2) 0 = !(decide (p=3) && q) := by
  have f (d : Nat) (hd : d≤1) (i : Int) (lo : -10≤i) (hi : i≤10) :
      x (s+d) i = cut p q d i := by
    rw [exactProfile (by omega : (k:Int)≥8) hp h blank init _ (by omega),
        Int.natCast_add]
    exact freeze (by omega) hp (by omega) (by omega) lo hi q
  have e := cone h s (cut p q 0) (cut p q 1) (f 0 (by decide))
    (fun j a b => f 1 (by decide) j (by omega) (by omega)) 10 0 (by decide) (by decide)
  rw [show 6*k-2=s+10 by omega,e]
  have u := readout (decide (p=3)) q
  simp only [decide_eq_true_eq,show (if p=3 then (3:Int) else -3)=p by split <;> omega] at u
  exact u


-- The five-site receiver is blank at the start. Its positive two coordinates
-- suffice to distinguish the two preparations on every retained row.
theorem retention {x : Nat → Row} {k p : Int} {q : Bool}
    (hk : k≥8) (hp : p=3 ∨ p= -3) (h : law x)
    (blank : ∀ i, x 0 i=false) (init : ∀ i, x 1 i=seed k p q i)
    (t : Nat) (lo : 6 ≤ t) (hi : (t:Int) ≤ 6*k-11) (i : Int)
    (left : -2 ≤ i) (right : i≤2) :
    x t i = single (6 + (t:Int)%6) (i-p) := by
  rw [exactProfile hk hp h blank init t hi i]
  have a : pulse k p q t i = single t (i-p) := by
    cases q
    · rfl
    · simp only [pulse,shift,if_true,show min (i-p) (4*k-i)=i-p by omega,
        half, if_neg (show ¬ 6*(k-p/3) ≤ (t:Int)+2*(i-p) by omega)]
  rw [a]
  simp only [single,if_neg (show i-p≠0 by omega),tailBit,
    show 0<(t:Int)-max (i-p) (-(i-p)) by omega,
    show 0<6+(t:Int)%6-max (i-p) (-(i-p)) by omega,
    show ((t:Int)-max (i-p) (-(i-p)))%6=(6+(t:Int)%6-max (i-p) (-(i-p)))%6 by omega,
    show ((t:Int)-max (i-p) (-(i-p)))%3=(6+(t:Int)%6-max (i-p) (-(i-p)))%3 by omega]

theorem distinct : ∀ r : Fin 6, let a := (6:Int)+r.val
    (single a (1-3),single a (2-3)) ≠ (single a (1+3),single a (2+3)) := by decide

#print axioms retention
#print axioms distinct
#print axioms period
#print axioms exactProfile
#print axioms freeze
#print axioms factor
#print axioms delayed
end Wake
