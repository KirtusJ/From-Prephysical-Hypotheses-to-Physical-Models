import Mathlib

namespace Lasting
open Finset

-- Trace over the unnormalized joint yes branch.
variable {A : Type} [AddCommGroup A]

theorem telescoping (K : A →+ A) (u : A) (n : ℕ) :
    ∑ i ∈ range n, K^[i] (u - K u) = u - K^[n] u := by
  induction n with
  | zero => simp
  | succ n ih =>
    rw [sum_range_succ, ih]
    have sub (j : ℕ) : K^[j] (u - K u) = K^[j] u - K^[j] (K u) := by
      induction j with
      | zero => rfl
      | succ j hj =>
        simp only [Function.iterate_succ_apply', hj, map_sub]
    rw [sub, Function.iterate_succ_apply]
    abel

theorem survival {N : ℕ} (s : ℕ → ℝ) {d e : ℝ}
    (start : s 0 = 1)
    (keep : ∀ j ∈ range N, 1-e ≤ s (j+1))
    (mass : ∑ j ∈ range (N+1), s j ≤ d) :
    1 + N * (1-e) ≤ d := by
  rw [sum_range_succ', start, add_comm] at mass
  apply le_trans _ mass
  apply add_le_add_left
  simpa only [sum_const, card_range, nsmul_eq_mul] using (sum_le_sum keep)

theorem differenceBound {p d z : ℝ} (hd : 2*d = p-1)
    (ch : 4*z = p+1) :
    d - (p-3)/4 = z ∧ p*d = d^2 + (p-1)*z := by
  constructor
  · linarith
  · rw [show d = (p-1)/2 by linarith, show z = (p+1)/4 by linarith]
    ring

theorem welchAlgebra {p d err : ℝ} (hp : 0 < p)
    (gram : p^2 ≤ d * (p + p*(p-1)*err)) :
    p-d ≤ d*(p-1)*err := by
  apply le_of_mul_le_mul_left _ hp
  linarith

theorem repeatOrbit {X : Type} (f : X → X) (x : X) {u v : ℕ} (hlt : u < v)
    (inj : Function.Injective f) (he : f^[u] x = f^[v] x) :
    0 < v-u ∧ f^[v-u] x = x := by
  refine ⟨by omega, (inj.iterate u) ?_⟩
  rw [← Function.iterate_add_apply, Nat.add_sub_of_le hlt.le]
  exact he.symm

theorem twentyTensor {rank : ℕ} (h : 20 - (rank:ℝ) ≤ rank * (20-1) * ((1:ℝ)/3)^2) :
    6 < rank := by
  by_contra! h'
  have : (rank:ℝ) ≤ 6 := by exact_mod_cast h'
  linarith

theorem threeCycles (a b c : ℕ) (ha : 1 < a) (hb : a < b) (hc : b < c)
    (hd : a+b+c ≤ 15) : a+b ≤ 8 ∨ (a = 4 ∧ b = 5 ∧ c = 6) := by omega

#print axioms twentyTensor
#print axioms threeCycles
#print axioms telescoping
#print axioms survival
#print axioms differenceBound
#print axioms welchAlgebra
#print axioms repeatOrbit
end Lasting
