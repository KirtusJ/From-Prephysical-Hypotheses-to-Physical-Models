import Mathlib.Data.Real.Basic
import Mathlib.Data.Complex.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum
import Mathlib.Algebra.BigOperators.Ring.Finset

namespace Echo

-- Integer gap counts. Time per count can be arbitrary but common.
section Toggle
variable {G : Type} [Monoid G] (u : ℤ → G) (q : G)
def seq (a b c d : ℤ) : G :=
  u a * q * u b * q * u c * q * u d * q * u c * q * u b * q * u a

theorem echo (mul : ∀ i j, u i * u j = u (i+j)) (zero : u 0 = 1)
    (flip : ∀ i, q * u i * q = u (-i))
    (a b c d : ℤ) (balance : 2*(a+c)=2*b+d) : seq u q a b c d = 1 := by
  have pair (x : G) (j : ℤ) : x * q * u j * q = x * u (-j) := by
    rw [← flip j, ← mul_assoc, ← mul_assoc]
  unfold seq
  rw [pair, pair, pair, mul, mul, mul, mul, mul, mul]
  convert zero using 2
  omega

theorem trio (mul : ∀ i j, u i * u j = u (i+j)) (zero : u 0 = 1)
    (flip : ∀ i, q * u i * q = u (-i)) :
    seq u q 559 1191 1191 1118 = 1 ∧ seq u q 700 1048 1050 1404 = 1 ∧
    seq u q 921 971 829 1558 = 1 := by
  exact ⟨echo u q mul zero flip _ _ _ _ (by decide),
    echo u q mul zero flip _ _ _ _ (by decide),echo u q mul zero flip _ _ _ _ (by decide)⟩
end Toggle

-- Any three desired half-angles implemented by the same field on all runs.
theorem fit (r m f : ℝ) :
    ∃ a b c : ℝ, a-b-c = r ∧ a+b-c = m ∧ a+b+c = f := by
  exact ⟨(r+f)/2,(m-r)/2,(f-m)/2,by ring,by ring,by ring⟩

-- A primitive integral row dependence obstructs a chosen binary vertex.
open Finset
theorem parity {ι : Type} (S : Finset ι) (c h v : ι → ℤ)
    (rel : ∑ i ∈ S, c i * (v i + 2 * h i) = 0)
    (odd : ¬ (2 : ℤ) ∣ ∑ i ∈ S, c i * v i) : False := by
  have eq : (∑ i ∈ S, c i * v i) + 2 * (∑ i ∈ S, c i * h i) = 0 := by
    rw [mul_sum, ← sum_add_distrib]
    convert rel using 1
    apply sum_congr rfl
    intro i _
    ring
  apply odd
  refine ⟨-(∑ i ∈ S, c i * h i), ?_⟩
  linarith

-- A mesh of radius 1/2000 and the Duhamel estimate for two duration-7 arms.
theorem extend (z node dist : ℝ) (h : z ≤ node + 14*dist)
    (near : dist ≤ 1/2000) (grid : node ≤ 23/1000) : z ≤ 3/100 := by
  linarith

-- The difference of two SU(2) matrices retains the quaternion form.
-- This action identity explains why just the top row determines the norm.
open Complex
open scoped ComplexConjugate
theorem quaternion (a b x y : ℂ) :
    normSq (a*x+b*y) + normSq ((-conj b)*x+(conj a)*y) =
      (normSq a + normSq b) * (normSq x + normSq y) := by
  simp [Complex.normSq_apply,Complex.mul_re,Complex.mul_im]
  ring

-- Assign any in-band frequency to a checked grid point.
-- The analytic integration giving the Lipschitz hypothesis is separate.
theorem mesh (i : ℝ) (hi : i ≤ 2) (n : ℕ)
    (roundDown : (n:ℝ) ≤ 1000*i+1/2) (rest : 1000*i+1/2 < (n:ℝ)+1) :
    n ≤ 2000 ∧ |i-(n:ℝ)/1000| ≤ 1/2000 := by
  constructor
  · have z : (n:ℝ) < 2001 := by linarith
    have h : n < 2001 := by exact_mod_cast z
    omega
  · rw [abs_le]
    constructor <;> linarith

-- Scalar score bounds conditional on the operator and calibration inequalities.
theorem spin (p r f : ℝ) (delta : r-f ≤ 3/100+2*(5/100))
    (score : p = (r+(1-f))/2) : p ≤ 565/1000 := by
  linarith

theorem power (p loss amp : ℝ) (a : 0 ≤ amp) (h : amp ≤ 34/1000+1/10)
    (l : loss ≤ 1/100)
    (bound : 1-p ≤ amp^2+5/100+1/100+loss) : 91/100 ≤ p := by
  nlinarith

#print axioms quaternion
#print axioms mesh
#print axioms trio
#print axioms fit
#print axioms parity
#print axioms extend
#print axioms spin
#print axioms power
end Echo
