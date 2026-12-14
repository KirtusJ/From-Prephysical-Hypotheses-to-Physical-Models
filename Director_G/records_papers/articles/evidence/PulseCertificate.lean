import DecoderCheck

/- A finite decoder test for Paper 05, sections 7–11.
   Every pair of adjacent nodes can be treated independently. The integer
   inequalities and the per-row enclosures are hypotheses, not Lean oracles. -/
open Finset EdgeProof
namespace PulseCertificate
noncomputable section
set_option maxHeartbeats 900000
variable {I E : Type} [Fintype I] [Fintype E]

structure Four (I K : Type) where
  s : I → K
  x : I → K
  y : I → K
  z : I → K

def sumZ (v z : I → ℤ) : ℤ := ∑ i, v i * z i
def realDir (v : I → ℤ) : I → ℝ := fun i => (v i : ℝ)
def mass (v : I → ℝ) : ℝ := ∑ i, |v i|
def cover (D : ℝ) (p : I → ℝ) (q : I → ℤ) :=
  ∀ i, |D*p i - (q i : ℝ)| ≤ 1

theorem enclose (v : I → ℤ) (D : ℝ) (p : I → ℝ) (q : I → ℤ) (h : cover D p q) :
    |D * dot (realDir v) p - (sumZ v q : ℝ)| ≤ mass (realDir v) := by
  have s : D * dot (realDir v) p - (sumZ v q : ℝ) =
      ∑ i, realDir v i * (D*p i - (q i : ℝ)) := by
    unfold dot realDir sumZ
    push_cast
    rw [mul_sum,← sum_sub_distrib]
    apply sum_congr rfl
    intro i _
    ring
  rw [s]
  apply (abs_sum_le_sum_abs _ _).trans
  apply sum_le_sum
  intro i _
  rw [abs_mul]
  exact (mul_le_mul_of_nonneg_left (h i) (abs_nonneg _)).trans (by simp)

def column (p : Four I ℝ) (base : I → ℝ) (x y z : ℝ) : I → ℝ :=
  fun i => p.s i + p.x i*x + p.y i*y + p.z i*z - base i

theorem split (v : I → ℝ) (p : Four I ℝ) (base : I → ℝ) (x y z : ℝ) :
    dot v (column p base x y z) =
    dot v p.s + dot v p.x*x + dot v p.y*y + dot v p.z*z - dot v base := by
  unfold dot column
  simp only [sum_mul, ← sum_add_distrib, ← sum_sub_distrib]
  apply sum_congr rfl
  intro i _
  ring

-- The script can omit zero. Nonzero integer directions are tested once per
-- column, sign and decoder, independently of the input Bloch vector.
structure Node (l r : E → I) (a η D : ℝ) (base : I → ℝ) where
  p : Four I ℝ
  q : Four I ℤ
  hs : cover D p.s q.s
  hx : cover D p.x q.x
  hy : cover D p.y q.y
  hz : cover D p.z q.z
  tests : ∀ v : I → ℤ, (∀ i, v i = 0 ∨ v i = 1 ∨ v i = -1) → v ≠ 0 →
    ∃ L : ℤ, (L : ℝ) =
      D * (a * cap l r (realDir v) + dot (realDir v) base - η * mass (realDir v))
        - (sumZ v q.s : ℝ) - 3 * mass (realDir v) ∧
      0 ≤ L ∧ (sumZ v q.x)^2 + (sumZ v q.y)^2 + (sumZ v q.z)^2 ≤ L^2

variable {l r : E → I} {a η D : ℝ} {base : I → ℝ}

theorem integerBound (N : Node l r a η D base) (d : 0 < D) (x y z : ℝ)
    (unit : x^2+y^2+z^2 ≤ 1) (v : I → ℤ)
    (t : ∀ i, v i = 0 ∨ v i = 1 ∨ v i = -1) (u : v ≠ 0) :
    dot (realDir v) (column N.p base x y z) + η * mass (realDir v)
      ≤ a * cap l r (realDir v) := by
  obtain ⟨L,eq,hp,hq⟩ := N.tests v t u
  have nm : 0 ≤ mass (realDir v) := sum_nonneg (fun _ _ => abs_nonneg _)
  have f := DecoderCheck.transfer (mass (realDir v))
    (sumZ v N.q.s) (sumZ v N.q.x) (sumZ v N.q.y) (sumZ v N.q.z)
    _ _ _ _ x y z L _ unit nm
    (le_trans (le_abs_self _) (enclose v D _ _ N.hs))
    (enclose v D _ _ N.hx) (enclose v D _ _ N.hy) (enclose v D _ _ N.hz)
    eq (by exact_mod_cast hp) (by exact_mod_cast hq)
  rw [split]
  apply le_of_mul_le_mul_left _ d
  linarith only [f]

omit [Fintype I] in
theorem liftDirection (v : I → ℝ) (h : ternary v) :
    ∃ w : I → ℤ, realDir w = v ∧ ∀ i, w i = 0 ∨ w i = 1 ∨ w i = -1 := by
  let w : I → ℤ := fun i => if v i = 0 then 0 else if v i = 1 then 1 else -1
  refine ⟨w,?_,?_⟩
  · funext i
    rcases h i with b|b|b <;> norm_num [realDir,w,b]
  · intro i
    unfold w
    split
    · exact Or.inl rfl
    · split <;> simp

theorem allDirections (N : Node l r a η D base) (d : 0 < D) (x y z : ℝ)
    (unit : x^2+y^2+z^2 ≤ 1) (v : I → ℝ) (hv : ternary v) :
    dot v (column N.p base x y z) + η * mass v ≤ a * cap l r v := by
  obtain ⟨w,rfl,hw⟩ := liftDirection v hv
  by_cases b : w = 0
  · subst w
    simp [realDir,dot,mass,cap]
  · exact integerBound N d x y z unit w hw b

-- The same state at both endpoints. The error may depend on that state.
-- The resulting coefficients may also depend on it.
theorem decode [DecidableEq I] (left right : Node l r a η D base)
    (d : 0 < D) (ha : 0 ≤ a) (x y z t : ℝ)
    (unit : x^2+y^2+z^2 ≤ 1) (lo : 0 ≤ t) (hi : t ≤ 1)
    (err : I → ℝ) (small : ∀ i, |err i| ≤ η) :
    ∃ b : E → ℝ, (∀ e, |b e| ≤ a) ∧
      edges l r b = (fun i => (1-t)*column left.p base x y z i +
        t*column right.p base x y z i) + err :=
  DecoderCheck.interpolate l r _ _ err t a η lo hi ha
    (allDirections left d x y z unit) (allDirections right d x y z unit) small

theorem fixed [DecidableEq I] (N : Node l r a η D base)
    (d : 0 < D) (ha : 0 ≤ a) (x y z : ℝ) (unit : x^2+y^2+z^2 ≤ 1)
    (err : I → ℝ) (small : ∀ i, |err i| ≤ η) :
    ∃ b : E → ℝ, (∀ e, |b e| ≤ a) ∧
      edges l r b = column N.p base x y z + err :=
  EdgeProof.robust l r _ err a η ha (allDirections N d x y z unit) small

-- The following arithmetic statements are conditional on the externally
-- evaluated node data and on the analytic score and interpolation estimates.
theorem fixedBudget (S S' : ℝ) (lo : 67172/100000 ≤ S)
    (err : S-S' ≤ 25311/6000000) : 2/3 < S' := by linarith

theorem pooledBudget (S S' : ℝ) (lo : 66798/100000 ≤ S)
    (err : S-S' ≤ 13/10000) :
    2/3 < S' ∧ (1/20000:ℝ)+13/10000 ≤ 164803/6000000 := by
  constructor <;> linarith

-- Exact one-unit failures for the chosen rounded test, not impossibility
-- claims about alternative simulators. Numerators are in units of 1/6000000.
def enough (raw sq n j : ℕ) : Prop :=
  n*j < raw ∧ sq ≤ (raw-n*j)^2
instance (raw sq n j : ℕ) : Decidable (enough raw sq n j) := by
  unfold enough
  infer_instance
theorem fixedWitness :
    enough 1487060 1650108891731 8 25311 ∧ ¬enough 1487060 1650108891731 8 25312 :=
  by decide +kernel
theorem pooledWitness :
    enough 1533502 46255203002 8 164803 ∧ ¬enough 1533502 46255203002 8 164804 :=
  by decide +kernel

#print axioms fixedBudget
#print axioms pooledBudget
#print axioms fixedWitness
#print axioms pooledWitness
#print axioms fixed
#print axioms enclose
#print axioms split
#print axioms integerBound
#print axioms liftDirection
#print axioms allDirections
#print axioms decode
end
end PulseCertificate
