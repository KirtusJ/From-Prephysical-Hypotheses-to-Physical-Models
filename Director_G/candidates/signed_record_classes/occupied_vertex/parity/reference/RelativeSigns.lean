import Mathlib.Data.Fintype.Prod
import Mathlib.Data.Real.Sqrt
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

/-!
Two-qubit stabilizer effects on uniform, independently signed eigenstates of
`M=(X+Y)/√2`. A pure stabilizer projector is specified by two signed,
independent commuting Paulis and has expansion `(I+sP)(I+tQ)/4`. We use
integer coefficients in four times this expansion. The local Pauli
multiplication table implements XY=iZ, YZ=iX, ZX=iY.

The Born overlap with a product input is expanded using its two single-qubit
Bloch vectors. A stabilized protocol is covered when each of its POVM
effects has a nonnegative expansion in pure two-qubit stabilizer projectors.
The file checks the finite Pauli algebra and the effect/score inequalities.
It does not formalize the circuit-to-effect reduction for stabilizer protocols.
For that reduction, apply a fine-grained protocol to half of two maximally
entangled pairs. The reference marginal for outcome o is the transpose of
its POVM effect divided by four. Partial traces of stabilizer states are
normalized stabilizer-code projectors, and complex conjugation preserves
the pure stabilizer rays. See Aaronson and Gottesman, Phys. Rev. A 70,
052328 (2004), https://doi.org/10.1103/PhysRevA.70.052328.
-/
namespace RelativeSigns

open scoped BigOperators

/-- Local labels 0=I, 1=X, 2=Y, 3=Z. -/
abbrev Letter := Fin 4
abbrev Word := Letter × Letter
abbrev Gen := (Word × Word) × (Bool × Bool)

def localLabel (a b : Letter) : Letter :=
  if a = 0 then b else if b = 0 then a else if a = b then 0
  else ⟨(6 - a.val - b.val) % 4, Nat.mod_lt _ (by decide)⟩

/-- Exponent of i in the product of two local Pauli matrices. -/
def localPhase (a b : Letter) : Nat :=
  if a = 0 ∨ b = 0 ∨ a = b then 0
  else if (a,b) = (1,2) ∨ (a,b) = (2,3) ∨ (a,b) = (3,1) then 1 else 3

def prodLabel (p q : Word) : Word := (localLabel p.1 q.1, localLabel p.2 q.2)
def prodPhase (p q : Word) : Nat := (localPhase p.1 q.1 + localPhase p.2 q.2) % 4
def admissible (g : Gen) : Bool :=
  let (p,q) := g.1
  decide (p ≠ (0,0) ∧ q ≠ (0,0) ∧ p ≠ q ∧ prodPhase p q % 2 = 0)

def sgn (s : Bool) : ℤ := if s then 1 else -1
def atom (p w : Word) : ℤ := if p = w then 1 else 0

def coeff (g : Gen) (w : Word) : ℤ :=
  let (p,q) := g.1
  let (s,t) := g.2
  atom (0,0) w + sgn s * atom p w + sgn t * atom q w +
    sgn s * sgn t * (if prodPhase p q = 0 then 1 else -1) * atom (prodLabel p q) w

def signature (g : Gen) : List ℤ :=
  (List.finRange 4).flatMap fun a => (List.finRange 4).map fun b => coeff g (a,b)

def signedGenerators : Finset Gen := Finset.univ.filter (fun g => admissible g = true)

/-- Each of the 60 pure stabilizer rays has six ordered signed generating
pairs. The 16-entry signature identifies the Pauli expansion. -/
theorem enumeration_counts :
    signedGenerators.card = 360 ∧ (signedGenerators.image signature).card = 60 := by
  native_decide

def first (g : Gen) : ℤ := coeff g (1,0) + coeff g (2,0)
def second (g : Gen) : ℤ := coeff g (0,1) + coeff g (0,2)
/-- Twice the expectation of M ⊗ M on the stabilizer ray. -/
def corr (g : Gen) : ℤ :=
  coeff g (1,1) + coeff g (1,2) + coeff g (2,1) + coeff g (2,2)

/-- For `even=true` the rays are (00 ± i11)/√2. For `even=false` they are
(01 ± 10)/√2. Here `r` is the sign of the M ⊗ M eigenvalue. -/
def bell (even r : Bool) (w : Word) : ℤ :=
  atom (0,0) w + sgn even * atom (3,3) w +
    sgn r * (if even then atom (1,2) w + atom (2,1) w
             else atom (1,1) w + atom (2,2) w)

/-- A normalized ray lies in the r eigenspace iff its M ⊗ M expectation
equals that extremal eigenvalue. Comparing every Pauli coefficient identifies
the projector, including its normalization. -/
theorem supported_iff_bell : ∀ (g : Gen) (r : Bool), admissible g = true →
    (corr g = 2 * sgn r ↔ ∃ even : Bool, ∀ w, coeff g w = bell even r w) := by
  native_decide

/-- Each of the four named rays actually occurs. -/
theorem bell_attained : ∀ even r : Bool, ∃ g : Gen,
    admissible g = true ∧ ∀ w, coeff g w = bell even r w := by
  native_decide

def alignment (g : Gen) (a b : Bool) : ℤ := sgn a * first g + sgn b * second g
def signedCorr (g : Gen) (a b : Bool) : ℤ := sgn a * sgn b * corr g

/-- Integer certificates for the exact-parity classification, the robust
parity tradeoff, and the unrestricted joint-decoding ceiling. -/
theorem finite_bounds : ∀ (g : Gen) (a b : Bool), admissible g = true →
    -2 ≤ signedCorr g a b ∧ signedCorr g a b ≤ 2 ∧
    |alignment g a b| ≤ 2 * (2 - signedCorr g a b) ∧
    alignment g a b ≤ 2 ∧ alignment g a b + signedCorr g a b ≤ 3 := by
  native_decide

-- The remaining inequalities are proved over the reals, without enumeration.
noncomputable def born (g : Gen) (a b : Bool) : ℝ :=
  (2 + Real.sqrt 2 * (alignment g a b : ℝ) + (signedCorr g a b : ℝ)) / 8

/-- Sum of the two Born probabilities on the two inputs of opposite parity. -/
noncomputable def wrong (g : Gen) (a b : Bool) : ℝ := (2-(signedCorr g a b : ℝ))/4

theorem sign_flip : ∀ (g : Gen) (a b : Bool),
    alignment g (!a) (!b) = -alignment g a b ∧
    signedCorr g (!a) (!b) = signedCorr g a b ∧
    alignment g a (!b) + alignment g (!a) b = 0 ∧
    signedCorr g a (!b) = -signedCorr g a b ∧
    signedCorr g (!a) b = -signedCorr g a b := by
  intro g a b
  cases a <;> cases b <;> simp [alignment,signedCorr,sgn] <;> constructor <;> ring

theorem wrong_eq (g : Gen) (a b : Bool) :
    wrong g a b = born g a (!b) + born g (!a) b := by
  have h := sign_flip g a b
  have ha : (alignment g a (!b) : ℝ) + (alignment g (!a) b : ℝ) = 0 := by
    exact_mod_cast h.2.2.1
  unfold wrong born
  rw [h.2.2.2.1, h.2.2.2.2]
  push_cast
  nlinarith [congrArg (fun z : ℝ => Real.sqrt 2 * z) ha]

theorem wrong_nonneg {g : Gen} (hg : admissible g = true) (a b : Bool) :
    0 ≤ wrong g a b := by
  have h : (signedCorr g a b : ℝ) ≤ 2 := by exact_mod_cast (finite_bounds g a b hg).2.1
  unfold wrong
  linarith

theorem zero_leak_equal {g : Gen} (hg : admissible g = true) {a b : Bool}
    (hz : wrong g a b = 0) : born g a b = born g (!a) (!b) := by
  have hs : (signedCorr g a b : ℝ) = 2 := by unfold wrong at hz; linarith
  have hi : signedCorr g a b = 2 := by exact_mod_cast hs
  have hb := (finite_bounds g a b hg).2.2.1
  rw [hi] at hb
  have hal : alignment g a b = 0 := abs_nonpos_iff.mp (by simpa using hb)
  have hf := sign_flip g a b
  simp [born, hf.1, hf.2.1, hal]

theorem ray_tradeoff {g : Gen} (hg : admissible g = true) (a b : Bool) :
    born g a b ≤ 1/2 + (Real.sqrt 2 - 1/2) * wrong g a b := by
  have hi := (le_abs_self (alignment g a b)).trans (finite_bounds g a b hg).2.2.1
  have hr : (alignment g a b : ℝ) ≤ 2*(2-(signedCorr g a b : ℝ)) := by exact_mod_cast hi
  have hp := mul_le_mul_of_nonneg_left hr (Real.sqrt_nonneg 2)
  unfold born wrong
  linarith

theorem ray_ceiling {g : Gen} (hg : admissible g = true) (a b : Bool) :
    born g a b ≤ (3 + 2 * Real.sqrt 2)/8 := by
  have h := (finite_bounds g a b hg).2.2.2
  have h₁ : (alignment g a b : ℝ) ≤ 2 := by exact_mod_cast h.1
  have h₂ : (alignment g a b : ℝ) + (signedCorr g a b : ℝ) ≤ 3 := by exact_mod_cast h.2
  have hroot : 0 ≤ Real.sqrt 2 - 1 := by nlinarith [Real.sq_sqrt (by norm_num : (0:ℝ) ≤ 2), Real.sqrt_nonneg 2]
  have hp := mul_le_mul_of_nonneg_left h₁ hroot
  unfold born
  linarith

variable {ι : Type*} [Fintype ι]

/-- Exact parity of a whole effect forces equality on the two same-parity
absolute orientations, even when the nonnegative sum is given in advance. -/
theorem effect_zero_leak (g : ι → Gen) (hg : ∀ i, admissible (g i) = true)
    (w : ι → ℝ) (hw : ∀ i, 0 ≤ w i) (a b : Bool)
    (hz : ∑ i, w i * wrong (g i) a b = 0) :
    ∑ i, w i * born (g i) a b = ∑ i, w i * born (g i) (!a) (!b) := by
  classical
  apply Finset.sum_congr rfl
  intro i hi
  by_cases hwi : w i = 0
  · simp [hwi]
  · have hle : w i * wrong (g i) a b ≤ ∑ j, w j * wrong (g j) a b :=
      Finset.single_le_sum (fun j _ => mul_nonneg (hw j) (wrong_nonneg (hg j) a b)) hi
    rw [hz] at hle
    have he := le_antisymm hle (mul_nonneg (hw i) (wrong_nonneg (hg i) a b))
    rw [zero_leak_equal (hg i) ((mul_eq_zero.mp he).resolve_left hwi)]

/-- Each component receives the pair guess of its parent POVM outcome. The
mixture weights here are the unnormalized POVM ray weights divided by four:
their sum is one by trace completeness and the uniform prior contributes 1/4.
The left side is P(both correct); the weighted sum of `wrong` is parity error. -/
theorem score_bounds (g : ι → Gen) (hg : ∀ i, admissible (g i) = true)
    (w : ι → ℝ) (hw : ∀ i, 0 ≤ w i) (hs : ∑ i, w i = 1) (a b : ι → Bool) :
    (∑ i, w i * born (g i) (a i) (b i)) ≤
      1/2 + (Real.sqrt 2 - 1/2) * ∑ i, w i * wrong (g i) (a i) (b i) ∧
    (∑ i, w i * born (g i) (a i) (b i)) ≤ (3 + 2*Real.sqrt 2)/8 := by
  constructor
  · calc
      _ ≤ ∑ i, w i * (1/2 + (Real.sqrt 2-1/2)*wrong (g i) (a i) (b i)) :=
        Finset.sum_le_sum fun i _ => mul_le_mul_of_nonneg_left (ray_tradeoff (hg i) _ _) (hw i)
      _ = _ := by
        simp only [mul_add, Finset.sum_add_distrib]
        rw [← Finset.sum_mul, hs,one_mul,Finset.mul_sum]
        congr 1
        apply Finset.sum_congr rfl
        intro i _
        ring
  · calc
      _ ≤ ∑ i, w i * ((3+2*Real.sqrt 2)/8) :=
        Finset.sum_le_sum fun i _ => mul_le_mul_of_nonneg_left (ray_ceiling (hg i) _ _) (hw i)
      _ = _ := by rw [← Finset.sum_mul,hs,one_mul]

/-- Separate X readout. The two outcomes are used as the two guesses. -/
def xRay (a b : Bool) : Gen := (((1,0),(0,1)),(a,b))

/-- Pauli readout of ZZ followed by XY in the even block and XX in the odd
block. Guess the first sign is positive and the second has the measured parity. -/
def parityRay (even r : Bool) : Gen :=
  (((3,3),if even then (1,2) else (1,1)),(even,r))

theorem concrete_rays : ∀ a b : Bool,
    admissible (xRay a b) = true ∧
    alignment (xRay a b) a b = 2 ∧ signedCorr (xRay a b) a b = 1 ∧
    admissible (parityRay a b) = true ∧
    alignment (parityRay a b) true b = 0 ∧ signedCorr (parityRay a b) true b = 2 ∧
    ∀ w, coeff (parityRay a b) w = bell a b w := by native_decide

/-- Both four-ray families sum to identity in every Pauli coordinate. -/
theorem bases_complete : ∀ w : Word,
    coeff (xRay true true) w + coeff (xRay true false) w +
    coeff (xRay false true) w + coeff (xRay false false) w = 4*atom (0,0) w ∧
    coeff (parityRay true true) w + coeff (parityRay true false) w +
    coeff (parityRay false true) w + coeff (parityRay false false) w = 4*atom (0,0) w := by
  native_decide

theorem endpoint_scores (a b : Bool) :
    (wrong (xRay a b) a b, born (xRay a b) a b) = (1/4,(3+2*Real.sqrt 2)/8) ∧
    (wrong (parityRay a b) true b, born (parityRay a b) true b) = (0,1/2) := by
  obtain ⟨_,h₁,h₂,_,h₃,h₄,_⟩ := concrete_rays a b
  norm_num [wrong,born,h₁,h₂,h₃,h₄]
  ring

/-- For parity-error budget ε from zero to 1/4, use the separate X readout
with probability 4ε, and the parity basis otherwise. Its parity error is ε
and its joint score attains the sloping facet of `score_bounds`. For looser
budgets the separate X readout already attains the global ceiling. -/
theorem attaining_mixture {ε : ℝ} (h₀ : 0 ≤ ε) (h₁ : ε ≤ 1/4) :
    0 ≤ 4*ε ∧ 4*ε ≤ 1 ∧
    (1-4*ε)*0 + (4*ε)*(1/4) = ε ∧
    (1-4*ε)*(1/2) + (4*ε)*((3+2*Real.sqrt 2)/8) =
      1/2 + (Real.sqrt 2-1/2)*ε := by
  refine ⟨by linarith, by linarith, by ring, by ring⟩

end RelativeSigns
