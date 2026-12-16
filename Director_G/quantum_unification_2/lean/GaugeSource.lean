import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.NormNum
import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Module.LinearMap.Basic
import Mathlib.Data.Finset.Basic
import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Data.Nat.Totient
import Mathlib.Data.Nat.Factorization.Induction

namespace GaugeSource

/- Polarizing data from real simple bivectors on a Hermitian vector
   space. The form tensor is symmetric between alternating pairs and
   invariant when both slots of the first pair are rotated together. -/
section Forms
variable {X : Type*} [AddCommGroup X]

structure Tensor (X : Type*) [AddCommGroup X] where
  ev : X → X → X → X → ℝ
  add1 : ∀ a b c d e, ev (a+b) c d e = ev a c d e + ev b c d e
  add2 : ∀ a b c d e, ev a (b+c) d e = ev a b d e + ev a c d e
  skew : ∀ a b c d, ev a b c d = -ev b a c d
  symm : ∀ a b c d, ev a b c d = ev c d a b

variable (T : Tensor X)

theorem addThird (x y a b z : X) :
    T.ev x y (a+b) z = T.ev x y a z + T.ev x y b z := by
  rw [T.symm,T.add1,T.symm a,T.symm b]

theorem addFourth (x y z a b : X) :
    T.ev x y z (a+b) = T.ev x y z a + T.ev x y z b := by
  rw [T.symm,T.add2,T.symm z a,T.symm z b]

theorem twice (zero : ∀ x y, T.ev x y x y = 0) (x y z : X) :
    T.ev x y x z = 0 := by
  have h := zero x (y+z)
  rw [T.add2,addFourth,addFourth,T.symm x z x y] at h
  linarith only [zero x y,zero x z,h]

theorem flip (zero : ∀ x y, T.ev x y x y = 0) (x y z w : X) :
    T.ev x y z w = - T.ev z y x w := by
  have h := twice T zero (x+z) y w
  rw [T.add1,addThird,addThird] at h
  linarith only [twice T zero x y w,twice T zero z y w,h]

theorem simpleDetermines (zero : ∀ x y, T.ev x y x y = 0)
    (J : X → X) (rot : ∀ x y z w, T.ev (J x) y z w = - T.ev x (J y) z w)
    (onto : Function.Surjective J) (a b c d : X) :
    T.ev a b c d = 0 := by
  obtain ⟨x,rfl⟩ := onto a
  have h : ∀ x y z, T.ev x (J y) z d = - T.ev x y (J z) d := by
    intro x y z
    linarith only [flip T zero x (J y) z d,rot z y x d, flip T zero (J z) y x d]
  linarith only [rot x b c d,h x b c,T.skew (J x) b c d,h b x c,T.skew b x (J c) d]

end Forms

theorem twoSums {a b c d : ℝ} (h : a + b = c + d) :
    a^2+b^2-(c^2+d^2) = 2*(a-c)*(a-d) := by
  linear_combination (b+c+d-a)*h

theorem samePair {a b c d : ℝ} (s : a + b = c + d)
    (e : a^2 + b^2 = c^2 + d^2) : a = c ∨ a = d := by
  have t : (a-c)*(a-d)=0 := by linarith only [e,twoSums s]
  exact (mul_eq_zero.mp t).imp sub_eq_zero.mp sub_eq_zero.mp

/- For two loops with windings 1 and 2, cancel any quadratic trace,
   including its dependence on the path. -/
theorem twoWind (y t u v : ℝ) :
    (496 - 30*(4*y) + (36/24)*(16*t) + u)
      - 4*(496 - 30*y + (36/24)*t + v) + 3*496 = 18*t + u-4*v := by ring

theorem totalSource (g h f p : ℝ)
    (e : g + h = 16*p - 4*f) :
    60*g+60*h = 960*p-240*f := by linarith

theorem traceTensor (x y z : ℝ) :
    12*(x*y+z*z+z*z) = 12*x*y+24*z^2 := by ring

/- Only the four projective coordinate points are singular for the
   elementary symmetric cubic in four variables. -/
theorem sixTerms (a b c d : ℝ)
    (ha : b*c+b*d+c*d=0) (hb : a*c+a*d+c*d=0)
    (hc : a*b+a*d+b*d=0) (hd : a*b+a*c+b*c=0) :
    a*b=0 ∧ a*c=0 ∧ a*d=0 ∧ b*c=0 ∧ b*d=0 ∧ c*d=0 := by
  have h₁ : a*b=c*d := by linarith
  have h₂ : a*c=b*d := by linarith
  have h₃ : a*d=b*c := by linarith
  have h₄ : (a*b)^2 = (a*c)^2 := by
    linear_combination a*b*h₁ - a*c*h₂
  have h₅ : (a*d)^2 = (a*c)^2 := by
    linear_combination a*d*h₃ - a*c*h₂
  have h₆ : a*b+a*c+a*d=0 := by linarith
  have fact := mul_eq_zero.mp (show (a*b-a*c)*(a*b+a*c)=0 by nlinarith)
  have ha0 : a*c = 0 := by
    rcases fact with h|h
    · have hh : a*d = -(2*(a*c)) := by linarith
      rw [hh] at h₅
      nlinarith
    · have hh : a*d = 0 := by linarith
      rw [hh] at h₅
      nlinarith
  have hb0 : a*b=0 := by nlinarith
  refine ⟨hb0,ha0,?_,?_,?_,?_⟩ <;> linarith

/- Each a/b/c label refers to a full background together with a
   fixed marking. An adaptive rule has a free first choice and a
   deterministic second choice as a function of that answer. -/
section Experiment
variable {W A H L : Type*}
variable (read : H → W → A) (label : H → L)

theorem adaptiveLower
    (h : ∀ w, ∃ a, ∀ u, ∃ x y,
      read x w = a ∧ read y w = a ∧ read x u = read y u ∧ label x ≠ label y)
    (w : W) (next : A → W) (decode : A → A → L) :
    ¬ ∀ x, decode (read x w) (read x (next (read x w))) = label x := by
  obtain ⟨a,ha⟩ := h w
  obtain ⟨x,y,hx,hy,eq,ne⟩ := ha (next a)
  intro hp
  have u := hp x
  have v := hp y
  rw [hx,eq] at u
  rw [hy] at v
  exact ne (u.symm.trans v)

def transcript (next : List A → W) (x : H) : ℕ → List A
  | 0 => []
  | n+1 => let prev := transcript next x n
           read x (next prev) :: prev

theorem indistinguishable (x y : H) (h : ∀ w, read x w = read y w)
    (next : List A → W) (n : ℕ) :
    transcript read next x n = transcript read next y n := by
  induction n with
  | zero => rfl
  | succ n ih =>
    simp only [transcript,ih,h]

theorem robust {I : Type*} (m : H → I → ℝ) (z : I → ℝ) (d : ℝ)
    (gap : ∀ x y, label x ≠ label y → ∃ i, d ≤ |m x i - m y i|)
    {x y : H} (xok : ∀ i, |z i - m x i| < d/2)
    (yok : ∀ i, |z i - m y i| < d/2) : label x = label y := by
  by_contra ne
  obtain ⟨i,hi⟩ := gap x y ne
  have a := abs_lt.mp (xok i)
  have b := abs_lt.mp (yok i)
  exact (not_lt.mpr hi) (abs_lt.mpr ⟨by linarith,by linarith⟩)

theorem midpoint {I : Type*} (m : H → I → ℝ) (d : ℝ)
    {x y : H} (he : ∀ i, |m x i - m y i| ≤ d) :
    ∃ z : I → ℝ, (∀ i, |z i - m x i| ≤ d/2) ∧ (∀ i, |z i - m y i| ≤ d/2) := by
  refine ⟨fun i => (m x i + m y i)/2,?_,?_⟩
  all_goals
    intro i
    have a := abs_le.mp (he i)
    apply abs_le.mpr
    constructor <;> linarith

end Experiment

theorem strictGap {t : ℝ} (ht : 0 < t) (he : t^2 = 2) :
    19/10 < -32+24*t ∧ -32+24*t < 8-4*t ∧ -32+24*t < 28-12*t := by
  have a : 1414/1000 < t := by nlinarith
  have b : t < 1415/1000 := by nlinarith
  constructor
  · linarith
  · constructor <;> linarith

/- The average difference of the three two-column probes derived
   from the signed root histograms. t is the cosine of the angle. -/
theorem pairAverage (t : ℝ) :
    ((956-848)+(496-640)*(2*t^2-1)+(52-16)*(8*t^4-8*t^2+1))/6
      = 48*(1-t^2)^2 := by ring

theorem projectedMean {n a b c : ℝ} (h : a+b+c=0) :
    ((n+a)+(n+b)+(n+c))/3=n := by linarith

theorem orderedFlux {a b c : ℝ} (x : a = 436) (y : b=532) (z : c=516) :
    a < c ∧ c < b := by constructor <;> linarith

/- The orientation of the integral cubic, and a sign on each of the
   four coordinate rays, allow only one common sign. -/
theorem uniformSign {a b c d e : ℝ} (h : e ≠ 0)
    (x : a*b*c = e) (y : a*b*d=e) (z : a*c*d=e) (w : b*c*d=e) :
    a=b ∧ b=c ∧ c=d := by
  have f : a*e = b*e := by linear_combination b*z - a*w
  have g : b*e = c*e := by linear_combination c*y - b*z
  have j : c*e = d*e := by linear_combination d*x - c*y
  exact ⟨mul_right_cancel₀ h f,mul_right_cancel₀ h g,mul_right_cancel₀ h j⟩

/- At most three active spectral directions leave a singleton on
   one side of an indefinite quadratic relation. This is the
   pointwise step before applying closure and unique continuation. -/
theorem singletonSide {Y : Type*} (f g h : Y → ℝ)
    (e : ∀ x y, f x * f y = g x * g y + h x * h y)
    (p : Y) (hp : f p ≠ 0) :
    ∀ x, g x = g p / f p * f x ∧ h x = h p / f p * f x := by
  intro x
  have eq : (g x * f p - g p * f x)^2 + (h x * f p - h p * f x)^2 = 0 := by
    linear_combination 2*f x*f p * e x p - f x^2 * e p p - f p^2 * e x x
  have u : g x * f p - g p * f x = 0 := by
    nlinarith [sq_nonneg (h x * f p - h p * f x)]
  have v : h x * f p - h p * f x = 0 := by nlinarith
  constructor
  · field_simp
    linarith
  · field_simp
    linarith

theorem cycleError {x y z d : ℝ} (det : |x-y| ≤ d)
    (cal : |y-z| ≤ d) : |x-z| ≤ 2*d := by
  rw [abs_le] at det cal ⊢
  constructor <;> linarith

/- A common phase denominator places the probe in a cyclotomic field.
   Use the factor two at most once, at the prime 2. -/
theorem totientLower : ∀ q : ℕ, q ≤ 2*q.totient^2 ∧ (¬ 2 ∣ q → q ≤ q.totient^2) := by
  apply Nat.recOnPosPrimePosCoprime
  · intro p n hp hn
    obtain ⟨k,rfl⟩ := Nat.exists_eq_succ_of_ne_zero hn.ne'
    rw [Nat.totient_prime_pow_succ hp,pow_succ p k,mul_pow]
    have f : p^k ≤ (p^k)^2 := Nat.le_self_pow (by decide) _
    have h := hp.two_le
    by_cases he : p = 2
    · subst p
      constructor
      · norm_num
        linarith
      · intro h
        exact False.elim (h (dvd_mul_left 2 _))
    · have h3 : 3 ≤ p := by omega
      have g : p ≤ (p-1)^2 := by
        have s : 2 ≤ p-1 := by omega
        have t : p = p-1+1 := by omega
        nlinarith
      have t := Nat.mul_le_mul f g
      exact ⟨t.trans (by omega),fun _ => t⟩
  · simp
  · simp
  · intro a b _ _ co ha hb
    rw [Nat.totient_mul co,mul_pow]
    constructor
    · by_cases da : 2 ∣ a
      · have db : ¬ 2 ∣ b := by
          intro d
          have e := Nat.dvd_gcd da d
          rw [co.gcd_eq_one] at e
          exact (by decide : ¬ 2 ∣ (1:ℕ)) e
        nlinarith only [Nat.mul_le_mul ha.1 (hb.2 db)]
      · nlinarith only [Nat.mul_le_mul (ha.2 da) hb.1]
    · intro d
      exact Nat.mul_le_mul (ha.2 (fun e => d (dvd_mul_of_dvd_left e b)))
        (hb.2 (fun e => d (dvd_mul_of_dvd_right e a)))

theorem denominatorBound {q : ℕ} (small : q.totient ≤ 46) : q ≤ 4232 := by
  exact (totientLower q).1.trans (Nat.mul_le_mul_left 2 (Nat.pow_le_pow_left small 2))

#print axioms addThird
#print axioms addFourth
#print axioms twice
#print axioms flip
#print axioms simpleDetermines
#print axioms twoSums
#print axioms samePair
#print axioms twoWind
#print axioms totalSource
#print axioms traceTensor
#print axioms sixTerms
#print axioms adaptiveLower
#print axioms indistinguishable
#print axioms robust
#print axioms midpoint
#print axioms strictGap
#print axioms pairAverage
#print axioms projectedMean
#print axioms orderedFlux
#print axioms uniformSign
#print axioms singletonSide
#print axioms cycleError
#print axioms totientLower
#print axioms denominatorBound

end GaugeSource
