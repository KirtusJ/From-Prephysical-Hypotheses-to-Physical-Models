import Mathlib.Algebra.Polynomial.Derivative
import Mathlib.Algebra.Polynomial.BigOperators
import Mathlib.Algebra.Polynomial.Degree.Operations
import Mathlib.Algebra.CharZero.Defs
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum

open Polynomial Finset
namespace JetRank

variable {K : Type*} [Field K] [CharZero K] [DecidableEq K]

noncomputable def read (x a b c : K) (p : K[X]) : K :=
  a * p.eval x + b * p.derivative.eval x + c * p.derivative.derivative.eval x

omit [CharZero K] [DecidableEq K] in
theorem values (x a b c : K) (p : K[X]) :
    read x a b c (p*(X-C x)) = b * p.eval x + 2 * c * p.derivative.eval x ∧
    read x a b c (p*(X-C x)^2) = 2 * c * p.eval x ∧
    read x a b c (p*(X-C x)^3) = 0 := by
  simp [read, pow_succ, derivative_mul]
  constructor <;> ring

omit [CharZero K] [DecidableEq K] in
theorem kill {m : ℕ} (x a b c : K) (h : 1 ≤ m ∧ m ≤ 3)
    (hb : m < 2 → b = 0) (hc : m < 3 → c = 0) (p : K[X]) :
    read x a b c (p * (X-C x)^m) = 0 := by
  rcases values x a b c p with ⟨d,e,f⟩
  rcases (show m = 1 ∨ m = 2 ∨ m = 3 by omega) with rfl | rfl | rfl
  · rw [pow_one,d,hb (by decide),hc (by decide)]
    ring
  · rw [e,hc (by decide)]
    ring
  exact f

omit [DecidableEq K] in
theorem identify {m : ℕ} (x a b c : K) (h : 1 ≤ m)
    (hb : m < 2 → b = 0) (hc : m < 3 → c = 0) (p : K[X])
    (hp : p.eval x ≠ 0) (tests : ∀ j : ℕ, j < m → read x a b c (p * (X-C x)^j) = 0) :
    a = 0 ∧ b = 0 ∧ c = 0 := by
  rcases values x a b c p with ⟨d,e,_⟩
  have cz : c = 0 := by
    by_cases h2 : 2 < m
    · have q := tests 2 h2
      rw [e,mul_eq_zero] at q
      exact (mul_eq_zero.mp (q.resolve_right hp)).resolve_left (by norm_num)
    exact hc (by omega)
  have bz : b = 0 := by
    by_cases h1 : 1 < m
    · have q := tests 1 h1
      rw [pow_one,d,cz,mul_zero,zero_mul,add_zero] at q
      exact (mul_eq_zero.mp q).resolve_right hp
    exact hb (by omega)
  have q := tests 0 h
  simp [read,bz,cz,hp] at q
  exact ⟨q,bz,cz⟩

noncomputable def roots (s : Finset K) (r : K → ℕ) (x : K) : K[X] :=
  ∏ y ∈ s.erase x, (X-C y)^r y

omit [CharZero K] in
theorem root_nonzero (s : Finset K) (r : K → ℕ) (x : K) :
    (roots s r x).eval x ≠ 0 := by
  rw [roots,eval_prod]
  refine prod_ne_zero_iff.mpr ?_
  intro y hy
  rw [eval_pow,eval_sub,eval_X,eval_C]
  exact pow_ne_zero _ (sub_ne_zero.mpr (Ne.symm (mem_erase.mp hy).1))

omit [CharZero K] in
theorem degree (s : Finset K) (r : K → ℕ) {x : K} (hx : x ∈ s)
    {j : ℕ} (hj : j < r x) :
    (roots s r x * (X-C x)^j).natDegree < ∑ y ∈ s, r y := by
  have hp : (roots s r x).natDegree ≤ ∑ y ∈ s.erase x, r y := by
    refine (natDegree_prod_le _ _).trans (sum_le_sum fun i _ => ?_)
    exact natDegree_pow_le.trans (by simp)
  rw [← sum_erase_add _ r hx]
  exact lt_of_le_of_lt natDegree_mul_le
    (Nat.add_lt_add_of_le_of_lt hp (lt_of_le_of_lt natDegree_pow_le (by simpa using hj)))

theorem jets (s : Finset K) (r : K → ℕ) (a b c : K → K)
    (h : ∀ x ∈ s, 1 ≤ r x ∧ r x ≤ 3)
    (hb : ∀ x ∈ s, r x < 2 → b x = 0) (hc : ∀ x ∈ s, r x < 3 → c x = 0)
    (hz : ∀ p : K[X], p.natDegree < ∑ y ∈ s, r y →
       ∑ y ∈ s, read y (a y) (b y) (c y) p = 0) :
    ∀ x ∈ s, a x = 0 ∧ b x = 0 ∧ c x = 0 := by
  intro x hx
  apply identify x (a x) (b x) (c x) (h x hx).1 (hb x hx) (hc x hx)
    (roots s r x) (root_nonzero s r x)
  intro j hj
  have e := hz _ (degree s r hx hj)
  rw [sum_eq_single_of_mem x hx] at e
  · exact e
  intro y hy ny
  have h' := mem_erase.mpr ⟨ny,hy⟩
  unfold roots
  rw [← prod_erase_mul (s.erase x) (fun z : K => (X-C z)^r z) h',mul_right_comm]
  exact kill y (a y) (b y) (c y) (h y hy) (hb y hy) (hc y hy) _

omit [CharZero K] [DecidableEq K] in
theorem expand (x a b c : K) (p : K[X]) :
    read x a b c p = ∑ i ∈ range (p.natDegree+1),
      p.coeff i * read x a b c (X^i) := by
  conv => lhs; rw [p.as_sum_range_C_mul_X_pow]
  simp only [read, map_sum, derivative_C_mul, eval_finset_sum,eval_mul,eval_C,
    mul_sum,← sum_add_distrib]
  exact sum_congr rfl (fun i _ => by ring)

theorem samples (s : Finset K) (r : K → ℕ) (a b c : K → K)
    (h : ∀ x ∈ s, 1 ≤ r x ∧ r x ≤ 3)
    (hb : ∀ x ∈ s, r x < 2 → b x = 0) (hc : ∀ x ∈ s, r x < 3 → c x = 0)
    (hz : ∀ j < ∑ y ∈ s, r y,
       ∑ y ∈ s, read y (a y) (b y) (c y) (X^j) = 0) :
    ∀ x ∈ s, a x = 0 ∧ b x = 0 ∧ c x = 0 := by
  apply jets s r a b c h hb hc
  intro p hp
  simp_rw [expand _ _ _ _ p]
  rw [sum_comm]
  apply sum_eq_zero
  intro i hi
  rw [← mul_sum, hz i (lt_of_le_of_lt (Nat.le_of_lt_succ (mem_range.mp hi)) hp),mul_zero]

#print axioms expand
#print axioms samples
#print axioms values
#print axioms kill
#print axioms identify
#print axioms root_nonzero
#print axioms degree
#print axioms jets
end JetRank
