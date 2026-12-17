import Mathlib.Data.Matrix.Mul
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.NormNum

open scoped BigOperators
namespace ReadoutWitness

/-! This file takes the scalar bounds in the manuscript as hypotheses.
    The index set contains the symmetrized matter components. An arbitrary
    permutation is allowed to match their labels between the two fields. -/

def reading (g ideal actual : ℝ) : Prop :=
  49 * g * ideal ≤ 50 * actual ∧ 50 * actual ≤ 51 * g * ideal

def matched (a b off : ℝ) : Prop :=
  (1000*a ≤ 1073*b ∧ 0 ≤ off) ∨
  (1000*a ≤ 1184*b ∧ 1000*a ≤ 1184*off)

lemma contribution {a b off : ℝ} (h : matched a b off) :
    1000*a ≤ 1073*b + 111*off := by
  rcases h with ⟨h₁,h₂⟩ | ⟨h₁,h₂⟩ <;> linarith

lemma sum_bound {ι : Type*} [Fintype ι] (a b u : ι → ℝ) (e : Equiv.Perm ι)
    (h : ∀ i, matched (a i) (b (e i)) (u i)) :
    1000 * ∑ i, a i ≤ 1073 * ∑ i, b i + 111 * ∑ i, u i := by
  rw [← Equiv.sum_comp e b, Finset.mul_sum, Finset.mul_sum, Finset.mul_sum,
    ← Finset.sum_add_distrib]
  exact Finset.sum_le_sum fun i _ => contribution (h i)

theorem universal {ι : Type*} [Fintype ι] (a b u : ι → ℝ) (e : Equiv.Perm ι)
    (h : ∀ i, matched (a i) (b (e i)) (u i))
    {g x y z : ℝ} (hg : 0 < g) (hx : reading g (∑ i, a i) x)
    (hy : reading g (∑ i, b i) y) (hz : reading g (∑ i, u i) z) :
    49000*x ≤ 51*(1073*y + 111*z) := by
  have h₀ := mul_le_mul_of_nonneg_left (sum_bound a b u e h) hg.le
  linarith only [h₀,hx.2,hy.1,hz.1]

theorem rejection {a b u g x y z : ℝ}
    (ha : 8769 ≤ 1000*a) (hb : 10000*b ≤ 75071) (hu : 10000*u ≤ 1567)
    (hg : 0 < g) (hx : reading g a x) (hy : reading g b y)
    (hz : reading g u z) :
    51*(1073*y + 111*z) + 1127*g < 49000*x := by
  have h₁ := mul_le_mul_of_nonneg_left ha hg.le
  have h₂ := mul_le_mul_of_nonneg_left hb hg.le
  have h₃ := mul_le_mul_of_nonneg_left hu hg.le
  linarith only [h₁,h₂,h₃,hx.1,hy.2,hz.2,hg]

lemma small_ratio {charged neutral second a b : ℝ}
    (hc : 0 ≤ charged) (hn : 16*neutral ≤ 82*charged)
    (hm : 92*charged ≤ 1000*second)
    (ha : 1000000*a ≤ 1066000*second + 1741*neutral)
    (hb : 1000000*b ≥ 1000000*second + 1470*neutral) :
    1000*a ≤ 1075*b := by
  linarith

lemma bounded {a b g x y : ℝ} (hab : 100000*a ≤ 107813*b) (hb : 0 < b)
    (hg : 0 < g) (hx : reading g a x) (hy : reading g b y) :
    5000*x < 5611*y := by
  have h₀ := mul_le_mul_of_nonneg_left hab hg.le
  linarith only [h₀,hx.2,hy.1,mul_pos hg hb]

lemma alternative {a b g x y : ℝ} (ha : 8769 ≤ 1000*a) (hb : 10000*b ≤ 75071)
    (hg : 0 < g) (hx : reading g a x) (hy : reading g b y) :
    5611*y < 5000*x := by
  have h₁ := mul_le_mul_of_nonneg_left ha hg.le
  have h₂ := mul_le_mul_of_nonneg_left hb hg.le
  linarith only [h₁,h₂,hx.1,hy.2,hg]

lemma affine_padding {t a b c d R : ℝ} (h0 : 0 ≤ t) (h1 : t ≤ 1)
    (hab : a ≤ R*b) (hcd : c ≤ R*d) :
    (1-t)*a + t*c ≤ R*((1-t)*b + t*d) := by
  have u := mul_le_mul_of_nonneg_left hab (sub_nonneg.mpr h1)
  have v := mul_le_mul_of_nonneg_left hcd h0
  linarith only [u,v]

/- The D=50 counterexample uses endpoint data with independent drift.
   The next two lemmas keep the positive lower and upper interval edges. -/
lemma overlap_edges {a b h l : ℝ}
    (ha : 876900 ≤ 100000*a ∧ 100000*a ≤ 876903)
    (hb : 750707 ≤ 100000*b ∧ 100000*b ≤ 750709)
    (hh : 98778 ≤ 100000*h ∧ 100000*h ≤ 98779)
    (hl : 91591 ≤ 100000*l ∧ 100000*l ≤ 91593) :
    51*b*h ≤ 49*a*l ∧ 49^2*a*l ≤ 51^2*b*h := by
  have h1 : 750707*98778 ≤ 100000*b*(100000*h) :=
    mul_le_mul hb.1 hh.1 (by norm_num) (by linarith [hb.1])
  have h2 : 100000*b*(100000*h) ≤ 750709*98779 :=
    mul_le_mul hb.2 hh.2 (by linarith [hh.1]) (by norm_num)
  have h3 : 876900*91591 ≤ 100000*a*(100000*l) :=
    mul_le_mul ha.1 hl.1 (by norm_num) (by linarith [ha.1])
  have h4 : 100000*a*(100000*l) ≤ 876903*91593 :=
    mul_le_mul ha.2 hl.2 (by linarith [hl.1]) (by norm_num)
  constructor <;> linarith only [h1,h2,h3,h4]

theorem coincidence {a b h l : ℝ}
    (ha : 876900 ≤ 100000*a ∧ 100000*a ≤ 876903)
    (hb : 750707 ≤ 100000*b ∧ 100000*b ≤ 750709)
    (hh : 98778 ≤ 100000*h ∧ 100000*h ≤ 98779)
    (hl : 91591 ≤ 100000*l ∧ 100000*l ≤ 91593) :
    ∃ g x y, 0 < g ∧ reading 1 a x ∧ reading 1 b y ∧ reading g h x ∧ reading g l y := by
  obtain ⟨lo,hi⟩ := overlap_edges ha hb hh hl
  have a₀ : 0 < a := by linarith [ha.1]
  have b₀ : 0 < b := by linarith [hb.1]
  have h₀ : 0 < h := by linarith [hh.1]
  have l₀ : 0 < l := by linarith [hl.1]
  let g := 51*b/(49*l)
  have g₀ : 0 < g := div_pos (by linarith) (by linarith)
  have d : 49*l*g = 51*b :=
    mul_div_cancel₀ _ (by linarith : 49*l ≠ 0)
  refine ⟨g, 49*a/50, 51*b/50, g₀, ?_, ?_, ?_, ?_⟩
  · constructor <;> linarith
  · constructor <;> linarith
  · constructor
    · apply le_of_mul_le_mul_right _ l₀
      linear_combination h*d + lo
    · apply le_of_mul_le_mul_right _ l₀
      linear_combination (hi - 51*h*d) / 49
  · constructor <;> nlinarith [mul_pos g₀ l₀]

/-- Compare the maximum rival ratio h/l to the minimum alternative a/b.
    Positive error factors have endpoints 1±e. -/
theorem cutoff {a b h l r t e : ℝ}
    (hr : r^2 = a*l) (ht : t^2 = b*h)
    (pr : 0 < r) (pt : 0 < t) (he : 0 ≤ e) (he' : e < 1) :
    (1+e)^2*b*h < (1-e)^2*a*l ↔ e < (r-t)/(r+t) := by
  have p : 0 < r+t := by linarith
  have u : 0 < (1+e)*t := mul_pos (by linarith) pt
  have v : 0 < (1-e)*r := mul_pos (by linarith) pr
  rw [mul_assoc, mul_assoc ((1-e)^2), ← hr, ← ht, ← mul_pow, ← mul_pow,
    sq_lt_sq₀ u.le v.le, lt_div_iff₀ p]
  constructor <;> intro q <;> linarith

lemma equality_case {a b h l v z : ℝ} (hp : 0 < v*l)
    (touch : z^2*b*h = v^2*a*l) :
    z*b/(v*l)*(v*l) = z*b ∧ z*b/(v*l)*(z*h) = v*a := by
  constructor
  · exact div_mul_cancel₀ _ hp.ne'
  · rw [div_mul_eq_mul_div,div_eq_iff hp.ne']
    linear_combination touch

def score (x y z : ℝ) := 49000*x - 51*(1073*y+111*z)

lemma additive {x y z X Y Z e : ℝ}
    (hx : |x-X| ≤ e) (hy : |y-Y| ≤ e) (hz : |z-Z| ≤ e) :
    |score x y z - score X Y Z| ≤ 109384*e := by
  unfold score
  rw [abs_le] at hx hy hz ⊢
  constructor <;> linarith

theorem buffered {x y z X Y Z e g : ℝ}
    (hx : |x-X| ≤ e) (hy : |y-Y| ≤ e) (hz : |z-Z| ≤ e)
    (hg : 0 < g) (he : 200*e ≤ g) :
    (score x y z ≤ 0 → score X Y Z ≤ 109384*e) ∧
    (1127*g < score x y z → 109384*e < score X Y Z) := by
  have h := abs_le.mp (additive hx hy hz)
  constructor <;> intro u <;> linarith

/-- A different unconstrained positive gain at each shot can fit any
    prescribed positive signal. -/
lemma arbitrary_gain {x y : ℝ} (hx : 0 < x) (hy : 0 < y) :
    ∃ g, 0 < g ∧ reading g x y := by
  refine ⟨y/x, div_pos hy hx, ?_⟩
  have h := div_mul_cancel₀ y hx.ne'
  constructor <;> linarith

#print axioms contribution
#print axioms sum_bound
#print axioms universal
#print axioms rejection
#print axioms small_ratio
#print axioms bounded
#print axioms alternative
#print axioms affine_padding
#print axioms overlap_edges
#print axioms coincidence
#print axioms cutoff
#print axioms equality_case
#print axioms additive
#print axioms buffered
#print axioms arbitrary_gain

end ReadoutWitness
