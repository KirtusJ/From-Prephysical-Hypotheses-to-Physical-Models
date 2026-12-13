import Std

namespace WalkPositionPanel

/-- Common integer units for the measured correlations and rational calibration
coefficients. The four equal readings identify all four input coordinates. -/
theorem panel_injective (m a b c : Int)
    (ha : m - a ≠ 0) (hb : m - b ≠ 0) (hu : m - a - b + c ≠ 0)
    (z zy yz y z' zy' yz' y' : Int)
    (ff : z = z')
    (nf : a*z - (m-a)*yz = a*z' - (m-a)*yz')
    (fn_ : b*z - (m-b)*zy = b*z' - (m-b)*zy')
    (nn : c*z - (a-c)*zy - (b-c)*yz + (m-a-b+c)*y =
          c*z' - (a-c)*zy' - (b-c)*yz' + (m-a-b+c)*y') :
    z = z' ∧ zy = zy' ∧ yz = yz' ∧ y = y' := by
  subst z'
  have hyz : yz = yz' := Int.eq_of_mul_eq_mul_left ha (by omega)
  have hzy : zy = zy' := Int.eq_of_mul_eq_mul_left hb (by omega)
  subst zy'
  subst yz'
  exact ⟨rfl, rfl, rfl, Int.eq_of_mul_eq_mul_left hu (by omega)⟩

/-- With alternating contacts of equal weight the last coordinate is invisible. -/
theorem alternating_blind (z zy yz y y' : Int) :
    0*z - (1-0)*zy - (1-0)*yz + (2-1-1+0)*y =
    0*z - (1-0)*zy - (1-0)*yz + (2-1-1+0)*y' := by simp

#print axioms panel_injective
#print axioms alternating_blind

end WalkPositionPanel
