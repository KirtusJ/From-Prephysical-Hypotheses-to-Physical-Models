import ThreeLabels

/- The three-label alternative gives 3/8, 3/8, 1/4 on (2+i, 1, 1+i)
   at denominator (1+i)^3. Add an unused fourth label and split the third.
   Let a,b be the readings on the two spectators. The primed values are
   after the split. Only the indicated one-sided comparisons are needed. -/
namespace Routes
theorem blank_trade {a b a' b' c' d' δ η κ : ℝ}
    (pre_b : 3/8 - b ≤ δ) (pre_ab : 3/4 - (a+b) ≤ δ)
    (post_b : b - b' ≤ η) (post_ab : a+b - (a'+b') ≤ η)
    (cov_c : b' - c' ≤ κ) (cov_d : b' - d' ≤ κ)
    (norm : a'+b'+c'+d' = 1) :
    1/6 ≤ δ + η + 2*κ/3 := by
  linarith

theorem one_sixth {a' b' c' d' η : ℝ} (post_b : 3/8 - b' ≤ η)
    (post_ab : 3/4 - (a'+b') ≤ η)
    (h : b'=c') (j : b'=d') (norm : a'+b'+c'+d'=1) : 1/6 ≤ η := by
  linarith

theorem attainable :
    (9:ℝ)/24 + 3*(5/24) = 1 ∧
    (3:ℝ)/8 - 5/24 = 1/6 ∧
    (3:ℝ)/4 - (9/24+5/24) = 1/6 ∧
    (9:ℝ)/24 = 3/8 := by norm_num

#print axioms blank_trade
#print axioms one_sixth
#print axioms attainable
end Routes
