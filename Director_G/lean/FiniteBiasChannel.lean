import Std

namespace FiniteBiasChannel

/-- Sign labels for n independent binary field coordinates. -/
def Corners : Nat → Type
  | 0 => Unit
  | n + 1 => Bool × Corners n

/-- The binary observation channel at tanh(u)=1/2, with the common factor
    4^n cleared. Each coordinate keeps its sign with weight 3, or flips with 1. -/
def observe : (n : Nat) → (Corners n → Int) → Corners n → Int
  | 0, p, x => p x
  | n+1, p, (s,w) =>
    let a := observe n (fun v => p (false,v)) w
    let b := observe n (fun v => p (true,v)) w
    if s then a+3*b else 3*a+b

/-- Equal calibrated corner masses identify any integer weight table, for every n.
    Common denominators give the rational-weight corollary. -/
theorem observe_injective (n : Nat) (p q : Corners n → Int)
    (h : observe n p = observe n q) : p = q := by
  induction n with
  | zero => exact h
  | succ n ih =>
    have halves (b : Bool) :
        (fun v : Corners n => p (b,v)) = (fun v => q (b,v)) := by
      apply ih
      funext w
      have h0 := congrFun h (false,w)
      have h1 := congrFun h (true,w)
      simp only [observe, Bool.false_eq_true, ↓reduceIte] at h0 h1
      cases b <;> omega
    funext x
    rcases x with ⟨b,w⟩
    exact congrFun (halves b) w

#print axioms observe_injective
end FiniteBiasChannel
