import Mathlib.Data.Matrix.Mul
import Mathlib.Data.Real.Basic
import Mathlib.Analysis.SpecialFunctions.Exp
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.FieldSimp

open scoped BigOperators
namespace LinearContrast

/- The representation, geometric limit and directed enclosures are
   inputs to these results. The first two equalities encode the
   two active constraints. All values are normalized to one weight. -/

theorem vertex {h h₀ l l₀ : ℝ} (h₁ : 0 < l₀) (h₂ : l₀ < l) :
    let a := (h-h₀)/(l-l₀)
    let b := h₀/l₀-a
    (a+b)*l₀=h₀ ∧ a*l+b*l₀=h := by
  dsimp only
  have h₃ : l-l₀ ≠ 0 := (sub_pos.mpr h₂).ne'
  have h₄ : l₀ ≠ 0 := h₁.ne'
  constructor <;> field_simp <;> ring

lemma dual_identity (a b a' b' l l₀ U V : ℝ) :
    (l-l₀)*(a'*U+b'*V-(a*U+b*V)) =
      (V*l-U*l₀)*(a'+b'-(a+b)) + (U-V)*(a'*l+b'*l₀-(a*l+b*l₀)) := by
  ring

theorem optimal {a b a' b' l l₀ U V : ℝ}
    (hl : l₀ < l) (h : V < U) (k : U*l₀ < V*l)
    (h₁ : a+b ≤ a'+b') (h₂ : a*l+b*l₀ ≤ a'*l+b'*l₀) :
    a*U+b*V ≤ a'*U+b'*V := by
  have p := add_nonneg
    (mul_nonneg (sub_nonneg.mpr k.le) (sub_nonneg.mpr h₁))
    (mul_nonneg (sub_nonneg.mpr h.le) (sub_nonneg.mpr h₂))
  rw [← dual_identity] at p
  exact sub_nonneg.mp (nonneg_of_mul_nonneg_right p (sub_pos.mpr hl))

theorem unique {a b a' b' l l₀ U V : ℝ}
    (hl : l₀ < l) (h : V < U) (k : U*l₀ < V*l)
    (h₁ : a+b ≤ a'+b') (h₂ : a*l+b*l₀ ≤ a'*l+b'*l₀)
    (eq : a'*U+b'*V ≤ a*U+b*V) :
    a'=a ∧ b'=b := by
  have q := (optimal hl h k h₁ h₂).antisymm eq
  have p := dual_identity a b a' b' l l₀ U V
  rw [q, sub_self, mul_zero] at p
  have x : a+b = a'+b' := by
    refine h₁.eq_or_lt.resolve_right ?_
    intro h'
    exact (ne_of_lt (add_pos_of_pos_of_nonneg
      (mul_pos (sub_pos.mpr k) (sub_pos.mpr h'))
      (mul_nonneg (sub_nonneg.mpr h.le) (sub_nonneg.mpr h₂)))) p
  rw [x,sub_self,mul_zero,zero_add] at p
  have v := (mul_eq_zero.mp p.symm).resolve_left (sub_pos.mpr h).ne'
  have z : (a'-a)*(l-l₀)=0 := by
    linear_combination v + l₀*x
  have u := sub_eq_zero.mp ((mul_eq_zero.mp z).resolve_right (sub_pos.mpr hl).ne')
  exact ⟨u, by linarith⟩

lemma compact_gap {h l lo a b t H L c d R S : ℝ}
    (p : a*l+b*lo=h) (ht : 0 < t)
    (u : h-H = t*c+R) (v : l-L = t*d+S)
    (hu : 0 ≤ R) (hv : a*S ≤ t/10000)
    (w : 1/10000 < c-a*d) :
    H < a*L+b*lo := by
  have j := mul_lt_mul_of_pos_left w ht
  have z : a*(l-L) = a*(t*d+S) := congrArg (a*·) v
  linarith only [p,u,hu,hv,z,j]

lemma charge {h l lo a b H L Z : ℝ}
    (ha : 0 ≤ a) (hb : 0 ≤ b) (he : h ≤ a*l+b*lo)
    (u : H ≤ h) (v : l ≤ L) (w : lo ≤ Z) :
    H ≤ a*L+b*Z := by
  exact le_trans (u.trans he) (add_le_add
    (mul_le_mul_of_nonneg_left v ha) (mul_le_mul_of_nonneg_left w hb))

lemma matched_total {ι : Type*} [Fintype ι] (x y z : ι → ℝ)
    (e : Equiv.Perm ι) (a b : ℝ)
    (h : ∀ i, x i ≤ a*y (e i) + b*z i) :
    (∑ i, x i) ≤ a * ∑ i, y i + b * ∑ i, z i := by
  rw [← Equiv.sum_comp e y, Finset.mul_sum, Finset.mul_sum,
    ← Finset.sum_add_distrib]
  exact Finset.sum_le_sum fun i _ => h i

theorem sound {a b G r s x y z X Y Z : ℝ}
    (ha : 0 ≤ a) (hb : 0 ≤ b) (hg : 0 < G) (hr : 0 < r) (hs : 0 < s)
    (h : x ≤ a*y+b*z)
    (hx : X ≤ r*G*x) (hy : s*G*y ≤ Y) (hz : s*G*z ≤ Z) :
    s*X ≤ r*(a*Y+b*Z) := by
  have j := mul_le_mul_of_nonneg_left h (mul_pos hs (mul_pos hr hg)).le
  have k := mul_le_mul_of_nonneg_left hx hs.le
  have u := mul_le_mul_of_nonneg_left hy (mul_nonneg hr.le ha)
  have v := mul_le_mul_of_nonneg_left hz (mul_nonneg hr.le hb)
  linarith only [j,k,u,v]

theorem loss_threshold {delta k n : ℝ}
    (hp : 0 < delta) (hk : k < 0) :
    0 < (1-2*n)*delta + n*k ↔ n < delta/(2*delta-k) := by
  rw [lt_div_iff₀ (show 0 < 2*delta-k by linarith)]
  constructor <;> intro g <;> linarith

theorem uniform_population {a b v x y z : ℝ}
    (h : x ≤ a*y+b*z) (k : 1 ≤ a+b)
    (p : 0 ≤ v) (q : 2*v ≤ 1) :
    v+(1-2*v)*x ≤ a*(v+(1-2*v)*y)+b*(v+(1-2*v)*z) := by
  have g := mul_le_mul_of_nonneg_left h (sub_nonneg.mpr q)
  have j := mul_le_mul_of_nonneg_left k p
  linarith only [g,j]

theorem gain_cutoff {x y e : ℝ} (hx : 0 < x)
    (hy : 0 < y) (ep : 0 ≤ e) (em : e < 1) :
    (1+e)^2 * y^2 < (1-e)^2*x^2 ↔ e < (x-y)/(x+y) := by
  rw [lt_div_iff₀ (add_pos hx hy), ← mul_pow, ← mul_pow]
  rw [sq_lt_sq, abs_of_pos (mul_pos (by linarith) hy),
    abs_of_pos (mul_pos (by linarith) hx)]
  constructor <;> intro g <;> linarith

theorem round_comoving {L U V : ℝ}
    (hl : 87690153 ≤ 10000000 * L)
    (hu : 10000000*U ≤ 75070798) (hv : 10000000*V ≤ 1566452) :
    95/1000 < (49/50)*L - (2601/2450) *
      ((1063859/1000000)*U+(119520/1000000)*V) := by
  linarith

theorem round_physical {L U V : ℝ}
    (hl : 87629531 ≤ 10000000 * L)
    (hu : 10000000*U ≤ 75116091) (hv : 10000000*V ≤ 1575671) :
    75/1000 < (49/50)*L - (2601/2450) *
      ((1064633/1000000)*U+(132798/1000000)*V) := by
  linarith

#print axioms vertex
#print axioms dual_identity
#print axioms optimal
#print axioms unique
#print axioms compact_gap
#print axioms charge
#print axioms matched_total
#print axioms sound
#print axioms loss_threshold
#print axioms uniform_population
#print axioms gain_cutoff
#print axioms round_comoving
#print axioms round_physical

end LinearContrast
