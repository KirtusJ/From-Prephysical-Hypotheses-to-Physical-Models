import Mathlib

namespace ReturnCount
open Finset

variable {ι : Type} [Fintype ι]

-- Duration-average overlap expressed in terms of orbit mass and occupancy.
theorem variance (size u : ι → ℝ) (p : ℝ)
    (hp : ∑ i, size i * u i = (∑ i, size i) * p) :
    ∑ i, size i * u i ^ 2 =
      (∑ i, size i) * p ^ 2 + ∑ i, size i * (u i - p) ^ 2 := by
  calc
    _ = ∑ i, (size i * (u i - p) ^ 2 + (size i * u i) * (2*p) - size i * p ^ 2) := by
        apply sum_congr rfl
        intro i _
        ring
    _ = _ := by
        rw [sum_sub_distrib, sum_add_distrib, ← sum_mul, ← sum_mul, hp]
        ring

theorem lower (size u : ι → ℝ) (p : ℝ) (hs : ∀ i, 0 ≤ size i)
    (hp : ∑ i, size i * u i = (∑ i, size i) * p) :
    (∑ i, size i) * p ^ 2 ≤ ∑ i, size i * u i ^ 2 := by
  rw [variance size u p hp]
  exact le_add_of_nonneg_right (sum_nonneg fun i _ => mul_nonneg (hs i) (sq_nonneg _))

omit [Fintype ι] in
theorem occupiedOrbit (u : ι → ℝ) (p c : ℝ) (hp : 0 < p)
    (bound : ∀ i, u i ≤ c * p) (v : ι) (full : u v = 1) :
    1 / p ≤ c := by
  rw [div_le_iff₀ hp]
  exact full ▸ bound v

-- XOR of d consecutive values at stride two, counting down from h.
def wave (a : ℤ → Bool) : ℕ → ℤ → Bool
  | 0, _ => false
  | t+1, h => xor (a h) (wave a t (h-2))

def law (x : ℕ → ℤ → Bool) := ∀ t i, x (t+2) i =
  xor (x t i) (xor (x (t+1) (i-1)) (x (t+1) (i+1)))

theorem expand (x : ℕ → ℤ → Bool) (h : law x) (b : ∀ i, x 0 i = false)
    (t : ℕ) (i : ℤ) : x t i = wave (x 1) t (i+t-1) := by
  have step (s : ℕ) (j : ℤ) : x (s+1) j = xor (x 1 (j+s)) (x s (j-1)) := by
    induction s generalizing j with
    | zero => simp [b]
    | succ s ih =>
      rw [h s j, ih (j+1), show j+1-1=j by omega,
        show j+1+(s:ℤ)=j+↑(s+1:ℕ) by omega]
      cases x s j <;> cases x (s+1) (j-1) <;> cases x 1 (j+↑(s+1:ℕ)) <;> rfl
  induction t generalizing i with
  | zero => exact b i
  | succ t ih =>
    rw [step, ih (i-1), wave, show i+↑(t+1:ℕ)-1=i+t by omega,
        show i-1+(t:ℤ)-1=i+t-2 by omega]

theorem splitLast (a : ℤ → Bool) (d : ℕ) (i : ℤ) :
    wave a (d+1) i = xor (wave a d i) (a (i - 2*d)) := by
  induction d generalizing i with
  | zero => simp [wave]
  | succ d ih =>
    rw [wave, ih, wave, show i-2-2*(d:ℤ)=i-2*↑(d+1:ℕ) by omega]
    cases a i <;> cases wave a d (i-2) <;> cases a (i-2*↑(d+1:ℕ)) <;> rfl

theorem necessaryPeriod (a : ℤ → Bool) (d : ℕ) (blank : ∀ i, wave a d i = false)
    (i : ℤ) : a i = a (i-2*d) := by
  have e := splitLast a d i
  simpa [wave, blank] using e

#print axioms variance
#print axioms lower
#print axioms occupiedOrbit
#print axioms expand
#print axioms splitLast
#print axioms necessaryPeriod
end ReturnCount
