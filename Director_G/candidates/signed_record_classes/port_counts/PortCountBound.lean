import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! G6 candidate ontology — givens and stipulations.
A,B are plus-arm threshold clicks and D is the minus click.
The physical premises concern setting-independent retained representative,
a triggered minus output for a minus representative, the coherent-background click
law and unmasked OR combination. The OR inequalities allow correlated inputs.
-/
namespace BatchOrThreshold

abbrev Click := Bool × Bool × Bool

def score (h : Click) : Int :=
  if h.2.2 then -3 else if h.1 || h.2.1 then 1 else 0

def both (h : Click) : Int := if h.1 && h.2.1 then 1 else 0
def anyPlus (h : Click) : Int := if h.1 || h.2.1 then 1 else 0
def join (h b : Click) : Click := (h.1 || b.1,h.2.1 || b.2.1,h.2.2 || b.2.2)

/-- All 8 × 8 possible within-gate patterns, including simultaneous D and AB. -/
theorem unmasked (h b : Click) :
    score (join h b) ≤ score h + anyPlus b ∧ both b ≤ both (join h b) := by
  rcases h with ⟨a₁,b₁,d₁⟩
  rcases b with ⟨a₂,b₂,d₂⟩
  cases a₁ <;> cases b₁ <;> cases d₁ <;> cases a₂ <;> cases b₂ <;> cases d₂ <;> decide

theorem withMinus (a b : Bool) : score (a,b,true) = -3 := by rfl

/-- A representative hard mark is chosen before the shift on each nonempty
    retained batch. It need not be sampled independently of its batch. -/
def representativeScore : Option Bool → Int
  | none => 0
  | some true => 1
  | some false => -3

def consistent (r : Option Bool) (h : Click) : Bool :=
  match r with
  | none => !(h.1 || h.2.1 || h.2.2)
  | some true => true
  | some false => h.2.2

theorem representativeBound (r : Option Bool) (h : Click) (ok : consistent r h = true) :
    score h ≤ representativeScore r := by
  rcases h with ⟨a,b,d⟩
  revert ok
  cases r with
  | none => cases a <;> cases b <;> cases d <;> decide
  | some p => cases p <;> cases a <;> cases b <;> cases d <;> decide

/-- p and m are the unconditional probabilities for a plus/minus
    representative; a retained batch is absent with the remaining probability. -/
theorem representativeMean (p m : ℝ) (fair : p ≤ 3*(p+m)/4) :
    p + (-3)*m ≤ 0 := by linarith
/-- The signed upper bound for a coherent component. Marginals a,b, observed
    joint c; δ is a pointwise imbalance bound and γ bounds missing coincidences. -/
theorem coherentTangent (a b c t δ γ : ℝ) (balance : (a-b)^2 ≤ δ^2)
    (coinc : a*b ≤ c+γ) :
    t*(a+b-c) ≤ t^2 + (1-t)*c + δ^2/4 + γ := by
  nlinarith only [balance,coinc,sq_nonneg (a+b-2*t)]

/-- Finite arbitrary coherent mixtures, with settings included in the index.
    The pointwise inequality extends to probability integrals by monotonicity. -/
theorem averageTangent {α : Type*} [Fintype α] (w u c : α → ℝ)
    (t δ γ : ℝ) (hw : ∀ i, 0 ≤ w i) (mass : ∑ i, w i = 1)
    (bound : ∀ i, t*u i ≤ t^2 + (1-t)*c i + δ^2/4 + γ) :
    t*(∑ i, w i*u i) ≤ t^2 + (1-t)*(∑ i, w i*c i) + δ^2/4 + γ := by
  calc
    _ = ∑ i, w i*(t*u i) := by rw [Finset.mul_sum]; apply Finset.sum_congr rfl; intro i _; ring
    _ ≤ ∑ i, w i*(t^2 + (1-t)*c i + δ^2/4+γ) := Finset.sum_le_sum fun i _ => mul_le_mul_of_nonneg_left (bound i) (hw i)
    _ = ∑ i, (w i*(t^2+δ^2/4+γ) + (1-t)*(w i*c i)) := by apply Finset.sum_congr rfl; intro i _; ring
    _ = _ := by rw [Finset.sum_add_distrib,←Finset.sum_mul, ←Finset.mul_sum,mass]; ring

/-- Combine the OR and background bounds. f and h are the observed and hard
    mean scores, u the probability of any background plus click, c the
    background coincidence, C the observed coincidence. -/
theorem observedTangent (f h u c C t δ γ : ℝ) (hard : h≤0) (joined : f≤h+u)
    (mon : c≤C) (ht : 0≤t) (ht' : t≤1)
    (bg : t*u ≤ t^2+(1-t)*c+δ^2/4+γ) :
    t*f ≤ t^2+(1-t)*C+δ^2/4+γ := by
  have hf : f ≤ u := by linarith only [hard,joined]
  have hf' := mul_le_mul_of_nonneg_left hf ht
  have hc := mul_le_mul_of_nonneg_left mon (sub_nonneg.mpr ht')
  linarith only [bg,hf',hc]

/-- Square-root-free form of the optimized tangent. When F+C≤0 the
    upper envelope holds trivially for nonnegative C. -/
theorem polynomialEnvelope (F C δ γ : ℝ) (hF : F≤1) (hC : C≤1) (hpos : 0≤F+C)
    (family : ∀ t : ℝ, 0≤t → t≤1 → t*F ≤ t^2+(1-t)*C+δ^2/4+γ) :
    (F+C)^2 ≤ 4*C+δ^2+4*γ := by
  have h := family ((F+C)/2) (by linarith only [hpos]) (by linarith only [hF,hC])
  nlinarith only [h]

#print axioms unmasked
#print axioms representativeBound
#print axioms representativeMean
#print axioms observedTangent
#print axioms polynomialEnvelope
end BatchOrThreshold
