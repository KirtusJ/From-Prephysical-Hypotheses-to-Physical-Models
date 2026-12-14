import LineRule
namespace InfiniteFilm
open Counterfactual
set_option maxHeartbeats 24000000
set_option maxRecDepth 16384

-- Certificates for three separated groups. All masks refer to the packed central box.
def seals (l m r : Pair) (c : Nat) :=
  fits l ∧ fits m ∧ fits r ∧
  slice l background (c-12) 2400 ∧ slice m background 0 (c+13) ∧
  slice m background 1398 2400 ∧ slice r background 0 1423 ∧
  window (evolve l 12) 600 1200 = window l 606 1200 ∧
  evolve m 12 = m ∧
  window (evolve r 12) 600 1200 = window r 588 1200
instance decSeals (l m r c) : Decidable (seals l m r c) := by unfold seals; infer_instance
def joins (p l m r : Pair) (n c : Nat) :=
  fits p ∧ slice (evolve p n) l 0 (c+1) ∧
  slice (evolve p n) m (c+1) 1411 ∧ slice (evolve p n) r 1411 2400
instance decJoin (p l m r n c) : Decidable (joins p l m r n c) := by unfold joins; infer_instance

theorem displacement {p : Pair} (fit : fits p) (j : Int) (a : Nat)
    (ha : (a:Int) = 600+j) (hj : -12 ≤ j ∧ j ≤ 12)
    (hs : ∀ i, G (i+j) = G i)
    (w : window (evolve p 12) 600 1200 = window p a 1200) :
    run (paper p) 12 = move (paper p) j := by
  funext x
  by_cases b : -600 ≤ x ∧ x < 600
  · rw [bridge fit 12 (by decide) x (by omega) (by omega),move,
        tileOn fit _ (by omega) (by omega)]
    have h := congrArg (fun q => bits q (x+600).toNat) w
    simp only [bits,window,Nat.testBit_mod_two_pow,Nat.testBit_shiftRight,
       show (x+600).toNat<1200 by omega,decide_true,Bool.true_and] at h
    unfold tile bits
    rw [show idx x = 600+(x+600).toNat by unfold idx;omega,
        show idx (x+j) = a+(x+600).toNat by unfold idx;omega]
    exact h
  · have same : run (paper p) 12 x = run G 12 x := by
      apply localCone
      intro i lo hi
      rw [paper,if_neg (by omega)]
    rw [same,show run G 12 = G from quiet 2,move,paper,if_neg (by omega),hs]

theorem side {p : Pair} {a b : Nat} (h : slice p background a b)
    (x : Int) (lo : a ≤ x+1200 ∨ x < -500) (hi : x+1200 < b ∨ 500 < x) :
    paper p x = G x := by
  unfold paper
  split
  · exact inSlice h x (by omega) (by omega) (by omega) (by omega)
  · rfl

theorem toParts {l m r : Pair} {c : Nat} (h : seals l m r c)
    (hc : 12 ≤ c ∧ c ≤ 1187) : Parts (paper l) (paper m) (paper r) (c-1200 : Int) := by
  obtain ⟨fl,fm,fr,lh,lm,mr,rh,sl,sm,sr⟩ := h
  constructor
  · omega
  · intro i hi; exact side lh i (by omega) (by omega)
  · intro i hi; exact side lm i (by omega) (by omega)
  · intro i hi; exact side mr i (by omega) (by omega)
  · intro i hi; exact side rh i (by omega) (by omega)
  · exact displacement fl 6 606 rfl (by decide) gshift sl
  · have a := displacement fm 0 600 rfl (by decide) (by intro i;simp) (by rw [sm])
    simpa [show move (paper m) 0 = paper m by funext i;simp [move]] using a
  · exact displacement fr (-12) 588 rfl (by decide) (by
      intro i
      have e := phase (i + -12) 2
      rw [show i + -12 + 6*((2:Nat):Int) = i by omega] at e
      exact e.symm) sr

theorem joinAt {p l m r : Pair} {n c : Nat} (h : joins p l m r n c)
    (w : seals l m r c) (hn : n ≤ 600) (g : run G n = G) :
    run (paper p) n = cut (c-1200 : Int) (paper l) (cut 210 (paper m) (paper r)) := by
  obtain ⟨fp,hl,hm,hr⟩ := h
  funext x
  by_cases b : -1200 ≤ x ∧ x < 1200
  · rw [bridge fp n hn x b.1 b.2]
    unfold cut
    split
    · rw [tileOn w.1 x (by omega) (by omega)]
      exact inSlice hl x b.1 b.2 (by omega) (by omega)
    · split
      · rw [tileOn w.2.1 x (by omega) (by omega)]
        exact inSlice hm x b.1 b.2 (by omega) (by omega)
      · rw [tileOn w.2.2.1 x (by omega) (by omega)]
        exact inSlice hr x b.1 b.2 (by omega) (by omega)
  · rw [far p n hn x (by omega),g]
    simp only [cut,paper,if_neg (show ¬(-500 ≤ x ∧ x ≤ 500) by omega),ite_self]

theorem infiniteWitness {p q l j m r : Pair} {n c : Nat}
    (hn : 30 ≤ n ∧ n ≤ 600) (g : run G n = G) (hc : 12 ≤ c ∧ c ≤ 1187)
    (a : seals l m r c) (b : seals j m r c)
    (pa : joins p l m r n c) (qb : joins q j m r n c)
    (first : agree 1205 29 p q = true)
    (late : agree 1187 (n-30) (evolve p 30) (evolve q 30) = true) :
    visible (paper p) (paper q) := by
  intro t x hx
  by_cases small : t ≤ n
  · exact seen pa.1 qb.1 (n-30) (by omega) first late t (by omega) x hx
  rw [if_neg (show ¬t<30 by omega)] at hx
  rw [show t=n+(t-n) by omega,addRun,addRun,joinAt pa a hn.2 g,joinAt qb b hn.2 g,
      forever (toParts a hc) (toParts b hc) (t-n) x hx]

def L (w h : Bool) := leftSet background w h 0
def M (w : Bool) := center (base w)
def R (w : Bool) := rightSet background w 0
def A (s d : Bool) := tailMark background 1168 s d
theorem pairVisible (w : Bool) : visible (paper (start w false)) (paper (start w true)) := by
  apply infiniteWitness (l:=L w false) (j:=L w true) (m:=M w) (r:=R w) (n:=600) (c:=1150)
    (by decide) (quiet 100) (by decide)
  all_goals cases w <;> decide +kernel

theorem fourVisible (s d : Bool) : visible (paper (four s d)) (paper (base false)) := by
  apply infiniteWitness (l:=A s d) (j:=background) (m:=base false) (r:=background) (n:=54)
    (c:=1187) (by decide) (quiet 9) (by decide)
  all_goals cases s <;> cases d <;> decide +kernel
#print axioms displacement
#print axioms infiniteWitness
#print axioms pairVisible
#print axioms fourVisible
end InfiniteFilm
