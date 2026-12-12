import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination

/-!
For the real two-rail moving-shift walk, the entries in each box below
are amplitudes of distinct histories ending at the same site and rail.
A singleton box has zero discrepancy. The final theorems connect the boxes
to the physical coordinate recurrence at the stated clocks.
-/
namespace FourthPowerSharp

def pair (x y : ℝ) := (x+y)^4 - x^4 - y^4
def triple (x y z : ℝ) := (x+y+z)^4 - x^4 - y^4 - z^4

def third (a b c d : ℝ) :=
  pair (a*b*c) (a*b*c) + pair (a*b*d) (b^2*c)

def fourth (a b c d : ℝ) :=
  triple (a^2*b*c) (a^2*b*c) (a^2*b*c) +
  triple (a^2*b*d) (a*b^2*c) (a*b^2*c) +
  triple (a*b*c*d) (b^2*c^2) (a*b*c*d) +
  triple (a*b*d^2) (b^2*c*d) (b^2*c*d)

private theorem fourth_eq_implies_sq_eq (r s : ℝ) (h : r^4=s^4) : r^2=s^2 := by
  have hh : (r^2)^2=(s^2)^2 := by nlinarith only [h]
  rcases sq_eq_sq_iff_eq_or_eq_neg.mp hh with he | he
  · exact he
  · nlinarith only [he, sq_nonneg r, sq_nonneg s]

private theorem cubics (a b c d : ℝ) (ha : a ≠ 0) (hb : b ≠ 0) (hc : c ≠ 0)
    (h : third a b c d = 0) :
    7*(a*c)^3 + 3*(a*c)*(b*d)^2 + 2*(b*d)*(a^2*d^2+b^2*c^2) = 0 := by
  have hf : (2*a*b^4*c) * (7*(a*c)^3 + 3*(a*c)*(b*d)^2 +
        2*(b*d)*(a^2*d^2+b^2*c^2)) = 0 := by
    calc
      _ = third a b c d := by unfold third pair; ring
      _ = 0 := h
  exact (mul_eq_zero.mp hf).resolve_left
    (mul_ne_zero (mul_ne_zero (mul_ne_zero (by norm_num) ha) (pow_ne_zero 4 hb)) hc)

private theorem opposite (A B S : ℝ) (hB : B≠0) (hS : 0 ≤ S)
    (hp : 7*A^3 + 3*A*B^2 + 2*B*S = 0)
    (hm : 7*B^3 + 3*B*A^2 + 2*A*S = 0) : A = -B := by
  have h : A^4 = B^4 := by linear_combination (A/7)*hp - (B/7)*hm
  rcases sq_eq_sq_iff_eq_or_eq_neg.mp (fourth_eq_implies_sq_eq _ _ h) with eq | eq
  · subst A
    have hf : B*(10*B^2+2*S)=0 := by linear_combination hp
    have hzero := (mul_eq_zero.mp hf).resolve_left hB
    nlinarith only [hzero, hS, sq_pos_of_ne_zero hB]
  · exact eq

private theorem axes (a b c d : ℝ) (ha : a≠0) (hb : b≠0) (hc : c≠0) (hd : d≠0)
    (hn1 : a^4+b^4=1) (hn2 : c^4+d^4=1)
    (hp : third a b c d=0) (hm : third d c b a=0) :
    (c=b ∧ d= -a) ∨ (c= -b ∧ d=a) := by
  have hp' := cubics a b c d ha hb hc hp
  have hm' := cubics d c b a hd hc hb hm
  have hm'' : 7*(b*d)^3 + 3*(b*d)*(a*c)^2 + 2*(a*c)*(a^2*d^2+b^2*c^2)=0 := by
    linear_combination hm'
  have hs : 0 ≤ a^2*d^2+b^2*c^2 :=
    add_nonneg (mul_nonneg (sq_nonneg _) (sq_nonneg _))
      (mul_nonneg (sq_nonneg _) (sq_nonneg _))
  have ac := opposite (a*c) (b*d) _ (mul_ne_zero hb hd) hs hp' hm''
  have hac : a^4*c^4 = b^4*d^4 := by
    calc
      _ = (a*c)^4 := by ring
      _ = b^4*d^4 := by rw [ac]; ring
  have hcb : c^4 = b^4 := by linear_combination -c^4*hn1 + b^4*hn2 + hac
  rcases sq_eq_sq_iff_eq_or_eq_neg.mp (fourth_eq_implies_sq_eq _ _ hcb) with eq | eq
  · left
    refine ⟨eq, ?_⟩
    rw [eq] at ac
    have h : b*(d+a)=0 := by linear_combination ac
    linarith only [(mul_eq_zero.mp h).resolve_left hb]
  · right
    refine ⟨eq, ?_⟩
    rw [eq] at ac
    have h : b*(d-a)=0 := by linear_combination ac
    linarith only [(mul_eq_zero.mp h).resolve_left hb]

def g (a b : ℝ) := a^4 - 5*a^2*b^2 + b^4
def f (a b : ℝ) := 4*a^8 - 35*a^6*b^2 + 24*a^4*b^4 - 13*a^2*b^6 + 2*b^8

private theorem incompatible (a b : ℝ) (hb : b ≠ 0) (hg : g a b = 0) (hf : f a b = 0) :
    False := by
  unfold g at hg
  unfold f at hf
  have hz : 9*b^10=0 := by
    linear_combination
      (364*a^6-3109*a^4*b^2+1535*a^2*b^4-863*b^6)*hg + (436*b^2-91*a^2)*hf
  exact (mul_ne_zero (by norm_num) (pow_ne_zero _ hb)) hz

/-- If both sharp input columns normalize at one tick and have no cubic-horizon
    discrepancy, the four-tick R-input discrepancy is nonzero. The coefficients
    may have arbitrary signs; all four entries are required to be nonzero. -/
theorem fourth_from_third (a b c d : ℝ) (ha : a≠0) (hb : b≠0) (hc : c≠0) (hd : d≠0)
    (hn1 : a^4+b^4=1) (hn2 : c^4+d^4=1)
    (hp : third a b c d=0) (hm : third d c b a=0) : fourth a b c d ≠ 0 := by
  intro h4
  have pref : (-4:ℝ)*a^2*b^6 ≠ 0 :=
    mul_ne_zero (mul_ne_zero (by norm_num) (pow_ne_zero _ ha)) (pow_ne_zero _ hb)
  rcases axes a b c d ha hb hc hd hn1 hn2 hp hm with ⟨h₁,h₂⟩ | ⟨h₁,h₂⟩
  all_goals
    rw [h₁,h₂] at hp h4
    apply incompatible a b hb
    · apply (mul_eq_zero.mp _).resolve_left pref
      unfold g
      unfold third pair at hp
      linear_combination hp
    · apply (mul_eq_zero.mp _).resolve_left pref
      unfold f
      unfold fourth triple at h4
      linear_combination h4

/-- An array written as two input columns (a,b) and (c,d); n is the number
    of forward ticks. x is a physical lattice position, and false is R. -/
def amplitude (a b c d : ℝ) (initial : Bool) : ℕ → ℤ → Bool → ℝ
  | 0, x, rail => if x=0 ∧ rail=initial then 1 else 0
  | n+1, x, false =>
      a * amplitude a b c d initial n (x-1) false +
      c * amplitude a b c d initial n (x-1) true
  | n+1, x, true =>
      b * amplitude a b c d initial n (x+1) false +
      d * amplitude a b c d initial n (x+1) true

/-- At t ticks there are t+1 reachable sites x=t-2j. Compare the fourth
    power of each cell sum with the sum of the fourth powers of its paths.
    The latter propagates by the same linear recurrence with powered entries. -/
def discrepancy (a b c d : ℝ) (initial : Bool) (n : ℕ) : ℝ :=
  ((List.range (n+1)).map fun (j : ℕ) =>
    let x : ℤ := n - 2*(j : ℤ)
    amplitude a b c d initial n x false ^ 4
      + amplitude a b c d initial n x true ^ 4
      - amplitude (a^4) (b^4) (c^4) (d^4) initial n x false
      - amplitude (a^4) (b^4) (c^4) (d^4) initial n x true).sum

set_option maxRecDepth 10000 in
theorem third_boxes (a b c d : ℝ) :
    discrepancy a b c d false 3 = third a b c d ∧
    discrepancy a b c d true 3 = third d c b a := by
  constructor <;> unfold discrepancy <;>
    rw [show List.range (3+1) = [0,1,2,3] from by decide] <;>
    simp only [List.map_cons, List.map_nil, List.sum_cons, List.sum_nil] <;>
    norm_num [amplitude, third, pair] <;> ring

set_option maxRecDepth 10000 in
theorem fourth_boxes (a b c d : ℝ) : discrepancy a b c d false 4 = fourth a b c d := by
  unfold discrepancy
  rw [show List.range (4+1) = [0,1,2,3,4] from by decide]
  simp only [List.map_cons, List.map_nil, List.sum_cons, List.sum_nil]
  norm_num [amplitude, fourth, triple]; ring

theorem sharp_path_obstruction (a b c d : ℝ)
    (ha : a≠0) (hb : b≠0) (hc : c≠0) (hd : d≠0)
    (hn1 : a^4+b^4=1) (hn2 : c^4+d^4=1)
    (hp : discrepancy a b c d false 3=0) (hm : discrepancy a b c d true 3=0) :
    discrepancy a b c d false 4 ≠ 0 := by
  rw [fourth_boxes]
  apply fourth_from_third a b c d ha hb hc hd hn1 hn2
  · rwa [← (third_boxes a b c d).1]
  · rwa [← (third_boxes a b c d).2]

private theorem third_zero_stay (a b c : ℝ) (ha : a ≠ 0) (hb : b ≠ 0) (hc : c ≠ 0) :
    third a b c 0 ≠ 0 := by
  have h : third a b c 0 = 14*(a*b*c)^4 := by unfold third pair; ring
  rw [h]
  exact mul_ne_zero (by norm_num) (pow_ne_zero _ (mul_ne_zero (mul_ne_zero ha hb) hc))

/-- Necessary support condition, now allowing zero entries. A triangular coin
    has a missing direction-change edge. The last case forces alternation. -/
theorem necessary_support (a b c d : ℝ) (hn1 : a^4+b^4=1) (hn2 : c^4+d^4=1)
    (hp : discrepancy a b c d false 3=0) (hm : discrepancy a b c d true 3=0)
    (h4 : discrepancy a b c d false 4=0) :
    b=0 ∨ c=0 ∨ (a=0 ∧ d=0) := by
  by_cases hb : b=0
  · exact Or.inl hb
  by_cases hc : c=0
  · exact Or.inr (Or.inl hc)
  by_cases ha : a=0
  · refine Or.inr (Or.inr ⟨ha,?_⟩)
    by_contra hd
    rw [(third_boxes a b c d).2, ha] at hm
    exact third_zero_stay d c b hd hc hb hm
  by_cases hd : d=0
  · rw [(third_boxes a b c d).1, hd] at hp
    exact False.elim (third_zero_stay a b c ha hb hc hp)
  exact False.elim (sharp_path_obstruction a b c d ha hb hc hd hn1 hn2 hp hm h4)

#print axioms necessary_support

end FourthPowerSharp
