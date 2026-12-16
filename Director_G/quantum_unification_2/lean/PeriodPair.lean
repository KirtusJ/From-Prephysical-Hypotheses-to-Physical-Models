import Mathlib.Analysis.Complex.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Positivity

namespace PeriodPair

open Filter Topology

/- Local period test. The lift is a vector in the real cohomology
   space. Its discrete subgroup need not be specified by a basis. -/
section Local
variable {B E : Type*} [NormedAddCommGroup E] {L : Filter B}
  {lift : B → E} {lat : Set E} {r : ℝ}

theorem smallIntegralLift
    (gap : ∀ v ∈ lat, ‖v‖ < r → v = 0) (pos : 0 < r)
    (small : Tendsto lift L (𝓝 0)) :
    ∀ᶠ t in L, lift t ∈ lat → lift t = 0 := by
  have h : Tendsto (fun t => ‖lift t‖) L (𝓝 0) := by
    simpa only [norm_zero] using small.norm
  filter_upwards [h.eventually (gt_mem_nhds pos)] with t ht
  exact fun i => gap _ i ht

theorem derivativeExclusion
    (gap : ∀ v ∈ lat, ‖v‖ < r → v = 0) (pos : 0 < r)
    (small : Tendsto lift L (𝓝 0))
    {p scale : B → ℂ} {c : ℂ}
    (detector : ∀ᶠ t in L, lift t = 0 → p t = 0)
    (limit : Tendsto (fun t => p t / scale t) L (𝓝 c))
    (nz : c ≠ 0) : ∀ᶠ t in L, lift t ∉ lat := by
  filter_upwards [smallIntegralLift gap pos small, detector,
    limit.eventually (isOpen_ne.mem_nhds nz)] with t h d a
  intro bad
  have z : p t / scale t = 0 := by rw [d (h bad),zero_div]
  exact a z

theorem factorExclusion
    (gap : ∀ v ∈ lat, ‖v‖ < r → v = 0) (pos : 0 < r)
    (small : Tendsto lift L (𝓝 0))
    {p h k u : B → ℂ} {c : ℂ}
    (detector : ∀ᶠ t in L, lift t = 0 → p t = 0)
    (fac : ∀ᶠ t in L, p t = h t * k t * u t)
    (unit : Tendsto u L (𝓝 c))
    (nz : c ≠ 0) : ∀ᶠ t in L, lift t ∈ lat → h t = 0 ∨ k t = 0 := by
  filter_upwards [smallIntegralLift gap pos small, detector, fac,
      unit.eventually (isOpen_ne.mem_nhds nz)] with t v d f a
  intro hit
  have z : h t * k t * u t = 0 := f.symm.trans (d (v hit))
  exact mul_eq_zero.mp ((mul_eq_zero.mp z).resolve_right a)
end Local

/- At an integrable point the test acts on the derivative of the
   holomorphic three-form. A nondegenerate trace pairs opposite roots. -/
section Pair
variable {K D : Type*} [Field K] [AddCommGroup D] [Module K D]

theorem symmetricVariation
    (pair : D →ₗ[K] D →ₗ[K] K) (test : D →ₗ[K] D →ₗ[K] K)
    (x y : D) (D₀ : D →ₗ[K] D) (δ : D →ₗ[K] D)
    (byparts : pair x (δ y) + test x (D₀ y) = pair y (δ x) + test y (D₀ x))
    (dx : D₀ x = 0) (dy : D₀ y = 0) :
    pair x (δ y) = pair y (δ x) := by
  simpa only [dx,dy,map_zero,add_zero] using byparts

theorem pairedTerm
    (P : D →ₗ[K] D →ₗ[K] K) (x y : D) (h k : K)
    (xx : P x x = 0) (yy : P y y = 0) (sym : P x y = P y x) :
    P (h • x + k • y) (h • x + k • y) = 2*h*k*P x y := by
  simp only [map_add,map_smul,LinearMap.add_apply,LinearMap.smul_apply,
    smul_eq_mul,xx,yy,← sym]
  ring

theorem pairedNonzero [CharZero K] {h k n : K} (a : h ≠ 0) (b : k ≠ 0) (c : n ≠ 0) :
    2*h*k*n ≠ 0 := mul_ne_zero (mul_ne_zero (mul_ne_zero (by norm_num) a) b) c

theorem firstVariationKillsImage
    (P D₀ L R : D →ₗ[K] D) (u : D) (w : D →ₗ[K] K)
    (f : D₀ = L.comp P + P.comp R)
    (left : w.comp P = 0) (right : P u = 0) :
    w (D₀ u) = 0 := by
  have h : w (P (R u)) = 0 := by
    change (w.comp P) (R u) = 0
    simp [left]
  simp [f,right,h]
end Pair

/- Algebraic part of the two reflattening tests. -/
section Exceptional
variable {K : Type*} [Field K] {x y z w : K}

theorem factorTests (s : x*z+y*w = 0) (d : x*w+y*z = 0) :
    (x+y)*(z+w) = 0 ∧ (x-y)*(z-w) = 0 := by
  constructor
  · linear_combination s + d
  · linear_combination s - d

theorem notTwoZeros [CharZero K] (u : x ≠ 0 ∨ y ≠ 0)
    (p : x+y = 0) (n : x-y = 0) : False := by
  have t : (2:K) ≠ 0 := by norm_num
  rcases u with a|b
  · apply mul_ne_zero t a
    linear_combination p + n
  · apply mul_ne_zero t b
    linear_combination p - n

theorem exceptionalAxes [CharZero K] (u : x ≠ 0 ∨ y ≠ 0) (v : z ≠ 0 ∨ w ≠ 0) :
    x*z+y*w = 0 ∧ x*w+y*z = 0 ↔
    (x = y ∧ z = -w) ∨ (x = -y ∧ z = w) := by
  constructor
  · rintro ⟨s,d⟩
    obtain ⟨p,n⟩ := factorTests s d
    rcases mul_eq_zero.mp p with xp|zp <;> rcases mul_eq_zero.mp n with xn|zn
    · exact (notTwoZeros u xp xn).elim
    · right
      exact ⟨eq_neg_of_add_eq_zero_left xp,sub_eq_zero.mp zn⟩
    · left
      exact ⟨sub_eq_zero.mp xn,eq_neg_of_add_eq_zero_left zp⟩
    · exact (notTwoZeros v zp zn).elim
  · rintro (⟨e,f⟩ | ⟨e,f⟩) <;> rw [e,f] <;> constructor <;> ring

theorem cancelTwo (u : x ≠ 0) (v : z ≠ 0) :
    ∃ t : K, t ≠ 0 ∧ x + z*t = 0 := by
  refine ⟨-x/z,div_ne_zero (neg_ne_zero.mpr u) v,?_⟩
  rw [mul_comm z,div_mul_cancel₀ _ v,add_neg_cancel]

def neutralWeight (a b h k m n z : ℤ) : ℤ × ℤ × ℤ :=
  (a-m-z,b-n-z,h-k-m-n-z)

theorem weightBalance (a b h k m n z : ℕ)
    (wt : neutralWeight a b h k m n z = (0,0,0)) :
    a = m+z ∧ b = n+z ∧ h = k+m+n+z := by
  simp only [neutralWeight, Prod.mk.injEq] at wt
  omega

theorem pairedMonomial (a b h k : ℕ)
    (wt : neutralWeight a b h k 0 0 0 = (0,0,0)) :
    a = 0 ∧ b = 0 ∧ h = k := by
  simpa only [Nat.zero_add,Nat.add_zero] using weightBalance a b h k 0 0 0 wt
end Exceptional

#print axioms smallIntegralLift
#print axioms derivativeExclusion
#print axioms factorExclusion
#print axioms symmetricVariation
#print axioms pairedTerm
#print axioms pairedNonzero
#print axioms firstVariationKillsImage
#print axioms factorTests
#print axioms notTwoZeros
#print axioms exceptionalAxes
#print axioms cancelTwo
#print axioms weightBalance
#print axioms pairedMonomial

end PeriodPair
