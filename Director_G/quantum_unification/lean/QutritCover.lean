import GaussMove
namespace QutritCover

theorem overlap_floor {a b : ℝ} (lo : 1/3 ≤ a)
    (hi : a ≤ 17/30) (tail : 1-a ≤ 2*b) :
    1/9 ≤ a*b ∧ 2/3 ≤ a+b := by
  constructor
  · nlinarith
  · linarith

theorem qutrit_angle {a b u v : ℝ} (lo : 1/3 ≤ a) (hi : a ≤ 17/30)
    (tail : 1-a ≤ 2*b) (ip : u^2+v^2=a*b) :
    17/30 < (a+b+2*max |u| |v|)/2 := by
  obtain ⟨h1,h2⟩ := overlap_floor lo hi tail
  by_contra! hh
  have hu := le_max_left |u| |v|
  have hv := le_max_right |u| |v|
  have bu : |u| ≤ 7/30 := by linarith
  have bv : |v| ≤ 7/30 := by linarith
  rw [abs_le] at bu bv
  nlinarith

theorem mass_ratio : ((1/15:ℝ)+4*(1/15)^2)/(3/2)*18/15=76/1125 := by norm_num

theorem trial_three :
    (1-3*(1-76/1125)/18:ℝ)^16 ≤ 76/1125 ∧
    (76/1125:ℝ) < (1-3*(1-76/1125)/18)^15 := by norm_num

theorem trial_four :
    (1-4*(1-1/30)/38:ℝ)^32 ≤ 1/30 ∧
    (1/30:ℝ) < (1-4*(1-1/30)/38)^31 := by norm_num

theorem fallback_balance {mass good covered fail : ℝ}
    (z : mass = good+covered) (pos : 0 < good)
    (small : fail ≤ covered/mass) (pm : 0 < mass)
    :
    0 < 1-fail ∧ good/mass ≤ 1-fail ∧
    ∀ a b : ℝ, good/mass * (a/good) + b/mass = (a+b)/mass := by
  have h : good/mass+covered/mass=1 := by
    rw [← add_div,← z,div_self pm.ne']
  refine ⟨by linarith [div_pos pos pm],by linarith,?_⟩
  intro a b
  rw [div_mul_div_comm,show good*a=a*good by ring,mul_div_mul_right _ _ pos.ne',
      ← add_div]

#print axioms overlap_floor
#print axioms qutrit_angle
#print axioms mass_ratio
#print axioms trial_three
#print axioms trial_four
#print axioms fallback_balance
end QutritCover
