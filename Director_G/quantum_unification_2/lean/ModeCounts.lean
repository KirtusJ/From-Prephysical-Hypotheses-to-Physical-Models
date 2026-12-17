import Mathlib.Algebra.Star.Basic
import Mathlib.Data.Real.Sqrt
import Mathlib.Algebra.Algebra.Basic
import Mathlib.Algebra.Star.Module
import Mathlib.Algebra.Module.LinearMap.Defs
import Mathlib.Data.Real.Star
import Mathlib.Tactic.NoncommRing
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.FieldSimp

namespace ModeCounts

variable {A : Type*} [Ring A] [Algebra ℝ A] [StarRing A]

/-- For matrices use the real part of the trace. -/
structure Form (A : Type*) [Ring A] [Algebra ℝ A] [StarRing A] where
  tr : A →ₗ[ℝ] ℝ
  cyc : ∀ X Y, tr (X*Y) = tr (Y*X)
  pos : ∀ X, 0 ≤ tr (star X * X)

variable (L : Form A)

def proj (P : A) : Prop := star P = P ∧ P*P = P
def adm (G : A) : Prop :=
  star G = G ∧ (∀ X, 0 ≤ L.tr (star X * G * X)) ∧
    (∀ X, 0 ≤ L.tr (star X * (1-G) * X)) ∧ 0 ≤ L.tr (G-G*G)

/-- Unnormalised particle plus antiparticle number. -/
def count (G Q : A) : ℝ := L.tr G + L.tr Q - 2 * L.tr (G*Q)
def sq (X : A) : ℝ := L.tr (star X * X)

omit [Algebra ℝ A] in
theorem comp {P : A} (h : proj P) : proj (1-P) := by
  rcases h with ⟨ha,hb⟩
  constructor
  · rw [star_sub, star_one, ha]
  · rw [mul_sub, mul_one, sub_mul, hb, one_mul, sub_self, sub_zero]

theorem cyclic {P : A} (h : proj P) (T : A) :
    L.tr (P*T*P) = L.tr (T*P) := by
  rw [mul_assoc, L.cyc P, mul_assoc, h.2]

theorem positive {P : A} (h : proj P) : adm L P := by
  refine ⟨h.1,?_,?_,?_⟩
  · intro X
    have r := L.pos (P*X)
    rwa [star_mul, h.1, ← mul_assoc, mul_assoc (star X), h.2] at r
  · intro X
    have r := L.pos ((1-P)*X)
    rwa [star_mul, (comp h).1, ← mul_assoc, mul_assoc (star X), (comp h).2] at r
  · rw [h.2, sub_self, map_zero]

theorem hs_count {G P : A} (hg : adm L G) (hp : proj P) :
    count L G P = sq L (G-P) + L.tr (G-G*G) := by
  unfold count sq
  rw [star_sub,hg.1,hp.1,sub_mul,mul_sub,mul_sub,hp.2,map_sub,map_sub,map_sub,
      map_sub,L.cyc P G]
  ring

theorem nonneg {G P : A} (hg : adm L G) (hp : proj P) :
    0 ≤ count L G P := by
  rw [hs_count L hg hp]
  exact add_nonneg (L.pos _) hg.2.2.2

theorem traced {E : A} (he : ∀ X, 0 ≤ L.tr (star X * E * X))
    {P Q : A} (p : proj P) (q : proj Q) :
    0 ≤ L.tr (P*E*P*Q) := by
  have a := he (P*Q)
  rw [star_mul,p.1,q.1,← mul_assoc,
      mul_assoc Q P E,mul_assoc Q (P*E),cyclic L q] at a
  exact a

theorem upper {E : A} (he : ∀ X, 0 ≤ L.tr (star X * E * X))
    {P Q : A} (p : proj P) (q : proj Q) :
    L.tr (P*E*P*Q) ≤ L.tr (P*E*P) := by
  have h := traced L he p (comp q)
  rwa [mul_sub, mul_one, map_sub, sub_nonneg] at h

def deph (P G : A) : A := P*G*P+(1-P)*G*(1-P)

theorem occupation {G P : A} (p : proj P) :
    count L G P = L.tr ((1-P)*G*(1-P)) + L.tr (P*(1-G)*P) := by
  unfold count
  rw [cyclic L p, cyclic L (comp p), mul_sub, sub_mul, map_sub, map_sub, one_mul, mul_one]
  ring

theorem diagonal {G P Q : A} (hg : adm L G) (hp : proj P) (hq : proj Q) :
    |count L (deph P G) Q - count L P Q| ≤ count L G P := by
  let B := P*(1-G)*P
  let D := (1-P)*G*(1-P)
  have e : deph P G = P + D - B := by
    unfold deph B D
    rw [mul_sub P 1 G,mul_one,sub_mul P (P*G),hp.2]
    abel
  have b1 : 0 ≤ L.tr (B*Q) := traced L hg.2.2.1 hp hq
  have b2 : L.tr (B*Q) ≤ L.tr B := upper L hg.2.2.1 hp hq
  have d1 : 0 ≤ L.tr (D*Q) := traced L hg.2.1 (comp hp) hq
  have d2 : L.tr (D*Q) ≤ L.tr D := upper L hg.2.1 (comp hp) hq
  rw [occupation L hp,e]
  change |count L (P+D-B) Q - count L P Q| ≤ L.tr D + L.tr B
  unfold count
  rw [sub_mul, add_mul, map_sub, map_add, map_sub, map_add]
  exact abs_le.mpr ⟨by linarith, by linarith⟩

theorem expand {G P Q : A} (p : proj P) :
    count L G Q - count L P Q = count L G P + 2*L.tr ((G-P)*(P-Q)) := by
  unfold count
  rw [sub_mul G P, mul_sub G, mul_sub P, p.2, map_sub, map_sub, map_sub]
  ring

variable [StarModule ℝ A]

theorem quadratic {X Y : A} (hx : star X = X) (hy : star Y = Y) (t : ℝ) :
    0 ≤ t^2*sq L X + 2*t*L.tr (X*Y) + sq L Y := by
  have k := L.pos (t • X + Y)
  rw [star_add,star_smul,star_trivial,hx,hy, add_mul,mul_add,mul_add,smul_mul_assoc,
      mul_smul_comm,smul_mul_assoc, mul_smul_comm,map_add,map_add,map_add,
      map_smul,map_smul,map_smul,map_smul,L.cyc Y X, smul_eq_mul, smul_eq_mul, smul_eq_mul] at k
  unfold sq
  rw [hx,hy]
  linarith only [k]

omit [StarModule ℝ A] in
lemma determinant {a b c : ℝ} (ha : 0 ≤ a) (hc : 0 ≤ c)
    (h : ∀ t : ℝ, 0 ≤ t^2*a + 2*t*b + c) : b^2 ≤ a*c := by
  rcases ha.eq_or_lt with ha|ha
  · by_cases hb : b = 0
    · rw [hb,← ha,zero_mul,zero_pow (by decide)]
    have j := h (-(c+1)/b)
    rw [← ha] at j
    have hh : 2 * (-(c+1)/b) * b = -(2*(c+1)) := by field_simp; ring
    linarith
  have e : ((-b/a)^2*a+2*(-b/a)*b+c)*a = a*c-b^2 := by
    field_simp
    ring
  have k := mul_nonneg (h (-b/a)) ha.le
  rw [e] at k
  exact sub_nonneg.mp k

theorem cross {G P Q : A} (hg : adm L G) (hp : proj P) (hq : proj Q) :
    |L.tr ((G-P)*(P-Q))| ≤ √(count L G P) * √(count L P Q) := by
  have k := determinant (L.pos (G-P)) (L.pos (P-Q))
    (quadratic L (X:=G-P) (Y:=P-Q) (by rw [star_sub,hg.1,hp.1]) (by rw [star_sub,hp.1,hq.1]))
  have a : sq L (G-P) ≤ count L G P := by
    rw [hs_count L hg hp]
    exact le_add_of_nonneg_right hg.2.2.2
  have b : sq L (P-Q) ≤ count L P Q := by
    rw [hs_count L (positive L hp) hq]
    exact le_add_of_nonneg_right (positive L hp).2.2.2
  rw [← Real.sqrt_mul (nonneg L hg hp), ← Real.sqrt_sq_eq_abs]
  exact Real.sqrt_le_sqrt (le_trans k (mul_le_mul a b (L.pos _) (nonneg L hg hp)))

theorem chordal {G P Q : A} (hg : adm L G) (hp : proj P) (hq : proj Q) :
    |√(count L G Q) - √(count L P Q)| ≤ √(count L G P) := by
  have e := expand L (G:=G) (Q:=Q) hp
  rcases abs_le.mp (cross L hg hp hq) with ⟨a,b⟩
  have e1 := Real.sq_sqrt (nonneg L hg hq)
  have e2 := Real.sq_sqrt (nonneg L (positive L hp) hq)
  have e3 := Real.sq_sqrt (nonneg L hg hp)
  apply abs_le.mpr
  constructor
  · have h : √(count L P Q) - √(count L G P) ≤ √(count L G Q) := by
      refine le_of_sq_le_sq ?_ (Real.sqrt_nonneg _)
      nlinarith only [e,e1,e2,e3,a]
    linarith only [h]
  · apply sub_le_iff_le_add.mpr
    refine le_of_sq_le_sq ?_ (add_nonneg (Real.sqrt_nonneg _) (Real.sqrt_nonneg _))
    nlinarith only [e,e1,e2,e3,b]

theorem random_counts {G P Q : A} (hg : adm L G) (hp : proj P) (hq : proj Q)
    {d : ℝ} (hd : 0 ≤ d) (hd' : d ≤ 1) :
    |(1-d)*count L (deph P G) Q + d*count L G Q - count L P Q| ≤
      count L G P + 2*d*(√(count L G P)*√(count L P Q)) := by
  have h := diagonal L hg hp hq
  have h' := cross L hg hp hq
  have w := expand L (G:=G) (Q:=Q) hp
  have hh : |count L G P + 2*L.tr ((G-P)*(P-Q))| ≤
      count L G P + 2*(√(count L G P)*√(count L P Q)) := by
    refine le_trans (abs_add_le _ _) ?_
    rw [abs_of_nonneg (nonneg L hg hp),abs_mul,abs_of_pos (by norm_num : (0:ℝ)<2)]
    exact add_le_add le_rfl (mul_le_mul_of_nonneg_left h' (by norm_num))
  rw [← w] at hh
  calc
    _ = |(1-d)*(count L (deph P G) Q - count L P Q) +
            d*(count L G Q - count L P Q)| := by congr 1; ring
    _ ≤ _ := by
      refine le_trans (abs_add_le _ _) ?_
      rw [abs_mul, abs_mul, abs_of_nonneg hd, abs_of_nonneg (sub_nonneg.mpr hd')]
      refine le_trans (add_le_add (mul_le_mul_of_nonneg_left h (sub_nonneg.mpr hd'))
        (mul_le_mul_of_nonneg_left hh hd)) ?_
      exact le_of_eq (by ring)

omit [StarModule ℝ A] in
lemma budget {n f d : ℝ} (hn : 0 ≤ n) (hf : 0 ≤ f) (hd : d ≤ 1/10000) :
    n+2*d*(√n*√f) ≤ (1001/1000)*n + f/100000 := by
  have h := mul_le_mul_of_nonneg_right hd (mul_nonneg (Real.sqrt_nonneg n) (Real.sqrt_nonneg f))
  nlinarith only [h, sq_nonneg (10*√n-√f),Real.sq_sqrt hn,Real.sq_sqrt hf]

theorem clock_budget {G P Q : A} (hg : adm L G) (hp : proj P) (hq : proj Q)
    {d : ℝ} (hd : 0 ≤ d) (hd' : d ≤ 1/10000) :
    |(1-d)*count L (deph P G) Q + d*count L G Q - count L P Q| ≤
      (1001/1000)*count L G P + count L P Q/100000 := by
  exact (random_counts L hg hp hq hd (by linarith)).trans
    (budget (nonneg L hg hp) (nonneg L (positive L hp) hq) hd')

/- The following scalar arguments take the characteristic-function identity and
   the positive averaging over matched cells as inputs. F, O, N include the
   same gain as the readings. Alternatively divide everything by that gain. -/
lemma delay_bound {x y : ℝ} (hx : 79/100 ≤ x) (hy : |y| ≤ 1) :
    |y/(13*x)|^4 ≤ (1:ℝ)/10000 := by
  have ht : 0 < 13*x := by linarith
  have h : |y/(13*x)| ≤ 1/10 := by
    rw [abs_div, abs_of_pos ht, div_le_iff₀ ht]
    linarith
  exact (pow_le_pow_left₀ (abs_nonneg _) h 4).trans (by norm_num)

def compatible (K F R : ℝ) : Prop :=
  (49/50)*((99999/100000)*F - (1001/1000)*K) ≤ R ∧
  R ≤ (51/50)*((100001/100000)*F + (1001/1000)*K)

theorem error_read {K F N O R : ℝ} (n : N ≤ K)
    (a : |O-F| ≤ (1001/1000)*N + F/100000)
    (b : 49/50*O ≤ R) (c : R ≤ 51/50*O) :
    compatible K F R := by
  rcases abs_le.mp a with ⟨w,x⟩
  constructor <;> linarith

noncomputable def excess (a b K X Y Z : ℝ) : ℝ :=
  99999/100000 * (50/51*X - (1001/1000)*K) -
  100001/100000 * (a*(50/49*Y + (1001/1000)*K) + b*(50/49*Z + (1001/1000)*K))

theorem complete {a b K X Y Z x y z : ℝ} (ha : 0 ≤ a) (hb : 0 ≤ b)
    (v : x ≤ a*y+b*z)
    (f : compatible K x X) (g : compatible K y Y) (h : compatible K z Z) :
    excess a b K X Y Z ≤ 0 := by
  have hy := mul_le_mul_of_nonneg_left g.1 ha
  have hz := mul_le_mul_of_nonneg_left h.1 hb
  unfold excess
  linarith only [f.2,v,hy,hz]

theorem observed_cap {K F R : ℝ} (fz : F ≤ 158/1000)
    (o : compatible K F R) (cap : K ≤ R/40) : K ≤ 1/200 := by
  linarith only [o.2,cap,fz]

theorem guarded_comoving {K X Y Z x y z : ℝ}
    (vk : K ≤ 1/200)
    (lo : 87690153/10000000 - 90/7500 ≤ x)
    (hi : y ≤ 75070798/10000000 + 90/7500)
    (off : z ≤ 1566452/10000000)
    (f : compatible K x X) (g : compatible K y Y) (h : compatible K z Z) :
    22/1000 < excess (1066859/1000000) (119520/1000000) K X Y Z := by
  unfold excess
  linarith only [vk, lo, hi, off, f.1, g.2, h.2]

theorem guarded_physical {K X Y Z x y z : ℝ}
    (vk : K ≤ 1/200)
    (lo : 87629531/10000000 - 90/7500 ≤ x)
    (hi : y ≤ 75116091/10000000 + 90/7500)
    (off : z ≤ 1575671/10000000)
    (f : compatible K x X) (g : compatible K y Y) (h : compatible K z Z) :
    3/1000 < excess (1067633/1000000) (132798/1000000) K X Y Z := by
  unfold excess
  linarith only [vk, lo, hi, off, f.1, g.2, h.2]

#print axioms comp
#print axioms cyclic
#print axioms positive
#print axioms hs_count
#print axioms nonneg
#print axioms traced
#print axioms upper
#print axioms occupation
#print axioms diagonal
#print axioms expand
#print axioms quadratic
#print axioms determinant
#print axioms cross
#print axioms chordal
#print axioms random_counts
#print axioms budget
#print axioms clock_budget
#print axioms delay_bound
#print axioms error_read
#print axioms complete
#print axioms observed_cap
#print axioms guarded_comoving
#print axioms guarded_physical

end ModeCounts
