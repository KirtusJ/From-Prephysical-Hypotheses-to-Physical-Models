import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/- A deterministic logarithmic error calculation. Increment bounds and
the extremal location of an interval are hypotheses of these lemmas. -/
namespace DensityBoxes

def shift (a b c : ℝ) := 2*b-a-c
def change (a b f : ℝ) := 3*a-2*b+f

theorem logform (l z p b f : ℝ) :
    let a₂ := l+2*z+p
    let a₃ := l+3*z+b
    let a₄ := l+4*z+f
    shift a₂ a₃ a₄ = 2*b-p-f ∧ change a₂ a₃ (2*b-3*p) = l := by
  dsimp [shift, change]
  constructor <;> ring

theorem sides (a b c f δ : ℝ) (ha : a ≤ δ) (hb : b ≤ δ) (hc : -δ ≤ c) :
    change a b f ≤ 3*δ-shift a b c+f ∧
    change a b f ≤ 7*δ-3*shift a b c+f := by
  unfold change shift
  constructor <;> linarith

/-- If the shape parameter does not increase, the change cannot
exceed the limit obtained by holding the shape fixed. -/
theorem reverse (a b c f δ : ℝ) (ha : a ≤ δ) (hb : b ≤ δ) (hc : -δ ≤ c)
    (hd : shift a b c ≤ 0) (hk : f ≤ 2*shift a b c) :
    change a b f ≤ 3*δ := by
  linarith [(sides a b c f δ ha hb hc).1]

theorem small (a b c f δ e g : ℝ)
    (ha : a ≤ δ) (hb : b ≤ δ) (hc : -δ ≤ c)
    (hd : shift a b c ≤ e) (hk : f ≤ g-2*(e-shift a b c)) :
    change a b f ≤ 3*δ-e+g := by
  linarith [(sides a b c f δ ha hb hc).1]

theorem large (a b c f δ g : ℝ)
    (ha : a ≤ δ) (hb : b ≤ δ) (hc : -δ ≤ c)
    (hk : f ≤ g+3*(shift a b c-2*δ)) :
    change a b f ≤ 3*δ-2*δ+g := by
  linarith [(sides a b c f δ ha hb hc).2]

theorem witness (δ e g : ℝ) (he : 0 ≤ e) (hs : e ≤ 2*δ) :
    -δ ≤ e/2 ∧ e/2 ≤ δ ∧
    shift δ (e/2) (-δ) = e ∧ change δ (e/2) g = 3*δ-e+g := by
  unfold shift change
  exact ⟨by linarith, by linarith, by ring, by ring⟩

/-- At a prescribed count ratio and direction pair, one common
scale change sets the first log ratio. -/
theorem scale (l δ p b f : ℝ) :
    let z := (δ-l-p)/2
    let e := 2*b-p-f
    let g := 2*b-3*p
    let err := l-(3*δ-e+g)
    l+2*z+p = δ ∧ l+3*z+b = e/2-err/2 ∧
      l+4*z+f = -δ-err := by
  dsimp
  exact ⟨by ring,by ring,by ring⟩

theorem overlap (L U x y : ℝ) (hx : 0<x) (hy : x≤y)
    (hL : 0<L) (hU : L≤U) :
    (∃ a : ℝ, L*x≤a ∧ a≤U*x ∧ L*y≤a ∧ a≤U*y) ↔ L*y≤U*x := by
  constructor
  · rintro ⟨a,_,ha,hb,_⟩
    exact hb.trans ha
  intro h
  exact ⟨L*y,mul_le_mul_of_nonneg_left hy hL.le,h,le_rfl,
    mul_le_mul_of_nonneg_right hU (hx.le.trans hy)⟩

#print axioms logform
#print axioms sides
#print axioms reverse
#print axioms small
#print axioms large
#print axioms witness
#print axioms scale
#print axioms overlap
end DensityBoxes
