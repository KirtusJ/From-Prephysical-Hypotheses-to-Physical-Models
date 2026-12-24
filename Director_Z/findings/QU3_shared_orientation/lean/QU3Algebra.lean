/- Algebra of the note QU3 (shared orientation). Lean 4.12.0, Mathlib v4.12.0.
   Covered: the counting behind the bound (L1, L2), the routing of three parts (L3), the midpoint
   rule and its stability (L4, L5), and conservation of a commuting weight (L6).
   Not covered: the spectral step of Proposition 1, Hoeffding's inequality, the carriers. -/
import Mathlib

namespace QU3

/-- L1. Of `2m-1` or more signs, some `m` agree. -/
theorem majority {n m : ℕ} (h : 2 * m ≤ n + 1) (s : Fin n → Bool) :
    ∃ b, m ≤ (Finset.univ.filter fun i => s i = b).card := by
  by_contra hc
  push_neg at hc
  have h1 := hc true
  have h2 := hc false
  have h3 := Finset.filter_card_add_filter_neg_card_eq_card (s := (Finset.univ : Finset (Fin n)))
    (p := fun i => s i = true)
  simp only [Bool.not_eq_true, Finset.card_univ, Fintype.card_fin] at h3
  omega

/-- L2. With fewer than `2m-1` signs some assignment has no `m` that agree. -/
theorem majority_sharp {n m : ℕ} (h : n + 1 < 2 * m) :
    ∃ s : Fin n → Bool, ∀ b, (Finset.univ.filter fun i => s i = b).card < m := by
  refine ⟨fun i => decide (i.val < n / 2), fun b => ?_⟩
  have key : (Finset.univ.filter fun i : Fin n => decide (i.val < n / 2) = true).card = n / 2 := by
    have : (Finset.univ.filter fun i : Fin n => decide (i.val < n / 2) = true)
        = (Finset.univ : Finset (Fin (n / 2))).map (Fin.castLEEmb (Nat.div_le_self n 2)) := by
      ext i
      simp only [decide_eq_true_eq, Finset.mem_filter, Finset.mem_univ, true_and, Finset.mem_map]
      constructor
      · intro hi; exact ⟨⟨i.val, hi⟩, by ext; simp⟩
      · rintro ⟨j, rfl⟩; simp
    rw [this]; simp
  have h3 := Finset.filter_card_add_filter_neg_card_eq_card (s := (Finset.univ : Finset (Fin n)))
    (p := fun i => decide (i.val < n / 2) = true)
  simp only [Bool.not_eq_true, Finset.card_univ, Fintype.card_fin] at h3
  rw [key] at h3
  cases b
  · have h4 : (Finset.univ.filter fun i : Fin n => decide (i.val < n / 2) = false).card = n - n / 2 := by
      omega
    rw [h4]; omega
  · rw [key]; omega

/-- L3. The routing of three parts: keep, exchange 2 and 3, or exchange 1 and 3. -/
theorem routing (a b c : Bool) :
    (if a = b then a = b else if a = c then a = c else c = b) := by
  cases a <;> cases b <;> cases c <;> decide

/-- L4. The product of the cosines lies strictly between the two joint cosines. -/
theorem midpoint {x y : ℝ} (hx : 0 < x) (hx' : x < Real.pi) (hy : 0 < y) (hy' : y < Real.pi) :
    Real.cos (x + y) < Real.cos x * Real.cos y ∧ Real.cos x * Real.cos y < Real.cos (x - y) := by
  have h := mul_pos (Real.sin_pos_of_pos_of_lt_pi hx hx') (Real.sin_pos_of_pos_of_lt_pi hy hy')
  rw [Real.cos_add, Real.cos_sub]
  constructor <;> linarith

/-- L5. If three estimates are each within `s/3`, the comparison with the product is decided correctly. -/
theorem stable {a b p a' b' p' s : ℝ} (ha : |a| ≤ 1) (hb' : |b'| ≤ 1)
    (h1 : |a' - a| < s / 3) (h2 : |b' - b| < s / 3) (h3 : |p' - p| < s / 3) :
    (p = a * b - s → p' < a' * b') ∧ (p = a * b + s → a' * b' < p') := by
  have e : a' * b' - a * b = (a' - a) * b' + a * (b' - b) := by ring
  have k1 : |(a' - a) * b'| ≤ |a' - a| := by
    rw [abs_mul]; exact mul_le_of_le_one_right (abs_nonneg _) hb'
  have k2 : |a * (b' - b)| ≤ |b' - b| := by
    rw [abs_mul]; exact mul_le_of_le_one_left (abs_nonneg _) ha
  have k3 := abs_add ((a' - a) * b') (a * (b' - b))
  rw [← e] at k3
  have k4 := abs_lt.mp (lt_of_le_of_lt (k3.trans (add_le_add k1 k2)) (add_lt_add h1 h2))
  have k5 := abs_lt.mp h3
  constructor <;> intro h <;> linarith [k4.1, k4.2, k5.1, k5.2]

/-- L6. An orthogonal map that commutes with `P` leaves the weight of `P` unchanged. -/
theorem weight {ι : Type*} [Fintype ι] [DecidableEq ι] (V P r : Matrix ι ι ℝ)
    (hV : V.transpose * V = 1) (hc : V * P = P * V) :
    (P * (V * r * V.transpose)).trace = (P * r).trace := by
  calc (P * (V * r * V.transpose)).trace = ((V * P) * r * V.transpose).trace := by
        rw [hc]; simp only [Matrix.mul_assoc]
    _ = (V.transpose * ((V * P) * r)).trace := Matrix.trace_mul_comm _ _
    _ = ((V.transpose * V) * (P * r)).trace := by simp only [Matrix.mul_assoc]
    _ = (P * r).trace := by rw [hV, Matrix.one_mul]

end QU3

#print axioms QU3.majority
#print axioms QU3.majority_sharp
#print axioms QU3.routing
#print axioms QU3.midpoint
#print axioms QU3.stable
#print axioms QU3.weight
