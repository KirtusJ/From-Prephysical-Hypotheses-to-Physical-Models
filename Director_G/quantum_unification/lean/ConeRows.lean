import Std

/- Integer witnesses for the first crossing of each of four limiting kernels.
   A pair of naturals denotes an unreduced nonnegative fraction.  The test
   checks a strict lower inequality at a + 2/D and an upper inequality at
   a - 2/D, including an allowance for all columns beyond the last weight.
   No iteration, floating point or external data access in the proof. -/
namespace ConeRows
def D : Nat := 1000000000000
def scale : Nat := 10000000000000000

def fact : Nat → Nat
  | 0 => 1
  | j+1 => (j+1) * fact j

def add (a b : Nat × Nat) : Nat × Nat :=
  (a.1 * b.2 + b.1 * a.2, a.2 * b.2)

def term (p i a j w : Nat) : Nat × Nat :=
  ((2*a)^(p+2*j) * w, D^(p+2*j) * fact j * fact (p+j-1) * (p+i+j))

def weight (w : List Nat) (j : Nat) : Nat :=
  (w[min j (w.length-1)]?).getD 0

def tally (f : Nat → Nat × Nat) : Nat → Nat × Nat
  | 0 => (0,1)
  | n+1 => add (tally f n) (f n)

def total (p i a : Nat) (w : List Nat) : Nat × Nat :=
  tally (fun j => term p i a j (weight w j)) w.length

def row (p a : Nat) (w : List Nat) (i : Nat) : Bool :=
  let lo := add (total p i (a-2) w) (term p 0 (a-2) w.length (2*scale))
  let hi := total p i (a+2) w
  decide (0 < weight w i ∧ weight w i ≤ scale ∧ 0 < lo.2 ∧ 0 < hi.2 ∧
          lo.1 + lo.2 ≤ weight w i * lo.2 ∧ weight w i * hi.2 < hi.1)

def passes (h a : Nat) (w : List Nat) : Bool :=
  decide (0 < h ∧ 2 < a ∧ a+2 < 2*D ∧ w.length = 18 ∧
          2*16 < (w.length+1)*(2*h+w.length)) && (List.range w.length).all (row (2*h) a w)

set_option maxRecDepth 4096
set_option maxHeartbeats 1000000

def w1 : List Nat :=
  [10000000000000000, 6916602761225841, 5302551980186986,
   4304444846976098, 3624641381376819, 3131241238932330,
   2756572716695743, 2462262915799038, 2224901289211014,
   2029382770922375, 1865519165752123, 1726186410422019,
   1606251804019248, 1501922896708411, 1410336403781413,
   1329289809710509, 1257060997170463, 1192283943175846]

theorem h1 : passes 1 601206389424 w1 = true := by decide +kernel
#print axioms h1

def w2 : List Nat :=
  [10000000000000000, 8173289739165512, 6916324390538799,
   5997006533515963, 5294743668516981, 4740465945279967,
   4291690541203839, 3920820549642905, 3609135697126568,
   3343481865232541, 3114341750674300, 2914657201533954,
   2739081966290535, 2583491652908139, 2444653100516952,
   2319995713723498, 2207449833619392, 2105330265393291]

theorem h2 : passes 2 957926492552 w2 = true := by decide +kernel
#print axioms h2

def w3 : List Nat :=
  [10000000000000000, 8700675311457393, 7702568207565232,
   6911252889770965, 6268200011120156, 5735144074689450,
   5285986868899899, 4902304872659858, 4570714664783717,
   4281256045226514, 4026361193937142, 3800175791302197,
   3598099249252265, 3416465650197412, 3252317530854367,
   3103242412670123, 2967252649355782, 2842695753105523]

theorem h3 : passes 3 1307061777412 w3 = true := by decide +kernel
#print axioms h3

def w4 : List Nat :=
  [10000000000000000, 8991235547183402, 8168590486368671,
   7484654536961296, 6906923137686443, 6412347507571715,
   5984119322869545, 5609687045099093, 5279485373831598,
   4986095068105760, 4723671851429312, 4487548788509019,
   4273953528080935, 4079803422351670, 3902554564929180,
   3740088867810290, 3590628432779731, 3452669810156083]

theorem h4 : passes 4 1652200863565 w4 = true := by decide +kernel
#print axioms h4

end ConeRows
