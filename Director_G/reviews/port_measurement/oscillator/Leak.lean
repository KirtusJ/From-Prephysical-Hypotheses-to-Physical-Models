import Mathlib

namespace SettingMessage
open Finset

/-- At a fixed classical hidden state the two answers on Alice's side are
    deterministic. The two possible pointer measurements have marginal
    biases u, v for the first setting and w, z for the second.
    d bounds the conditional trace distance between messages. -/
theorem branch (a b u v w z d : ℝ)
    (ha : a = 1 ∨ a = -1) (hb : b = 1 ∨ b = -1)
    (hu : |u| ≤ 1) (hw : |w| ≤ 1) (hv : |v| ≤ 1) (hz : |z| ≤ 1)
    (hx : |u-w| ≤ 2*d) (hy : |v-z| ≤ 2*d) :
    a*(u+v)+b*(w-z) ≤ 2+2*d := by
  rw [abs_le] at hu hw hv hz hx hy
  rcases ha with h|h <;> rcases hb with g|g <;> rw [h,g] <;> linarith

theorem mixture {ι : Type} (I : Finset ι) (p S d : ι → ℝ)
    (hp : ∀ i ∈ I, 0 ≤ p i) (hn : ∑ i ∈ I, p i = 1)
    (b : ∀ i ∈ I, S i ≤ 2+2*d i) :
    ∑ i ∈ I, p i * S i ≤ 2 + 2 * ∑ i ∈ I, p i*d i := by
  calc
    _ ≤ ∑ i ∈ I, p i * (2+2*d i) :=
      sum_le_sum fun i hi => mul_le_mul_of_nonneg_left (b i hi) (hp i hi)
    _ = _ := by
      simp only [mul_add, sum_add_distrib, ← sum_mul, hn, one_mul]
      rw [mul_sum]
      congr 1
      exact sum_congr rfl fun i _ => by ring

def message (x r : Bool) := xor x r
def bob (m r y : Bool) := if y then m else r

/-- Alice outputs the shared fair bit r. Bob has the classical one-time pad.
    The message marginal alone is fair for either setting. -/
theorem masked (x y r : Bool) :
    xor r (bob (message x r) r y) = (x && y) ∧
    message x false ≠ message x true := by
  cases x <;> cases y <;> cases r <;> decide

#print axioms branch
#print axioms mixture
#print axioms masked
end SettingMessage
