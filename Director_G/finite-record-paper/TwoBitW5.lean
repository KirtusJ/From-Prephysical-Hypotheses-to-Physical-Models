import Walk5

namespace TwoBitW5

/-- The two initially zero bits after the two tick-2 writes and tick-3 XOR. -/
def record (h : List Bool) : Bool × Bool :=
  let mixed := decide (site h 2 = 0)
  let atTwo := mixed && step h 2
  let atThree := !step h 3 && decide (site h 3 ≠ -1)
  (mixed, xor atTwo atThree)

def endpointRecord (h : List Bool) := (endVertex h, record h)

theorem identicalClasses (h g : List Bool) (hh : h.length = 5) (hg : g.length = 5) :
    endpointRecord h = endpointRecord g ↔ key h = key g := by
  have allCases : ∀ a ∈ allH, ∀ b ∈ allH,
      endpointRecord a = endpointRecord b ↔ key a = key b := by decide
  exact allCases h (control_complete h hh) g (control_complete g hg)

theorem sameFourPairs :
    (pairs allH).filter (fun p => decide (endpointRecord p.1 = endpointRecord p.2))
      = samePairs := by decide

/- A one-bit output is allowed to be ANY history function, including
   functions more general than the permitted XOR writes. At zero field
   the site numerator is the sum of squared signed counts in each
   final (rail,bit) sector. Its probability denominator is 32. -/
def edgePaths := allH.filter (fun h => decide (site h 5 = 3))
def edgeData (f : List Bool → Bool) :=
  edgePaths.map (fun h => (step h 5, f h, sigma h))

def sector (rail bit : Bool) (xs : List (Bool × Bool × Int)) : Int :=
  isum ((xs.filter (fun entry => entry.1 == rail && entry.2.1 == bit)).map
    (fun entry => entry.2.2))

def numerator (xs : List (Bool × Bool × Int)) : Int :=
  (sector true true xs)^2 + (sector true false xs)^2 +
  (sector false true xs)^2 + (sector false false xs)^2

private theorem edgeForm (f : List Bool → Bool) :
    edgeData f = [(false, f [true,true,true,true,false], 1),
                  (true, f [true,true,true,false,true], 1),
                  (true, f [true,true,false,true,true], 1),
                  (true, f [true,false,true,true,true], 1),
                  (true, f [false,true,true,true,true], 1)] := by rfl

theorem oneBitObstruction (f : List Bool → Bool) :
    9 ≤ numerator (edgeData f) := by
  rw [edgeForm]
  have bound : ∀ a b c d e : Bool,
      9 ≤ numerator [(false,a,1),(true,b,1),(true,c,1),(true,d,1),(true,e,1)] := by decide
  apply bound

theorem minimumAttained : numerator (edgeData (fun h => decide (site h 2 = 2))) = 9 := by decide

theorem classicalEdgeCount : edgePaths.length = 5 := by decide

/- Direct detector readback at balanced launch and zero field, integer units 1/32.
   Square within each joint outcome BEFORE grouping detector categories. -/
inductive Label where
  | bright | dark | other
  deriving DecidableEq

abbrev Outcome := (Int × Bool) × (Bool × Bool)

def label (k : Outcome) : Label :=
  let (x, rail) := k.1
  let (u, v) := k.2
  if u && ((x == 1 && rail) || (x == -1 && !rail)) then
    if (x == 1) == v then .bright else .dark
  else .other

def jointCells := (allH.map endpointRecord).eraseDups

def detectorNumerator (l : Label) (coherent : Bool) : Int :=
  isum ((jointCells.filter (fun k => decide (label k = l))).map (fun k =>
    let histories := allH.filter (fun h => decide (endpointRecord h = k))
    if coherent then (isum (histories.map sigma))^2 else Int.ofNat histories.length))

theorem detectedCounts :
    [Label.bright, .dark, .other].map (fun l => detectorNumerator l true) = [8,0,24] ∧
    [Label.bright, .dark, .other].map (fun l => detectorNumerator l false) = [4,4,24] := by
  decide

#print axioms identicalClasses
#print axioms sameFourPairs
#print axioms oneBitObstruction
#print axioms minimumAttained
#print axioms classicalEdgeCount
#print axioms detectedCounts

end TwoBitW5
