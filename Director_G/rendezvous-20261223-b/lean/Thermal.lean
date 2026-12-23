import Init

/- Integer witness for the five thermal sample margins.
   The reduction to the displayed integer expressions is in Thermal.md. -/
namespace HotReadings

def g₁ : Int := 23^5
def g₂ : Int := 26^5
def g₃ : Int := 21^5
def T : Int := g₁ + g₂ + g₃

def r₁ : Int := -16 * g₂ * g₃
def r₂ : Int := 59 * g₁ * g₃
def r₃ : Int := -43 * g₁ * g₂
def H : Int := -16*r₁ + 59*r₂ - 43*r₃

def mag (i : Int) : Int := if i < 0 then -i else i

def total (n a b c : Int) : Int :=
  let s := a+b+c
  let p := (n-1)*T*(r₁*a + r₂*b + r₃*c)
  mag (n*H*(T*a-s*g₁) + 16*p) +
  mag (n*H*(T*b-s*g₂) - 59*p) +
  mag (n*H*(T*c-s*g₃) + 43*p)

def num (n : Int) : Int :=
  1646 * total n 23 26 21 - 70 * total n (23^2) (26^2) (21^2)
def den (n : Int) : Int := 2*n*n*H*T*70*1646

set_option maxRecDepth 4000
set_option maxHeartbeats 1000000
theorem margins :
    0 < H ∧ 0 < T ∧
    10000000 * num 2 > den 2 ∧
    -10000000 * num 20 > den 20 ∧
    10000000 * num 96 > den 96 ∧
    -10000000 * num 144 > den 144 ∧
    10000000 * num 400 > den 400 := by
  decide +kernel

#print axioms HotReadings.margins
end HotReadings
