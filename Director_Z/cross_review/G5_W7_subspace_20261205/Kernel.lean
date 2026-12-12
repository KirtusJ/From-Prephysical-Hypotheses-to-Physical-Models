/-- Images of the four basis vectors of S under a map to F_2^3, encoded as Nat < 8.
    The element of S with coordinate mask m (1 <= m < 16) maps to the XOR of the selected images. -/
def img (a b c d m : Nat) : Nat :=
  (if m % 2 = 1 then a else 0) ^^^ (if (m / 2) % 2 = 1 then b else 0) ^^^
  (if (m / 4) % 2 = 1 then c else 0) ^^^ (if (m / 8) % 2 = 1 then d else 0)

def hasKernel (a b c d : Nat) : Bool :=
  (List.range 15).any (fun i => img a b c d (i + 1) == 0)

def allHaveKernel : Bool :=
  (List.range 8).all fun a => (List.range 8).all fun b =>
  (List.range 8).all fun c => (List.range 8).all fun d => hasKernel a b c d

theorem every_map_S_to_F2cube_has_kernel : allHaveKernel = true := by decide

#print axioms every_map_S_to_F2cube_has_kernel
