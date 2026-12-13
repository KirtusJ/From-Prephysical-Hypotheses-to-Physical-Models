import Std
namespace Film
abbrev Site := Bool × Bool
instance (p : Site → Prop) [DecidablePred p] : Decidable (∀ z, p z) :=
  decidable_of_iff (∀ a b : Bool, p (a,b))
    ⟨fun h z => h z.1 z.2, fun h a b => h (a,b)⟩

def tick (l z r : Site) : Site :=
  (z.2, xor (xor z.1 z.2) (l.2 || r.2))
def W : Site := (true,true)
def pulse (z : Site) := (z.2, !(xor z.1 z.2))
def rev (z : Site) : Site := (z.2,z.1)

theorem barrier : ∀ l a b r : Site,
    (tick l a b = W ∧ tick a b r = W) ↔ (a = W ∧ b = W) := by
  decide +kernel

theorem free : ∀ l z r : Site,
    tick W z r = pulse z ∧ tick l z W = pulse z ∧
    pulse (pulse (pulse z)) = z := by decide +kernel

def sign (x : Bool) : Int := if x then 1 else -1
def B (a b : Site) : Int :=
  let x := sign a.1
  let y := sign a.2
  let u := sign b.1
  let v := sign b.2
  (x*(v+u*v)+y*(u+u*v)+x*y*(u+v))/2

theorem block : ∀ a b : Site,
    B a b = B b a ∧ B (pulse a) (pulse b) = B a b ∧
    B (rev a) (rev b) = B a b ∧ -3 ≤ B a b ∧ B a b ≤ 3 := by
  decide +kernel

theorem fixed_row : ∀ x u : Bool,
    (B (x,false) (u,false) + B (x,false) (u,true)) +
    (B (x,true) (u,false) + B (x,true) (u,true)) = 0 := by
  decide +kernel

def A : Site := (false,false)
def D : Site := (false,true)
def E : Site := (true,false)

theorem missing : ∀ z : Site,
    B A z + B D z + B E z + B W z = 0 ∧
    B z A + B z D + B z E + B z W = 0 := by decide +kernel

-- Fix every other column and any observation unable to distinguish the missing one.
theorem cancel (z : Site) (mass : Int) (obs : Site → Int)
    (h : ∀ x, obs x = obs W) :
    mass * B A z * obs A + mass * B D z * obs D +
    mass * B E z * obs E + mass * B W z * obs W = 0 := by
  rw [h A, h D, h E, ← Int.add_mul, ← Int.add_mul, ← Int.add_mul,
      ← Int.mul_add, ← Int.mul_add, ← Int.mul_add, (missing z).1]
  simp

abbrev Block := Site × Site
def evolve (p : Block) := (pulse p.1,pulse p.2)
def weight : List Block → Int
  | [] => 1
  | p::ps => B p.1 p.2 * weight ps

theorem invariant (ps : List Block) :
    weight (ps.map evolve) = weight ps := by
  induction ps with
  | nil => rfl
  | cons p ps ih =>
    simp only [List.map_cons,weight,evolve,(block p.1 p.2).2.1, ih]

def sumAt (p : Site) : Int :=
  let x := p.1
  let u := p.2
  (B (x,false) (u,false) + B (x,false) (u,true)) +
    (B (x,true) (u,false) + B (x,true) (u,true))

-- Sum over second-row completions of independent blocks with a fixed first row.
def rowMass : List Site → Int
  | [] => 1
  | p::ps => sumAt p * rowMass ps

theorem invisible (p : Site) (ps : List Site) : rowMass (p::ps) = 0 := by
  simp [rowMass,sumAt,fixed_row]

theorem peak : ∀ m : Nat,
    weight (List.replicate m (W,W)) = (3:Int)^m := by
  intro m
  induction m with
  | zero => rfl
  | succ m ih =>
    rw [List.replicate_succ,weight,ih,show B W W = 3 by decide,Int.pow_succ,Int.mul_comm]

#print axioms barrier
#print axioms free
#print axioms block
#print axioms fixed_row
#print axioms missing
#print axioms cancel
#print axioms invariant
#print axioms invisible
#print axioms peak
end Film
