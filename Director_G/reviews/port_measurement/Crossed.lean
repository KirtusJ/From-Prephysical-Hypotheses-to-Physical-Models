import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Data.Fintype.Card

namespace Crossed
open Finset

theorem variance {n : ℕ} (x : Fin n → ℝ) :
    (∑ i, x i)^2 ≤ (n:ℝ) * (∑ i, (x i)^2) := by
  by_cases h : n = 0
  · subst n
    simp
  have pos : (0:ℝ) < n := by exact_mod_cast Nat.pos_of_ne_zero h
  let s := ∑ i, x i
  have aux : 0 ≤ ∑ i, ((n:ℝ) * x i - s)^2 :=
    sum_nonneg (fun _ _ => sq_nonneg _)
  have id (i : Fin n) : ((n:ℝ)*x i-s)^2 =
        (n:ℝ)^2 * (x i)^2 - (2*n*s)*x i + s^2 := by ring
  simp_rw [id] at aux
  rw [sum_add_distrib,sum_sub_distrib,← mul_sum,← mul_sum,sum_const,
      card_univ,Fintype.card_fin,nsmul_eq_mul] at aux
  apply le_of_mul_le_mul_left _ pos
  dsimp [s] at aux
  nlinarith

noncomputable def dot {n : ℕ} (v w : Fin n → ℝ) := ∑ i, v i * w i

-- Sum of squares of the Gram matrix equals that for the frame operator.
theorem traceSwap (v : Fin 4 → Fin 3 → ℝ) :
    ∑ i, ∑ j, (dot (v i) (v j))^2 =
    ∑ a, ∑ b, (∑ i, v i a * v i b)^2 := by
  simp only [dot,pow_two,sum_mul_sum]
  conv_lhs =>
    enter [2,i]
    rw [sum_comm]
    enter [2,a]
    rw [sum_comm]
  rw [sum_comm]
  apply sum_congr rfl
  intro a _
  rw [sum_comm]
  apply sum_congr rfl
  intro b _
  apply sum_congr rfl
  intro i _
  apply sum_congr rfl
  intro j _
  ring

theorem frame (v : Fin 4 → Fin 3 → ℝ) (unit : ∀ i, dot (v i) (v i) = 1) :
    (16:ℝ)/3 ≤ ∑ i, ∑ j, (dot (v i) (v j))^2 := by
  rw [traceSwap]
  let d := fun a => ∑ i, v i a * v i a
  have tr : ∑ a, d a = 4 := by
    dsimp only [d]
    rw [sum_comm]
    change ∑ i, dot (v i) (v i) = 4
    simp [unit]
  have h := variance d
  rw [tr] at h
  apply le_trans (b := ∑ a, (d a)^2)
  · norm_num at h
    linarith
  · apply sum_le_sum
    intro a _
    exact single_le_sum (f := fun b => (∑ i, v i a * v i b)^2)
      (fun _ _ => sq_nonneg _) (mem_univ a)

theorem pairSq (x y s : ℝ) (a : x^2 = 2+2*s) (b : y^2 = 2-2*s) :
    (x+y)^2 = 4+4*(x*y/2) ∧ (x*y/2)^2 = 1-s^2 := by
  constructor
  · nlinarith
  · rw [div_pow,mul_pow,a,b]
    ring

-- For one triple, the four squared lengths are 3 plus these deviations.
theorem moment (a b c : ℝ) :
    (2*(a+b+c))^2 + (2*(a-b-c))^2 + (2*(-a+b-c))^2 + (2*(-a-b+c))^2 =
      16*(a^2+b^2+c^2) := by ring

theorem pairs (p v : Fin 6 → ℝ) (u : ℝ)
    (low : 2/3 ≤ u) (vs : ∑ i, (v i)^2 = 6-u)
    (ps : ∑ i, (p i)^2 = 24+4*(∑ i, v i)) :
    ∑ i, p i < 16728/1000 := by
  have h := variance v
  have k := variance p
  rw [vs] at h
  rw [ps] at k
  norm_num at h k
  have le : ∑ i, v i ≤ 5657/1000 := by
    by_contra! g
    nlinarith
  by_contra! g
  nlinarith

theorem triples (x : Fin 16 → ℝ) (u r : ℝ)
    (low : 2/3 ≤ u) (rt : r^2 = 3) (hr : 0 ≤ r)
    (ran : ∀ i, 0 ≤ x i ∧ x i ≤ 3)
    (xs : ∑ i, (x i)^2 = 48) (spread : ∑ i, ((x i)^2-3)^2 = 32*u) :
    ∑ i, x i < 2747/100 := by
  have rr : r ≥ 1732/1000 := by
    by_contra! h
    nlinarith
  have per (i : Fin 16) : ((x i)^2-3)^2 ≤ 25*((x i)^2+3-2*r*x i) := by
    obtain ⟨hn,hu⟩ := ran i
    have b : (x i+r)^2 ≤ 25 := by
      have : r ≤ 2 := by nlinarith
      nlinarith
    calc
      _ = (x i+r)^2 * (x i-r)^2 := by rw [← mul_pow,show (x i+r)*(x i-r)=(x i)^2-3 by nlinarith]
      _ ≤ 25*(x i-r)^2 := mul_le_mul_of_nonneg_right b (sq_nonneg _)
      _ = _ := by nlinarith
  have h := sum_le_sum (s := univ) (fun i _ => per i)
  rw [spread,← mul_sum,sum_sub_distrib,sum_add_distrib,xs,sum_const,card_univ,
    Fintype.card_fin,nsmul_eq_mul,← mul_sum] at h
  norm_num at h
  by_contra! g
  nlinarith

theorem score (p t : ℝ) (a : p < 16728/1000) (b : t < 2747/100) :
    (6*p+t)/192 < 2/3 := by linarith

theorem trit (f : ℕ → ℕ) (h : ∀ d ≤ 4, f d ≤ 14*d+48)
    (a b c : ℕ) (ha : a ≤ 4) (hb : b ≤ 4) (hc : c ≤ 4)
    (deg : a+b+c ≤ 8) : f a + f b + f c ≤ 256 := by
  have := h a ha
  have := h b hb
  have := h c hc
  omega

def price : ℕ → ℕ
  | 0 => 0
  | 1 => 48
  | 2 => 76
  | 3 => 90
  | _ => 96

theorem tritBudget (a b c : ℕ) (ha : a ≤ 4) (hb : b ≤ 4) (hc : c ≤ 4)
    (deg : a+b+c ≤ 8) : price a + price b + price c ≤ 256 := by
  apply trit price _ a b c ha hb hc deg
  intro i hi
  have h : i = 0 ∨ i = 1 ∨ i = 2 ∨ i = 3 ∨ i = 4 := by omega
  rcases h with h | h | h | h | h <;> subst i <;> decide

-- A probability of 1/20 reserved for a uniformly chosen two-row correction.
theorem repair (r z : ℝ) (lo : |r-z| ≤ 11/1000) :
    |80*(r-z)| ≤ 1 ∧ (z+(1/20)*(2/8)*(80*(r-z))) = r := by
  constructor
  · rw [abs_le] at lo ⊢
    constructor <;> linarith
  · ring

#print axioms tritBudget
#print axioms repair
#print axioms frame
#print axioms pairSq
#print axioms moment
#print axioms pairs
#print axioms triples
#print axioms score
#print axioms trit
end Crossed
