import Mathlib.Analysis.Complex.Basic
import Mathlib.Algebra.BigOperators.Intervals
import Mathlib.Data.Int.Interval
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Linarith

/- Centered frequencies, ordinary nonnegative representatives of charges.
No choice of a numerical root or tolerance enters the finite inversion. -/
namespace SpinDFT
open Finset
noncomputable section

variable {m : ℕ} {z : ℤ → ℂ}

structure Root (m : ℕ) (z : ℤ → ℂ) : Prop where
  mul : ∀ a b, z (a+b) = z a * z b
  ker : ∀ a, z a = 1 ↔ (4*(m:ℤ)) ∣ a

def center (m i : ℕ) : ℤ := (i:ℤ)-2*m

lemma telesc (f : ℕ → ℂ) (n : ℕ) :
    ∑ i ∈ range n, (f (i+1) - f i) = f n - f 0 := by
  induction n with
  | zero => simp
  | succ n h => rw [sum_range_succ,h]; ring

theorem orth (root : Root m z) {a b : ℕ} (ha : a < 4*m) (hb : b < 4*m) :
    ∑ i ∈ range (4*m), z (center m i * ((a:ℤ)-b)) =
     if a = b then (↑(4*m):ℂ) else 0 := by
  by_cases he : a = b
  · subst b
    have z0 : z 0 = 1 := (root.ker _).mpr (dvd_zero _)
    simp [z0]
  rw [if_neg he]
  let d := (a:ℤ)-b
  have hne : z d ≠ 1 := by
    intro h
    obtain ⟨k,hk⟩ := (root.ker d).mp h
    dsimp [d] at hk
    rcases lt_trichotomy k 0 with h0|h0|h0
    · have h1 := mul_le_mul_of_nonneg_left (show k ≤ -1 by omega)
        (show (0:ℤ) ≤ 4*m by omega)
      omega
    · rw [h0,mul_zero] at hk; omega
    · have h1 := mul_le_mul_of_nonneg_left (show 1 ≤ k by omega)
        (show (0:ℤ) ≤ 4*m by omega)
      omega
  let f (i : ℕ) := z (center m i * d)
  have hper : f (4*m) = f 0 := by
    unfold f
    rw [show center m (4*m) * d = center m 0 * d + 4*(m:ℤ)*d by
      unfold center; push_cast; ring,root.mul,(root.ker _).mpr (dvd_mul_right _ _),mul_one]
  have hs : ∀ i, f i * (z d - 1) = f (i+1) - f i := by
    intro i
    unfold f
    rw [show center m (i+1) * d = center m i * d + d by
      unfold center; push_cast; ring,root.mul]
    ring
  change ∑ i ∈ range (4*m), f i = 0
  apply (mul_eq_zero.mp (show (∑ i ∈ range (4*m), f i)*(z d-1) = 0 by
    rw [sum_mul]; simp_rw [hs]; rw [telesc,hper,sub_self])).resolve_right
  exact sub_ne_zero.mpr hne

def forward (m : ℕ) (z : ℤ → ℂ) (p : ℕ → ℕ → ℂ) (i j : ℤ) :=
  ∑ a ∈ range (4*m), ∑ b ∈ range (4*m), z (i*a+j*b)*p a b

def back (m : ℕ) (z : ℤ → ℂ) (f : ℤ → ℤ → ℂ) (x y : ℕ) :=
  ∑ i ∈ range (4*m), ∑ j ∈ range (4*m),
    z (-(center m i * x + center m j * y))*f (center m i) (center m j)

lemma exchange (s : Finset ℕ) (g : ℕ → ℕ → ℕ → ℕ → ℂ) :
    ∑ i ∈ s, ∑ j ∈ s, ∑ a ∈ s, ∑ b ∈ s, g i j a b =
    ∑ a ∈ s, ∑ b ∈ s, ∑ i ∈ s, ∑ j ∈ s, g i j a b := by
  have hs : ∀ i, (∑ j ∈ s, ∑ a ∈ s, ∑ b ∈ s, g i j a b) =
      ∑ a ∈ s, ∑ b ∈ s, ∑ j ∈ s, g i j a b := by
    intro i
    rw [sum_comm]
    exact sum_congr rfl fun _ _ => sum_comm
  simp_rw [hs]
  rw [sum_comm]
  exact sum_congr rfl fun _ _ => sum_comm

theorem invert (root : Root m z) (p : ℕ → ℕ → ℂ) {x y : ℕ}
    (hx : x < 4*m) (hy : y < 4*m) :
    back m z (forward m z p) x y = (↑(4*m):ℂ)^2*p x y := by
  unfold back forward
  simp_rw [mul_sum]
  rw [exchange]
  have hh : ∀ a b i j : ℕ,
       z (-(center m i*x + center m j*y)) * (z (center m i*a+center m j*b)*p a b)
       = z (center m i*((a:ℤ)-x)) * (z (center m j*((b:ℤ)-y))*p a b) := by
    intro a b i j
    rw [← mul_assoc,← root.mul,← mul_assoc,← root.mul]
    congr 2
    ring
  simp_rw [hh,← mul_sum,← sum_mul]
  have hx' : ∀ a ∈ range (4*m), (∑ i ∈ range (4*m),z (center m i*((a:ℤ)-x))) =
      if a = x then (↑(4*m):ℂ) else 0 := fun _ ha => orth root (mem_range.mp ha) hx
  have hy' : ∀ b ∈ range (4*m), (∑ i ∈ range (4*m),z (center m i*((b:ℤ)-y))) =
      if b = y then (↑(4*m):ℂ) else 0 := fun _ hb => orth root (mem_range.mp hb) hy
  rw [sum_eq_single_of_mem x (mem_range.mpr hx)]
  · rw [sum_eq_single_of_mem y (mem_range.mpr hy)]
    · rw [hx' x (mem_range.mpr hx),hy' y (mem_range.mpr hy)]
      simp [pow_two,mul_assoc]
    · intro b hb hne
      rw [hy' b hb,if_neg hne,zero_mul,mul_zero]
  · intro a ha hne
    exact sum_eq_zero fun b _ => by rw [hx' a ha,if_neg hne,zero_mul]

theorem uniform (root : Root m z) (p : ℕ → ℕ → ℂ)
    (support : ∀ i j : ℤ, |i| ≤ 2*(m:ℤ) → |j| ≤ 2*(m:ℤ) →
      forward m z p i j ≠ 0 → 2*(m:ℤ) ∣ i ∧ 2*(m:ℤ) ∣ j)
    {x y u v : ℕ} (hx : x < 4*m) (hy : y < 4*m) (hu : u < 4*m) (hv : v < 4*m)
    (xu : (2:ℤ) ∣ ((x:ℤ)-u)) (yv : (2:ℤ) ∣ ((y:ℤ)-v)) :
    p x y = p u v := by
  have hn : (↑(4*m):ℂ) ≠ 0 := by
    exact_mod_cast (show 4*m ≠ 0 by omega)
  apply mul_left_cancel₀ (pow_ne_zero 2 hn)
  rw [← invert root p hx hy, ← invert root p hu hv]
  unfold back
  refine sum_congr rfl fun i hi => sum_congr rfl fun j hj => ?_
  by_cases hh : forward m z p (center m i) (center m j) = 0
  · rw [hh,mul_zero,mul_zero]
  rw [mem_range] at hi hj
  obtain ⟨⟨a,ha⟩,⟨b,hb⟩⟩ := support (center m i) (center m j)
    (by rw [abs_le]; unfold center; omega) (by rw [abs_le]; unfold center; omega) hh
  obtain ⟨c,hc⟩ := xu
  obtain ⟨d,hd⟩ := yv
  have shift : -(center m i*x+center m j*y) =
      -(center m i*u+center m j*v)+4*(m:ℤ)*(-(a*c+b*d)) := by
    rw [ha,hb, sub_eq_iff_eq_add.mp hc,sub_eq_iff_eq_add.mp hd]
    ring
  rw [shift, root.mul, (root.ker _).mpr (dvd_mul_right _ _),mul_one]

#print axioms orth
#print axioms invert
#print axioms uniform
end
end SpinDFT
