import Mathlib.Data.Matrix.Mul
import Mathlib.Data.Real.Basic
import Mathlib.Analysis.SpecialFunctions.Exp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.NormNum

open scoped BigOperators
namespace PhysicalDetector

/-- Changing from variables (s,z) to (l^2 S,l Z) and converting
    comoving volume to physical volume leaves a constant density factor. -/
theorem bin_transport {a : ℝ} (ha : 0 < a) :
    ((5*a/6)^2 * (5*a/6)) / a^3 = (5/6 : ℝ)^3 := by
  have h : a ≠ 0 := ha.ne'
  field_simp
  ring

theorem kinetic {p h e : ℝ} :
    (p+e)-(h+e) = p-h ∧ (p+e)-(-h+e) = p-h+2*h := by
  constructor <;> ring

/-- The signed multiplicities reduce to algebraic identities. We leave
    equality of the representation-theoretic characters to the text. -/
theorem defect {R : Type*} [CommRing R]
    (a b u v d e : R) (h : d*e=1) :
    2*((a+u)*(b+v)+d*b+a*u+e+e*a+b*v+d) -
      ((u*v-1+2*a*(u+v)+3*a+3*e+e*(a^2-d*b))+
       (v*u-1+2*b*(v+u)+3*b+3*d+d*(b^2-e*a))) =
    (1-a+d*b-d)*(1-b+e*a-e) := by
  linear_combination (2*a+2*b-a*b-1)*h

lemma trilinear {R : Type*} [CommRing R]
    (x y z b : R) (h : x*y*z*b=x*y+y*z+z*x) :
    1-(x+y+z)+x*y*z*b-x*y*z=(1-x)*(1-y)*(1-z) := by
  rw [h]
  ring

lemma pair_factor {R : Type*} [CommRing R] {x y : R} (h : x*y=1) :
    (1-x)*(1-y)=2-x-y := by
  linear_combination h

lemma charged_identity {x w r h V d m z : ℝ}
    (u : x^2 = w^2+V) (v : r^2=h^2+(m*d)^2) (a : w=z+2*h)
    (p : 0 < x+w) (q : 0 < r+h) :
    x-2*r=z+V/(x+w)-2*(m*d)^2/(r+h) := by
  have A : V/(x+w) = x-w := by
    rw [div_eq_iff p.ne']
    linarith
  have B : (m*d)^2/(r+h) = r-h := by
    rw [div_eq_iff q.ne']
    linarith
  rw [A,mul_div_assoc,B]
  linarith

lemma neutral_identity {x y b d m : ℝ}
    (u : x^2=b+(m*(1-d))^2) (v : y^2=b+(m*(1+d))^2)
    (p : 0 < x+m*(1-d)) (q : 0 < y+m*(1+d)) (s : 0 < y+x) :
    2*m*d+x-y =
      b*(2*m*d+4*m*m*d/(y+x))/((x+m*(1-d))*(y+m*(1+d))) := by
  have h : 4*m*m*d/(y+x) = y-x := by
    rw [div_eq_iff s.ne']
    linarith
  have A : x-m*(1-d) = b/(x+m*(1-d)) := by
    rw [eq_div_iff p.ne']
    linarith
  have B : y-m*(1+d) = b/(y+m*(1+d)) := by
    rw [eq_div_iff q.ne']
    linarith
  rw [h]
  calc
    _ = (x-m*(1-d))-(y-m*(1+d)) := by ring
    _ = _ := by
      rw [A,B,div_sub_div _ _ p.ne' q.ne']
      ring

lemma exp_interval (x : ℝ) (n : ℕ) (hn : 0 < n)
    (hl : - (n:ℝ) < x) (hu : x < n) :
    (1+x/n)^n ≤ Real.exp x ∧ Real.exp x ≤ (1-x/n)⁻¹ ^ n := by
  have h : (0:ℝ) < n := by exact_mod_cast hn
  have A : 0 < 1+x/n := by
    have a : -1 < x/n := (lt_div_iff₀ h).mpr (by linarith)
    linarith
  have B : 0 < 1-x/n := by
    have b : x/n < 1 := (div_lt_iff₀ h).mpr (by linarith)
    linarith
  have h1 : 1+x/n ≤ Real.exp (x/n) := by
    linarith [Real.add_one_le_exp (x/n)]
  have h2 : Real.exp (x/n) ≤ (1-x/n)⁻¹ := by
    have u : 1-x/n ≤ (Real.exp (x/n))⁻¹ := by
      rw [← Real.exp_neg]
      linarith [Real.add_one_le_exp (-(x/n))]
    simpa using one_div_le_one_div_of_le B u
  have he : (Real.exp (x/n))^n = Real.exp x := by
    rw [← Real.exp_nat_mul, mul_div_cancel₀ _ h.ne']
  rw [← he]
  exact ⟨pow_le_pow_left₀ A.le h1 n, pow_le_pow_left₀ (Real.exp_pos _).le h2 n⟩

lemma spin_prefactor {x y u v : ℝ} (p : x^2-u^2=y^2-v^2) :
    ((v-u-x+y)/2)*(x-u)=((v-u+x-y)/2)*(y+v) := by
  linear_combination - p/2

/- The component comparisons are supplied by interval calculations.
   We explicitly allow an independent matching of the neutral exposure. -/
def reading (g ideal actual : ℝ) : Prop :=
  49 * g * ideal ≤ 50 * actual ∧ 50 * actual ≤ 51 * g * ideal

def matched (a b off : ℝ) : Prop :=
  (1000*a ≤ 1073*b ∧ 0 ≤ off) ∨
  (1000*a ≤ 1198*b ∧ 1000*a ≤ 1198*off)

lemma contribution {a b off : ℝ} (h : matched a b off) :
    1000*a ≤ 1073*b + 125*off := by
  rcases h with ⟨h₁,h₂⟩ | ⟨h₁,h₂⟩ <;> linarith

lemma sum_bound {ι : Type*} [Fintype ι] (a b u : ι → ℝ) (e o : Equiv.Perm ι)
    (h : ∀ i, matched (a i) (b (e i)) (u (o i))) :
    1000 * ∑ i, a i ≤ 1073 * ∑ i, b i + 125 * ∑ i, u i := by
  rw [← Equiv.sum_comp e b, ← Equiv.sum_comp o u, Finset.mul_sum, Finset.mul_sum, Finset.mul_sum,
    ← Finset.sum_add_distrib]
  exact Finset.sum_le_sum fun i _ => contribution (h i)

theorem universal {ι : Type*} [Fintype ι] (a b u : ι → ℝ) (e o : Equiv.Perm ι)
    (h : ∀ i, matched (a i) (b (e i)) (u (o i)))
    {g x y z : ℝ} (hg : 0 < g) (hx : reading g (∑ i, a i) x)
    (hy : reading g (∑ i, b i) y) (hz : reading g (∑ i, u i) z) :
    49000*x ≤ 51*(1073*y + 125*z) := by
  have h₀ := mul_le_mul_of_nonneg_left (sum_bound a b u e o h) hg.le
  linarith only [h₀,hx.2,hy.1,hz.1]

theorem rejection {a b u g x y z : ℝ}
    (ha : 87629 ≤ 10000*a) (hb : 10000*b ≤ 75117) (hu : 10000*u ≤ 1576)
    (hg : 0 < g) (hx : reading g a x) (hy : reading g b y)
    (hz : reading g u z) :
    51*(1073*y + 125*z) + 441*g < 49000*x := by
  have h₁ := mul_le_mul_of_nonneg_left ha hg.le
  have h₂ := mul_le_mul_of_nonneg_left hb hg.le
  have h₃ := mul_le_mul_of_nonneg_left hu hg.le
  linarith only [h₁,h₂,h₃,hx.1,hy.2,hz.2,hg]

def score (x y z : ℝ) := 49000*x - 51*(1073*y+125*z)

lemma additive {x y z X Y Z e : ℝ}
    (hx : |x-X| ≤ e) (hy : |y-Y| ≤ e) (hz : |z-Z| ≤ e) :
    |score x y z - score X Y Z| ≤ 110098*e := by
  unfold score
  rw [abs_le] at hx hy hz ⊢
  constructor <;> linarith

theorem buffered {x y z X Y Z e g : ℝ}
    (hx : |x-X| ≤ e) (hy : |y-Y| ≤ e) (hz : |z-Z| ≤ e)
    (hg : 0 < g) (he : 500*e ≤ g) :
    (score x y z ≤ 0 → score X Y Z ≤ 110098*e) ∧
    (441*g < score x y z → 110098*e < score X Y Z) := by
  have h := abs_le.mp (additive hx hy hz)
  constructor <;> intro u <;> linarith

/- The bound treats the three exposures independently, not as repeated
   measurements at one common set of input values. -/
theorem monotone_corners {ι : Type*} [Fintype ι]
    (B : ι → ℝ → ℝ) (m : ι → ℝ)
    (limits : ∀ i, 995/1000 ≤ m i ∧ m i ≤ 1005/1000)
    (hm : ∀ i, AntitoneOn (B i) (Set.Icc (995/1000) (1005/1000))) :
    (∑ i, B i (1005/1000)) ≤ (∑ i, B i (m i)) ∧
    (∑ i, B i (m i)) ≤ (∑ i, B i (995/1000)) := by
  constructor
  · exact Finset.sum_le_sum fun i _ =>
      hm i (limits i) ⟨by norm_num,le_rfl⟩ (limits i).2
  · exact Finset.sum_le_sum fun i _ =>
      hm i ⟨le_rfl,by norm_num⟩ (limits i) (limits i).1

lemma gauss_fourth {h f v z : ℝ}
    (p : |v| ≤ h^4*f/5) (q : |z| ≤ h^4*f/9) :
    |v-z| ≤ (14/45)*h^4*f := by
  rw [abs_le] at p q ⊢
  constructor <;> linarith

#print axioms bin_transport
#print axioms kinetic
#print axioms defect
#print axioms trilinear
#print axioms pair_factor
#print axioms charged_identity
#print axioms neutral_identity
#print axioms exp_interval
#print axioms spin_prefactor
#print axioms contribution
#print axioms sum_bound
#print axioms universal
#print axioms rejection
#print axioms additive
#print axioms buffered
#print axioms monotone_corners
#print axioms gauss_fourth

end PhysicalDetector
