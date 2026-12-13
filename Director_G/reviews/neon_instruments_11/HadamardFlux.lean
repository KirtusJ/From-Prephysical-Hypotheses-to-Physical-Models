import Mathlib.Data.Real.Basic

/-! The physical recurrence uses integer rail numerators. Common factors of
    sqrt(2) are positive and the proof below does not formalize a Hilbert space. -/
namespace HadamardFlux

/-- After n suffix ticks, return (right,left) at exactly k left steps. -/
def suffix (startRight : Bool) : ℕ → ℕ → ℤ × ℤ
  | 0, 0 => if startRight then (1, 0) else (0, 1)
  | 0, _ + 1 => (0, 0)
  | n + 1, k =>
    let same := suffix startRight n k
    let left := match k with
      | 0 => 0
      | j + 1 => (suffix startRight n j).1 - (suffix startRight n j).2
    (same.1 + same.2, left)

theorem all_right (s : Bool) (n : ℕ) : suffix s (n+1) 0 = (1, 0) := by
  induction n with
  | zero => cases s <;> rfl
  | succ n ih => change ((suffix s (n+1) 0).1 + (suffix s (n+1) 0).2, 0) = (1, 0)
                 rw [ih]; rfl

theorem one_left (n : ℕ) : suffix true (n+1) 1 = (↑n, 1) := by
  induction n with
  | zero => rfl
  | succ n ih =>
    change ((suffix true (n+1) 1).1 + (suffix true (n+1) 1).2,
      (suffix true (n+1) 0).1 - (suffix true (n+1) 0).2) = (↑(n+1), 1)
    rw [ih, all_right]
    simp

def dot (a b : ℤ × ℤ) := a.1*b.1 + a.2*b.2

/-- At position t-2 with t=n+2 the initial right branch has one left
    suffix tick and the initial left branch has none. Their dot product is n. -/
theorem edge_overlap (n : ℕ) :
    dot (suffix true (n+1) 1) (suffix false (n+1) 0) = n := by
  rw [one_left, all_right]
  simp [dot]

/-- Zero output differences read on consecutive sites, together with the
    left boundary condition, force every intervening weighted flux to vanish. -/
theorem zero_flux (h : ℕ → ℝ) (boundary : h 0 = 0)
    (equal_reads : ∀ k, h (k+1) - h k = 0) (i : ℕ) : h i = 0 := by
  induction i with
  | zero => exact boundary
  | succ n ih => exact (sub_eq_zero.mp (equal_reads n)).trans ih

end HadamardFlux
