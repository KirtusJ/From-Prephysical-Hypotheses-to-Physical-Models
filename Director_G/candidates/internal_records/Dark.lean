import Mathlib.Algebra.CharP.Two
import Mathlib.Data.ZMod.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring

namespace Dark
section
variable {F : Type} [Field F] [CharP F 2]

def norm (z x y : F) := x^2 + z*x*y + y^2

theorem inverse (z x y : F) : z*x+(z*x+y) = y := by
  rw [← add_assoc, CharTwo.add_self_eq_zero, zero_add]

theorem conserved (z x y : F) : norm z (z*x+y) x = norm z x y := by
  unfold norm
  have eq : (z*x+y)^2+z*(z*x+y)*x+x^2 =
      x^2+z*x*y+y^2 + (2:F)*(z*x*(z*x+y)) := by ring
  rw [eq, (show (2:F) = 0 from CharTwo.two_eq_zero), zero_mul, add_zero]

-- The finite-field fact AS is separated from this calculation.
theorem criterion (z x n : F) (hz : z ≠ 0) (hx : x ≠ 0)
    (tr : F → ZMod 2) (add : ∀ a b, tr (a+b) = tr a + tr b)
    (AS : ∀ a, (∃ u : F, u^2+u = a) ↔ tr a = 0)
    (unit : tr (1/z^2) = 1) :
    (∃ y, norm z x y = n) ↔ tr (n/(z*x)^2) = 1 := by
  have eq : ∀ y : F, norm z x y = n ↔
      (y/(z*x))^2+y/(z*x) = (n/(z*x)^2 + 1/z^2) := by
    intro y
    rw [← sub_eq_iff_eq_add, CharTwo.sub_eq_add]
    have h : (y/(z*x))^2 + y/(z*x) + 1/z^2 = norm z x y / (z*x)^2 := by
      unfold norm
      field_simp
      ring
    rw [h]
    have hd : (z*x)^2 ≠ 0 := pow_ne_zero 2 (mul_ne_zero hz hx)
    rw [div_eq_div_iff hd hd, mul_left_inj' hd]
  have h : (∃ y, norm z x y = n) ↔ ∃ u : F, u^2+u = n/(z*x)^2 + 1/z^2 := by
    constructor
    · rintro ⟨y,h⟩
      exact ⟨_,(eq y).mp h⟩
    · rintro ⟨u,h⟩
      refine ⟨u*(z*x),(eq _).mpr ?_⟩
      rw [mul_div_cancel_right₀ _ (mul_ne_zero hz hx)]
      exact h
  rw [h, AS, add, unit]
  generalize tr _ = w
  revert w
  decide +kernel

-- Two consecutive one-hole rows cannot be followed by a third for m >= 4.
theorem two_only {J : Type} [Fintype J] [DecidableEq J]
    (card : 4 ≤ Fintype.card J) (left : J ≃ J) (x y : J → Bool)
    (i j k : J) (hx : ∀ a, x a = false ↔ a = i)
    (hy : ∀ a, y a = false ↔ a = j)
    (hh : ∀ a, (xor (x (left a)) (y a)) = false ↔ a = k) : False := by
  let S : Finset J := {left.symm i,j,k}
  have hsize : S.card ≤ 3 := by
    apply le_trans (Finset.card_insert_le _ _)
    exact Nat.succ_le_succ (Finset.card_le_two)
  have full : ∀ a, a ∈ S := by
    intro a
    by_contra no
    simp [S] at no
    have ni : left a ≠ i := by
      intro e
      exact no.1 ((Equiv.eq_symm_apply left).mpr e)
    have x1 : x (left a) = true := Bool.eq_true_of_not_eq_false (fun h => ni ((hx _).mp h))
    have y1 : y a = true := Bool.eq_true_of_not_eq_false (fun h => no.2.1 ((hy _).mp h))
    exact no.2.2 ((hh a).mp (by rw [x1,y1]; rfl))
  have univ : S = Finset.univ := Finset.eq_univ_of_forall full
  rw [univ, Finset.card_univ] at hsize
  omega
end
#print axioms inverse
#print axioms conserved
#print axioms criterion
#print axioms two_only
end Dark
