import Boundary
namespace InfiniteFilm
open Counterfactual
set_option exponentiation.threshold 4096
set_option maxHeartbeats 4000000
set_option maxRecDepth 16384

def code (s d : Bool) (k : Nat) : Bool × Bool :=
  if k%2 = 0 then (xor s d,d) else (!d,!(xor s d))

theorem decodeCode (s d : Bool) (k : Nat) :
    let uv := code s d k
    (xor uv.1 uv.2, if k%2 = 0 then uv.2 else !uv.1) = (s,d) := by
  unfold code
  split <;> cases s <;> cases d <;> simp_all

private theorem headCert (s d : Bool) :
    ∀ j : Fin 12, let k := j.val
                  let u := evolve (four s d) (30+2*k)
                  bits u (1186-k) = code s d k ∧
                    slice u (evolve (base false) (30+2*k)) (1187-k) 1187 := by
  cases s <;> cases d <;> unfold slice <;> decide +kernel

private theorem tailCert (s d : Bool) :
    ∀ j : Fin 6, let k := j.val
                 let u := evolve (A s d) (2*k)
                 bits u (1174-k) = code s d k ∧
                   slice u (evolve background (2*k)) (1175-k) 1187 := by
  cases s <;> cases d <;> unfold slice <;> decide +kernel

private theorem stable (s d : Bool) : seals (A s d) (base false) background 1187 := by
  cases s <;> cases d <;> decide +kernel

private theorem follow (s d : Bool) (h r : Nat) (hr : r<6) (x : Int) (hx : x ≤ -14) :
    run (paper (four s d)) (54+12*h+2*r) x =
      run (paper (A s d)) (2*r) (x+6*h) := by
  have f : joins (four s d) (A s d) (base false) background 54 1187 := by
    cases s <;> cases d <;> decide +kernel
  have a := stable s d
  have z : Parts (paper (A s d)) (paper (base false)) (paper background) (-13) :=
    toParts a (by decide)
  rw [addRun,addRun,joinAt f a (by decide) (quiet 9), blocks (toParts a (by decide))]
  change _ = move (run (paper (A s d)) (2*r)) (6*h) x
  rw [← moved]
  apply localCone
  intro i _ hi
  unfold state cut
  split
  · rfl
  · rw [if_pos (by omega),z.ml _ (by omega),move,z.l _ (by omega),phase]

private theorem rightTail (s d : Bool) (r : Nat) (hr : r < 6) (x : Int) (hx : -26-r < x) :
    run (paper (A s d)) (2*r) x = run (paper background) (2*r) x := by
  have a := stable s d
  have b : seals background (base false) background 1187 := by decide +kernel
  by_cases h : x < -13
  · rw [bridge a.1 _ (by omega) _ (by omega) (by omega), bridge b.1 _ (by omega) _ (by omega) (by omega)]
    exact inSlice (tailCert s d ⟨r,hr⟩).2 _ (by omega) (by omega) (by simp;omega) (by omega)
  apply localCone
  intro i l _
  rw [(toParts a (by decide)).l i (by omega),(toParts b (by decide)).l i (by omega)]

theorem movingPair (s d : Bool) (k : Nat) :
    let u := run (paper (four s d)) (30+2*k)
    let v := run (paper (base false)) (30+2*k)
    u (-14-k) = code s d k ∧ ∀ x : Int, -14-k < x → u x = v x := by
  dsimp only
  have seenRight (x : Int) (hx : -13 ≤ x) :
      run (paper (four s d)) (30+2*k) x = run (paper (base false)) (30+2*k) x := by
    apply Prod.ext
    · exact fourVisible s d (30+2*k) x (by split <;> omega)
    · exact fourVisible s d (30+2*k+1) x (by split <;> omega)
  by_cases h : k < 12
  · have fit : fits (four s d) := by cases s <;> cases d <;> decide +kernel
    have test := headCert s d ⟨k,h⟩
    constructor
    · rw [bridge fit _ (by omega) _ (by omega) (by omega),tile,
           show idx (-14-k)=1186-k by unfold idx; omega]
      exact test.1
    intro x hx
    by_cases hit : -13 ≤ x
    · exact seenRight x hit
    rw [bridge fit _ (by omega) _ (by omega) (by omega),
      bridge (p:=base false) (by decide) _ (by omega) _ (by omega) (by omega)]
    exact inSlice test.2 _ (by omega) (by omega) (by simp;omega) (by omega)
  let q := (k-12)/6
  let r := (k-12)%6
  have hr : r < 6 := by omega
  have t : 30+2*k=54+12*q+2*r := by omega
  have t' : k%2 = r%2 := by omega
  constructor
  · rw [t,follow s d q r hr _ (by omega),
      bridge (stable s d).1 _ (by omega) _ (by omega) (by omega),tile,
      show idx (-14-k+6*q)=1174-r by unfold idx;omega]
    have hcode : code s d k = code s d r := by unfold code; rw [t']
    rw [hcode]
    exact (tailCert s d ⟨r,hr⟩).1
  intro x hx
  by_cases hit : -13 ≤ x
  · exact seenRight x hit
  rw [t,follow s d q r hr _ (by omega)]
  have eq := follow false false q r hr x (by omega)
  exact (rightTail s d r hr _ (by omega)).trans eq.symm

theorem movingDecoder (s d : Bool) (k : Nat) :
    let p := paper (four s d)
    let uv := run p (30+2*k) (-14-k)
    (xor uv.1 uv.2, if k%2=0 then uv.2 else !uv.1) = (source p,change p 30) := by
  have z := fourOutcomes s d
  simp only [outcome,Prod.mk.injEq] at z
  simp only [(movingPair s d k).1, z.1,z.2.2.2.1]
  exact decodeCode s d k
#print axioms decodeCode
#print axioms movingPair
#print axioms movingDecoder
end InfiniteFilm
