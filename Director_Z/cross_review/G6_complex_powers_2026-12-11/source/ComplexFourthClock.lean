import Mathlib.Topology.Instances.Real.Lemmas
import Mathlib.Topology.Order.IntermediateValue
import Mathlib.Data.Complex.Basic
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith

/-!
After the first- and third-clock conditions give |a|=|d| and |b|=|c|>0,
write z=ad/(bc), y=|z|² and u=Re z. Within each terminal cell, one extra
LL arrival replaces one LR and one RL by one LL and one RR. Its amplitude
is therefore multiplied by z. The finite tables below count physical words.
The initial two-column reduction is proved by physicalPair, and relativePhase
checks the complex phase of each monomial replacement.
-/
namespace ComplexFourthClock

structure Path where
  neg : Nat
  rail : Bool
  stays : Nat
  ll : Nat
  deriving BEq, DecidableEq, Inhabited

def step (p : Path) (left : Bool) : Path :=
  ⟨p.neg + left.toNat, left, p.stays + (p.rail == left).toNat,
    p.ll + (p.rail && left).toNat⟩

def paths (input : Bool) : Nat → List Path
  | 0 => [⟨0,input,0,0⟩]
  | t+1 => (paths input t).flatMap fun p => [step p false, step p true]

structure Box where
  stays : Nat
  n₀ : Nat
  n₁ : Nat
  n₂ : Nat
  deriving DecidableEq, Repr, Inhabited

def terminalGroups (input : Bool) (t : Nat) : List (List Path) :=
  (List.range (t+1)).flatMap fun j =>
    [false,true].map fun d => (paths input t).filter fun p => p.neg==j && p.rail==d

/-- Singletons have identical coherent and independent fourth powers. -/
def profile (group : List Path) : Option Box :=
  if group.length ≤ 1 then none else
    let l := (group.map Path.ll).min?.getD 0
    let m := (group.map Path.stays).min?.getD 0
    some ⟨m, group.countP (fun p => p.ll == l), group.countP (fun p => p.ll == l+1),
      group.countP (fun p => p.ll == l+2)⟩

def boxes (input : Bool) (t : Nat) : List Box :=
  (terminalGroups input t).filterMap profile

/-- Every path lies in a counted group and has the expected modulus variation. -/
def covered (group : List Path) : Bool :=
  let l := (group.map Path.ll).min?.getD 0
  let m := (group.map Path.stays).min?.getD 0
  group.all fun p => (p.ll ≤ l+2) && (p.stays == m+2*(p.ll-l))

theorem allOrders : ∀ (i : Bool) (n : Fin 3), (terminalGroups i (n.val+3)).all covered = true := by
  decide

def b3 : List Box := [⟨1,2,0,0⟩, ⟨0,1,1,0⟩]
def b4 : List Box := [⟨2,3,0,0⟩, ⟨0,1,2,0⟩, ⟨1,2,1,0⟩, ⟨1,2,1,0⟩]
def b5 : List Box := [⟨3,4,0,0⟩, ⟨1,3,3,0⟩, ⟨2,3,1,0⟩,
  ⟨1,2,2,0⟩, ⟨0,1,4,1⟩, ⟨2,3,1,0⟩]

theorem earlyClocks : ∀ (i : Bool) (n : Fin 3), boxes i n.val = [] := by decide

theorem tables : ∀ i : Bool, (boxes i 3).Perm b3 ∧ (boxes i 4).Perm b4 ∧ (boxes i 5).Perm b5 := by decide

/-- |j+kz+lz²|⁴ minus the sum of the single-word fourth powers, after
    removing the modulus of the common amplitude in the bin. -/
noncomputable def weight (y u : ℝ) (b : Box) : ℝ :=
  let j : ℝ := b.n₀
  let k : ℝ := b.n₁
  let l : ℝ := b.n₂
  y^b.stays * ((j^2 + k^2*y + l^2*y^2 + 2*j*k*u +
     2*k*l*y*u + 2*j*l*(2*u^2-y))^2 - j - k*y^2 - l*y^4)

noncomputable def clock (y u : ℝ) (ls : List Box) : ℝ := (ls.map (weight y u)).sum

def g (y u : ℝ) := u^2 + (y+1)*u + 4*y
def d (y : ℝ) := 4*y^2-12*y+2
def e (y : ℝ) := 7*y^3-11*y^2+7*y+1
def b (y : ℝ) := 5*y+7
def c (y : ℝ) := -3*y^2+166*y-3
def p (y : ℝ) := 44*y^4-347*y^3+816*y^2-83*y+2
def r (y : ℝ) := 47*y^4-706*y^3+1968*y^2-314*y+13

theorem threeClocks (y u : ℝ) :
    clock y u b3 = 4*g y u ∧
    clock y u b4 = 4*((8*y+4)*g y u - (d y*u+y*b y)) ∧
    clock y u b5 = 4*((24*y^2+12*y*u+4*u^2+117*y+12*u+6)*g y u -
                                2*(e y*u+y*c y)) := by
  refine ⟨?_,?_,?_⟩ <;>
    norm_num [clock, weight, b3, b4, b5, g, d, e, b, c] <;> ring

private theorem polynomials (y u : ℝ) (hy : y≠0)
    (h3 : g y u = 0) (h4 : d y*u+y*b y=0) (h5 : e y*u+y*c y=0) :
    p y = 0 ∧ r y = 0 := by
  have key : d y ^ 2*g y u -
      (d y*u + (y+1)*d y-y*b y)*(d y*u+y*b y) = y*p y := by
    unfold d g b p
    ring
  have hP : y*p y=0 := by rw [←key,h3,h4]; ring
  have key2 : e y*(d y*u+y*b y) - d y*(e y*u+y*c y) = y*r y := by
    unfold e d b c r
    ring
  have hR : y*r y=0 := by rw [←key2,h4,h5]; ring
  exact ⟨(mul_eq_zero.mp hP).resolve_left hy, (mul_eq_zero.mp hR).resolve_left hy⟩

private theorem incompatible (y : ℝ) (hP : p y=0) (hR : r y=0) : False := by
  have bezout : (-8564570695035*y^3+128032880929355*y^2-349380177829905*y+31991794386949)*(p y)
          + (8017895969820*y^3-62653579518635*y^2+144174059263585*y-4712791462898)*(r y)
          = 2717299756224 := by unfold p r; ring
  rw [hP,hR] at bezout
  norm_num at bezout

/-- Any phase and any positive modulus fail at least one of these three clocks. -/
theorem fiveSuffice (y u : ℝ) (hy : 0 < y)
    (h3 : clock y u b3=0) (h4 : clock y u b4=0) : clock y u b5 ≠ 0 := by
  intro h5
  obtain ⟨k3,k4,k5⟩ := threeClocks y u
  have g0 : g y u=0 := by linarith only [k3,h3]
  rw [g0] at k4 k5
  have l4 : d y*u+y*b y=0 := by linarith only [k4,h4]
  have l5 : e y*u+y*c y=0 := by linarith only [k5,h5]
  obtain ⟨hP,hR⟩ := polynomials y u (ne_of_gt hy) g0 l4 l5
  exact incompatible y hP hR



structure Counts where
  rr : Nat
  rl : Nat
  lr : Nat
  ll : Nat
  deriving Inhabited

def counts (t : Nat) (p : Path) : Counts :=
  let rr := p.stays - p.ll
  ⟨rr, p.neg - p.ll, t - p.neg - rr, p.ll⟩

/-- Check the four exponents, including both off-diagonal transitions. -/
def phaseFactor (t : Nat) (group : List Path) : Bool :=
  let base := group.foldl (fun best p => if p.ll < best.ll then p else best)
                (group.headD default)
  let b := counts t base
  group.all fun p =>
    let v := counts t p
    let k := p.ll - b.ll
    v.rr == b.rr+k && b.rl == v.rl+k && b.lr == v.lr+k && v.ll == b.ll+k &&
    v.rr+v.rl+v.lr+v.ll == t && b.rr+b.ll == base.stays

theorem phaseFactors : ∀ (i : Bool) (n : Fin 3),
  (terminalGroups i (n.val+3)).all (phaseFactor (n.val+3)) = true := by decide

/-- One equal pair of cross-rail transitions trades for one stay on each rail. -/
theorem relativePhase (a b c d z : ℂ) (h : a*d=z*(b*c)) (i j k l m : Nat) :
    a^(i+m)*b^j*c^k*d^(l+m) = (a^i*b^(j+m)*c^(k+m)*d^l)*z^m := by
  calc
    _ = a^i*b^j*c^k*d^l*(a*d)^m := by simp only [pow_add,mul_pow]; ring
    _ = _ := by rw [h]; simp only [pow_add,mul_pow]; ring

/-- The first-clock column norms and both third-clock discrepancies force
    equality of the pairwise fourth powers. Here v is the common interference
    term |ad+bc|⁴-|ad|⁴-|bc|⁴. -/
theorem pairModuli (a b c d v : ℝ) (hb : b≠0) (hc : c≠0)
    (colR : a+b=1) (colL : c+d=1)
    (right : 14*a*b*c+b*v=0) (left : 14*d*c*b+c*v=0) : a=d ∧ b=c := by
  have hR : b*(14*a*c+v)=0 := by linarith only [right]
  have hL : c*(14*d*b+v)=0 := by linarith only [left]
  have h := (mul_eq_zero.mp hR).resolve_left hb
  have h' := (mul_eq_zero.mp hL).resolve_left hc
  have eq : a*c=b*d := by linarith only [h,h']
  have hbc : b=c := by linear_combination -eq + c*colR - b*colL
  exact ⟨by linarith only [colL,colR,hbc],hbc⟩


/-- Complex fourth power in the detector law. -/
noncomputable def fourth (z : ℂ) : ℝ := Complex.normSq z ^ 2

noncomputable def mix (x y : ℂ) : ℝ := fourth (x+y) - fourth x - fourth y

/-- The two non-singleton physical bins give the unsigned third-clock formula.
    The monotone list of left/right words in each group fixes the phase sum. -/
theorem thirdExpansion (a b c d : ℂ) :
    mix (a*b*c) (a*b*c) + mix (a*b*d) (b*c*b) =
     14*fourth a*fourth b*fourth c + fourth b*mix (a*d) (b*c) := by
  have h : a*b*c + a*b*c = 2*(a*b*c) := by ring
  have h' : a*b*d + b*c*b = b*(a*d+b*c) := by ring
  unfold mix fourth
  rw [h,h']
  simp only [Complex.normSq_mul, Complex.normSq_ofNat]
  norm_num
  ring

/-- The second, dual clock follows by reversing both directions. -/
theorem physicalPair (a b c d : ℂ) (hb : b≠0) (hc : c≠0)
    (colR : fourth a+fourth b=1) (colL : fourth c+fourth d=1)
    (right : mix (a*b*c) (a*b*c) + mix (a*b*d) (b*c*b)=0)
    (left : mix (d*c*b) (d*c*b) + mix (d*c*a) (c*b*c)=0) :
    fourth a=fourth d ∧ fourth b=fourth c := by
  rw [thirdExpansion] at right left
  rw [mul_comm d a,mul_comm c b] at left
  exact pairModuli _ _ _ _ _ (ne_of_gt (sq_pos_of_pos (Complex.normSq_pos.mpr hb)))
    (ne_of_gt (sq_pos_of_pos (Complex.normSq_pos.mpr hc))) colR colL right left

/-- The base path's fourth power is the common column scale times y^stays. -/
theorem commonModulus (A B y : ℝ) (h : A=B*y) (i j k l : Nat) :
    A^i*B^j*B^k*A^l = B^(i+j+k+l)*y^(i+l) := by
  rw [h]
  simp only [pow_add, mul_pow]
  ring

theorem realizePhase (y u : ℝ) (h : u^2<y) : ∃ z : ℂ, z.re=u ∧ Complex.normSq z=y := by
  let t := y-u^2
  have ht : 0 < t := sub_pos.mpr h
  have hint : t ∈ Set.Icc ((fun x : ℝ => x^2) 0) ((fun x : ℝ => x^2) (t+1)) := by
    constructor <;> dsimp <;> nlinarith only [ht,sq_nonneg t]
  obtain ⟨v,_,hv⟩ := intermediate_value_Icc (show (0:ℝ)≤t+1 by linarith only [ht])
    (f:=fun x : ℝ => x^2) (by fun_prop) hint
  refine ⟨⟨u,v⟩, rfl, ?_⟩
  rw [Complex.normSq_mk]
  change v^2=y-u^2 at hv
  nlinarith only [hv]

/-- Squaring this identity gives the coherent fourth power of each profile. -/
theorem boxNorm (j k l : ℝ) (z : ℂ) :
    Complex.normSq ((j : ℂ) + (k : ℂ)*z + (l : ℂ)*z^2) =
      j^2 + k^2*Complex.normSq z + l^2*(Complex.normSq z)^2 +
      2*j*k*z.re + 2*k*l*Complex.normSq z*z.re +
      2*j*l*(2*z.re^2-Complex.normSq z) := by
  simp [Complex.normSq_apply, pow_two, Complex.add_re, Complex.add_im, Complex.mul_re,
    Complex.mul_im]
  ring

/-- There are physically attainable non-real phases at which clocks 3 and 4 vanish. -/
theorem fourSurvive : ∃ y u : ℝ, 0 < y ∧ u^2 < y ∧
    clock y u b3 = 0 ∧ clock y u b4 = 0 := by
  have endpoints : (0:ℝ) ∈ Set.Icc (p (1/25)) (p (1/27)) := by norm_num [Set.mem_Icc, p]
  obtain ⟨y,hyI,hroot⟩ := intermediate_value_Icc' (show (1/27:ℝ)≤1/25 by norm_num)
    (f:=p) (by unfold p; fun_prop) endpoints
  obtain ⟨hlo,hhi⟩ := hyI
  have hy : 0 < y := by linarith only [hlo]
  have hd : (38/25:ℝ) ≤ d y := by unfold d; nlinarith only [sq_nonneg y,hhi]
  have hd0 : 0 < d y := by linarith only [hd]
  have hb : b y ≤ (36/5:ℝ) := by unfold b; linarith only [hhi]
  have hb0 : 0 < b y := by unfold b; linarith only [hy]
  have hb2 : b y ^ 2 ≤ (36/5:ℝ)^2 := by
    nlinarith only [mul_nonneg (sub_nonneg.mpr hb) (show 0 ≤ (36/5:ℝ)+b y by linarith only [hb0])]
  have hd2 : (38/25:ℝ)^2 ≤ d y^2 := by
    nlinarith only [mul_nonneg (sub_nonneg.mpr hd) (show 0 ≤ (38/25:ℝ)+d y by linarith only [hd0])]
  have yb : y*b y^2 < d y^2 := by
    have hle := mul_le_mul hhi hb2 (sq_nonneg (b y)) (show (0:ℝ)≤1/25 by norm_num)
    linarith only [hle,hd2]
  let u := -y*b y/d y
  have hu : u^2 < y := by
    calc
      u^2 = y^2*b y^2 / (d y)^2 := by dsimp [u]; ring
      _ < y := (div_lt_iff₀ (sq_pos_of_pos hd0)).2 (by nlinarith only [mul_pos hy (sub_pos.mpr yb)])
  have l4 : d y*u+y*b y=0 := by dsimp [u]; field_simp [ne_of_gt hd0]; ring
  have key : d y ^ 2*g y u -
      (d y*u + (y+1)*d y-y*b y)*(d y*u+y*b y) = y*p y := by unfold d g b p; ring
  rw [l4,hroot] at key
  have hg : g y u=0 := by
    apply (mul_eq_zero.mp (show d y^2*g y u=0 by linarith only [key])).resolve_left
    exact ne_of_gt (sq_pos_of_pos hd0)
  obtain ⟨k3,k4,_⟩ := threeClocks y u
  refine ⟨y,u,hy,hu,?_,?_⟩
  · rw [k3,hg]; ring
  · rw [k4,hg,l4]; ring


theorem terminalClocks (y u : ℝ) (i : Bool) :
    clock y u (boxes i 3) = clock y u b3 ∧ clock y u (boxes i 4) = clock y u b4 ∧
    clock y u (boxes i 5) = clock y u b5 := by
  obtain ⟨t3,t4,t5⟩ := tables i
  exact ⟨(t3.map _).sum_eq,(t4.map _).sum_eq,(t5.map _).sum_eq⟩

theorem fiveSharp (z : ℂ) (hz : z≠0) (i : Bool)
    (h3 : clock (Complex.normSq z) z.re (boxes i 3)=0)
    (h4 : clock (Complex.normSq z) z.re (boxes i 4)=0) :
    clock (Complex.normSq z) z.re (boxes i 5) ≠ 0 := by
  obtain ⟨t3,t4,t5⟩ := terminalClocks (Complex.normSq z) z.re i
  rw [t3] at h3
  rw [t4] at h4
  rw [t5]
  exact fiveSuffice _ _ (Complex.normSq_pos.mpr hz) h3 h4

theorem fourSharp : ∃ z : ℂ, z≠0 ∧ z.re^2 < Complex.normSq z ∧
    ∀ i : Bool, clock (Complex.normSq z) z.re (boxes i 3)=0 ∧
                clock (Complex.normSq z) z.re (boxes i 4)=0 := by
  obtain ⟨y,u,hy,hu,h3,h4⟩ := fourSurvive
  obtain ⟨z,hre,hnorm⟩ := realizePhase y u hu
  refine ⟨z,Complex.normSq_pos.mp (hnorm ▸ hy),?_,?_⟩
  · simpa [hnorm,hre] using hu
  · intro i
    obtain ⟨t3,t4,_⟩ := terminalClocks y u i
    simpa [hnorm,hre,t3,t4] using And.intro h3 h4

#print axioms fiveSharp
#print axioms fourSharp
#print axioms phaseFactors
#print axioms relativePhase
#print axioms physicalPair
#print axioms realizePhase
#print axioms tables
#print axioms boxNorm
#print axioms fourSurvive

#print axioms fiveSuffice
end ComplexFourthClock
