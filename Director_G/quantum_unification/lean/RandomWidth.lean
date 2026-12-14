import RayChain

/- An ordered list of prime tests and a bit per test. True means a false
   positive on one specified output. After the list, no further false
   positives are possible on that input and that coordinate. The bounds
   below use the divisibility conclusion as a premise. -/
namespace Routes
noncomputable section
theorem prime_hit {a b p r : ℤ} (root : p ∣ r*r+1)
    (hit : p ∣ a+r*b) : p ∣ a*a+b*b := by
  obtain ⟨u,hu⟩ := root
  obtain ⟨v,hv⟩ := hit
  refine ⟨v*(a-r*b)+u*b*b, ?_⟩
  calc
    _ = (a+r*b)*(a-r*b) + (r*r+1)*b*b := by ring
    _ = _ := by rw [hu,hv]; ring

theorem both_hits {a b p r k : ℤ} (odd : p=2*k+1)
    (root : p ∣ r*r+1) (plus : p ∣ a+r*b) (minus : p ∣ a-r*b) :
    p^2 ∣ a*a+b*b := by
  obtain ⟨u,hu⟩ := root
  obtain ⟨v,hv⟩ := plus
  obtain ⟨w,hw⟩ := minus
  have ha : 2*a=p*(v+w) := by linarith
  have hb : 2*b=p*(2*b*u-r*(v-w)) := by
    calc
      _ = 2*b*(r*r+1)-r*((a+r*b)-(a-r*b)) := by ring
      _ = _ := by rw [hu,hv,hw]; ring
  have cancel (z t : ℤ) (h : 2*z=p*t) : p ∣ z := by
    refine ⟨z-k*t,?_⟩
    calc
      _ = p*z - k*(2*z) := by rw [odd]; ring
      _ = _ := by rw [h]; ring
  obtain ⟨a',ha'⟩ := cancel _ _ ha
  obtain ⟨b',hb'⟩ := cancel _ _ hb
  exact ⟨a'*a'+b'*b',by rw [ha',hb']; ring⟩

abbrev Trial := ℕ × Bool

def scarce : List Trial → Prop
  | [] => True
  | (p,_)::l => 2 ≤ p ∧ scarce l

def cost : List Trial → ℝ
  | [] => 1
  | (p,b)::l => if b then (p:ℝ)*cost l else cost l

def miss : List Trial → ℝ
  | [] => 1
  | (p,b)::l => if b then miss l/p else (p-1+miss l)/p

theorem cost_cases (l : List Trial) (h : scarce l) :
    (cost l = 1 ∧ miss l = 1) ∨ 2 ≤ cost l := by
  induction l with
  | nil => left; simp [cost,miss]
  | cons a l ih =>
    obtain ⟨p,b⟩ := a
    obtain ⟨hp,hl⟩ := h
    have hp' : (2:ℝ) ≤ p := by exact_mod_cast hp
    cases b <;> simp only [cost,miss, Bool.false_eq_true, ↓reduceIte]
    · rcases ih hl with ⟨hc,hm⟩|hc
      · left
        rw [hc,hm,sub_add_cancel, div_self (by linarith : (p:ℝ) ≠ 0)]
        exact ⟨rfl,rfl⟩
      · right; exact hc
    · right
      rcases ih hl with ⟨hc,_⟩|hc
      · simpa [hc] using hp'
      · nlinarith

theorem collision_tail (l : List Trial) (h : scarce l) :
    0 < miss l ∧ 1 ≤ cost l * miss l := by
  induction l with
  | nil => norm_num [cost,miss]
  | cons a l ih =>
    obtain ⟨p,b⟩ := a
    obtain ⟨hp,hl⟩ := h
    have hp' : (2:ℝ) ≤ p := by exact_mod_cast hp
    have pos : (0:ℝ) < p := by linarith
    obtain ⟨hm,hc⟩ := ih hl
    cases b <;> simp only [cost,miss, Bool.false_eq_true, ↓reduceIte]
    · have half : (1:ℝ)/2 ≤ ((p:ℝ)-1+miss l)/p := by
        rw [le_div_iff₀ pos]
        linarith
      constructor
      · linarith
      · rcases cost_cases l hl with ⟨ct,mt⟩|ct
        · rw [ct,mt,sub_add_cancel,div_self pos.ne']
          norm_num
        · nlinarith
    · constructor
      · exact div_pos hm pos
      · rw [← mul_div_assoc, le_div_iff₀ pos]
        nlinarith [mul_le_mul_of_nonneg_left hc pos.le]

/-- Bound one component using the probability a false indication is avoided.
    k is the least level minus one. The output is between 1/6 and the
    axis-mixture upper bound. -/
theorem random_coordinate {l : List Trial} (h : scarce l)
    {k : ℕ} (small : cost l ≤ (2:ℝ)^k)
    {q t : ℝ} (lo : 1/6 ≤ q) (hi : q ≤ (2 - miss l)/3)
    (low : 1 - 3*t ≤ (1:ℝ) / 2^k) (up : t ≤ 1/2) :
    |q - t| ≤ 1/3 := by
  obtain ⟨hm, hc⟩ := collision_tail l h
  have hpos : (0:ℝ) < 2^k := by positivity
  have htail : (1:ℝ)/2^k ≤ miss l := by
    rw [div_le_iff₀ hpos]
    nlinarith [mul_le_mul_of_nonneg_right small hm.le]
  rw [abs_le]
  constructor <;> linarith

theorem necessary_tail {n : ℕ} {ε τ : ℝ}
    (h : 1 - alt (2*n) ≤ 2*ε + τ) (he : ε ≤ 1/3) :
    (1/4:ℝ)^n/3 ≤ τ := by
  rw [even_formula] at h
  linarith

theorem level_mixture {z : ℝ} :
    (1-z)*((1+z)/3) + z*(z/6) = 1/3 - z^2/6 := by ring

#print axioms prime_hit
#print axioms both_hits
#print axioms cost_cases
#print axioms collision_tail
#print axioms random_coordinate
#print axioms necessary_tail
#print axioms level_mixture
end
end Routes
