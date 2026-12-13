namespace OccupiedHistory

def changes (a b : Bool) : Nat := if a == b then 0 else 1

/-- The pointwise cut underlying the five adjacent binary read schedules. -/
theorem five_edge_cut : ∀ a b c d e f : Bool,
    changes a f ≤ changes a b + changes b c + changes c d + changes d e + changes e f := by
  decide

end OccupiedHistory
