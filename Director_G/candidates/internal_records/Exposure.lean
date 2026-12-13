import Std
namespace Exposure

def law (x y u : Bool) := xor (xor x y) u
def col (u : Nat → Bool) (a b : Bool) : Nat → Bool
  | 0 => a
  | 1 => b
  | t+2 => law (col u a b t) (col u a b (t+1)) (u (t+1))

def phase (a b : Bool) (t : Nat) : Bool :=
  if t%3=0 then a else if t%3=1 then b else xor a b

theorem cycle (a b : Bool) (t : Nat) :
    phase a b (t+2) = xor (phase a b t) (phase a b (t+1)) := by
  have h : t%3=0 ∨ t%3=1 ∨ t%3=2 := by omega
  rcases h with h|h|h
  · simp [phase,h,show (t+1)%3=1 by omega,show (t+2)%3=2 by omega]
  · cases a <;> cases b <;>
      simp [phase,h,show (t+1)%3=2 by omega,show (t+2)%3=0 by omega]
  · cases a <;> cases b <;>
      simp [phase,h,show (t+1)%3=0 by omega,show (t+2)%3=1 by omega]

theorem linear : ∀ x y u a b : Bool,
    law (xor x a) (xor y b) u = xor (law x y u) (xor a b) := by decide +kernel

theorem difference (u : Nat → Bool) (x y a b : Bool) (t : Nat) :
    col u (xor x a) (xor y b) t = xor (col u x y t) (phase a b t) := by
  match t with
  | 0 => rfl
  | 1 => rfl
  | n+2 =>
    rw [col, col, difference u x y a b n, difference u x y a b (n+1),
        linear, cycle]

def matchAt (l r h k : Bool) : Bool :=
  (((l || h) == (l || k)) && ((r || h) == (r || k)))

theorem expose : ∀ l r h d : Bool,
    matchAt l r h (xor h d) = (l && r || !d) := by decide +kernel

-- The two adjacent updates are the only visible ones with a hidden input.
def fits (u l r : Nat → Bool) (x y a b : Bool) (T : Nat) :=
  ∀ t, 0<t → t<T →
    matchAt (l t) (r t) (col u x y t) (col u (xor x a) (xor y b) t) = true

theorem criterion (u l r : Nat → Bool) (x y a b : Bool) (T : Nat) :
    fits u l r x y a b T ↔
    ∀ t, 0<t → t<T → (l t && r t) = false → phase a b t = false := by
  have aux : ∀ w d : Bool, ((w || !d) = true ↔ (w = false → d = false)) := by
    decide +kernel
  simp only [fits,difference u x y a b,expose,aux]

def ok (p q r a b : Bool) : Bool :=
  (!(p && a)) && (!(q && b)) && (!(r && xor a b))
def asNat (b : Bool) := if b then 1 else 0
def size (p q r : Bool) :=
  asNat (ok p q r false false) + asNat (ok p q r false true) +
  asNat (ok p q r true false) + asNat (ok p q r true true)

theorem counts : ∀ p q r : Bool,
    size p q r = (if (p && q || p && r || q && r) then 1 else
      if (p || q || r) then 2 else 4) ∧
    ((∀ a b : Bool, ok p q r a b = true → a = false) ↔ (p || q && r) = true) := by
  decide +kernel

-- A six-bit check when the right guard vanishes at times one and two.
theorem shortCheck : ∀ a b u r s : Bool,
    let h₂ := law a b (u || s)
    let r₂ := law r s b
    let r₃ := law s r₂ h₂
    a = xor (xor r r₃) (u || s) := by decide +kernel

-- Local relaxation: exterior neighbors may supply arbitrary bits at every step.
-- During a middle one, both adjacent updates are forced. During a middle
-- zero, even allow the next two adjacent values to be chosen directly.
def possible : Nat → Nat → Bool → Bool → Bool → Bool → Bool → Bool → Bool
  | 0, r, _, c, _, _, d, _ =>
    (c || decide (r=0)) && (d || decide (r=1))
  | n+1, r, l, c, h, a, d, b =>
    let e := law c d (a || b)
    let k := (r+2)%3
    (c || decide (r=0)) &&
    if d then possible n k a d b (law l a true) e (law h b true)
    else (decide (r=1) &&
      (possible n k a d b false e false ||
       possible n k a d b false e true ||
       possible n k a d b true e false ||
       possible n k a d b true e true))

def wall (l c h a d b : Bool) := c && d && ((l && a) || (h && b))

set_option maxHeartbeats 9000000
theorem cutoff : ∀ r : Fin 3, ∀ l c h a d b : Bool,
    possible 6 r.val l c h a d b = wall l c h a d b := by decide +kernel

theorem permanent : ∀ l c h a d b x y : Bool,
    wall a d b (law l a (x || d)) (law c d (a || b)) (law h b (d || y)) =
    wall l c h a d b := by decide +kernel

#print axioms cutoff
#print axioms permanent

#print axioms cycle
#print axioms difference
#print axioms criterion
#print axioms counts
#print axioms shortCheck
end Exposure
