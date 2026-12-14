import Std

/- Arithmetic of the six circles. A node a denotes radius squared a/A.
   A mass b denotes tilted weight b/B. Every floor costs at most one
   unit of the final scale. The rational replay makes no such rounding. -/
namespace LabelGrid

def table : List (Nat × Nat) :=
  [(11142330,45896467394996), (59446605,41700083077212),
   (149636816,11337338207404), (288757178,1039919745315),
   (491873371,26101720281), (799143699,89854791)]
def A : Nat := 10^8
def B : Nat := 10^14
def unit : Nat := 10^60
def m (j : Nat) : Nat := (table.map fun a => a.2 * a.1^j).sum
def d (j : Nat) : Nat := if j=0 then 1 else m (j-1)
def r (j : Nat) : Nat := if j=0 then 0 else m j
def excess (j i : Nat) : Nat := (m (i+1))*d j - r j * m i
def gain (j : Nat) : Bool :=
  decide (0 < m j * d j ∧
    49999999 * A * m j * d j < 10^8 * excess j j ∧
    10^8 * excess j j < 50000001 * A * m j * d j)
def fact : Nat → Nat
  | 0 => 1
  | j+1 => (j+1)*fact j
def term (angles j : Nat) : Nat :=
  let l := angles + j - 1
  let i := (j+l-1)/2
  unit * 707^2 * A * m j * (excess j i)^2 /
    (1000^2 * B * A^l * fact l * (excess j j)^2)
def first (a : Nat) : Nat := ((List.range 11).map (term a)).sum
def noCut (a : Nat) : Bool := (List.range 11).all fun j =>
  decide (r j * m (j + a/2 - 1) < m (j + a/2) * d j)
def early (a : Nat) : Bool :=
  noCut a && decide (12*unit < first a * 10^28 ∧
    (first a + 11)*10^24 < 19*unit/10)
def late (a : Nat) : Bool :=
  noCut a && decide ((first a+11)*10^33 < 31983*unit)
def coeff (j : Nat) : Nat := unit*m j / (B*A^j*fact j)

set_option maxRecDepth 4096
set_option maxHeartbeats 2000000
theorem normalizations : (List.range 11).all gain = true := by decide +kernel

theorem first_three : [44,46,48].all early = true := by decide +kernel

theorem last_eight : [50,52,54,56,58,60,62,64].all late = true := by decide +kernel

theorem normalization_sum :
    let z := ((List.range 81).map coeff).sum
    1999988 * unit < 1000000 * z ∧ 1000000 * (z+81) < 1999989 * unit ∧
    2*8^81*10^38 < fact 81 := by decide +kernel

theorem beyond :
    2*8^87*10^51 < fact 87 ∧
    (first 64 + 11) * 10^53 < 2658 * unit * 10^9 := by decide +kernel
#print axioms normalizations
#print axioms first_three
#print axioms last_eight
#print axioms normalization_sum
#print axioms beyond
end LabelGrid
