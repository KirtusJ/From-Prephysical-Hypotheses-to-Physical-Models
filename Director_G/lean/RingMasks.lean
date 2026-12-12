import Std

namespace RingMasks

/-- Unnormalized path numerator at a physical site and rail. False is R. -/
abbrev Field := Fin 4 → Bool → Int

def seed (input : Bool) : Field := fun x d =>
  if x = 0 ∧ d = input then 1 else 0

def tick (f : Field) : Field := fun x d =>
  let y := if d then x + 1 else x - 1
  f y false + if d then -f y true else f y true

def plate (site : Fin 4) (b : Bool) (f : Field) : Field := fun x d =>
  if b && x == site then - f x d else f x d

def four (b₁ b₂ b₃ input : Bool) : Field :=
  tick (plate 1 b₃ (tick (plate 0 b₂ (tick (plate 3 b₁ (tick (seed input)))))))

def target (b₁ b₂ b₃ input : Bool) : Field := fun x d =>
  let gateX := !b₁
  let gateZ := !b₃
  let port : Fin 4 := if b₂ then 0 else 2
  -- Choosing the opposite output port also changes the coin gate.
  let flip := xor b₁ b₂
  let relative := xor b₂ b₃
  let neg := if b₂ then gateX && gateZ else !b₁ && b₃
  let phase := xor neg (relative && input)
  if x = port ∧ d = xor input flip then (if phase then -4 else 4) else 0

/-- Matrix elements for all reduced pulses, both input columns and both output rails. -/
theorem all_four : ∀ (a b c i : Bool) (x : Fin 4) (d : Bool),
    four a b c i x d = target a b c i x d := by decide

def two (b i : Bool) : Field := tick (plate 3 b (tick (seed i)))

def gram (b : Bool) (x : Fin 4) (i j : Bool) : Int :=
  two b i x false * two b j x false + two b i x true * two b j x true

/-- At two ticks each reachable site's Gram is 2I in denominator-four probabilities. -/
theorem two_grams : ∀ (b : Bool) (x : Fin 4) (i j : Bool),
    gram b x i j = (if (x=0 ∨ x=2) ∧ i=j then 2 else 0) := by decide

#print axioms all_four
#print axioms two_grams

end RingMasks
