import Std

/-- In the principal-minor expansion at magnetic period q, only the entire
east-going rail can carry Bloch monomial z^q w^0. -/
theorem extreme_minor (q a b c : Nat) (ha : a ≤ q)
    (hx : (a : Int) - c = q) (hy : (b : Int) - c = 0) :
    a = q ∧ b = 0 ∧ c = 0 := by
  omega
