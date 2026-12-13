import Mathlib

namespace Persistent

/-- Three rows of the unlatched square. The transverse Hamiltonian may be arbitrary.
    A dark outer row forces both inner rows and the injected stem amplitude to vanish. -/
theorem strip {V : Type} [AddCommGroup V] [Module ℂ V]
    (T : V →ₗ[ℂ] V) (z : ℂ) (a b c x : V) (hc : c = 0)
    (h2 : z • c = T c + b) (h1 : z • b = T b + c + a)
    (h0 : z • a = T a + b + x) : a = 0 ∧ b = 0 ∧ x = 0 := by
  subst c
  simp at h2
  subst b
  simp at h1
  subst a
  simp at h0
  simp [h0]

/-- From the corner toward the start. No equation at the detuned start is used. -/
theorem stem (u : ℕ → ℂ) (z : ℂ) (a : u 0 = 0) (b : u 1 = 0)
    (edge : ∀ n < 9, z * u (n+1) = u n + u (n+2)) :
    ∀ n ≤ 10, u n = 0 := by
  intro n h
  induction n using Nat.strong_induction_on with
  | h n ih =>
    match n with
    | 0 => exact a
    | 1 => exact b
    | k+2 =>
      have e := edge k (by omega)
      rw [ih k (by omega) (by omega), ih (k+1) (by omega) (by omega)] at e
      simpa using e.symm

/-- The minimal information needed from the lifetime observable and its trace. -/
theorem survival (tau t bound p m : ℝ)
    (htau : 1362956258615105000 ≤ tau) (ht : t ≤ 10^17)
    (hb : bound ≤ 1401897866004110000) (hp : 0 ≤ p)
    (hm : tau - t ≤ m) (hl : m ≤ bound * p) : 0.90089 < p := by
  have := mul_le_mul_of_nonneg_right hb hp
  linarith

/-- Balance on every latch edge for a clock with 19,6,1 states per sector. -/
theorem flux (g q r : ℝ) (h : g = q*r) :
    g * 1 = q*r ∧ g*r = q*r^2 := by subst g; constructor <;> ring

noncomputable def share (r : ℝ) := r^2 / (19+6*r+r^2)

theorem monotone {x y : ℝ} (h : 0 ≤ x) (k : x ≤ y) : share x ≤ share y := by
  have n : 0 ≤ y := le_trans h k
  unfold share
  rw [div_le_div_iff₀ (by positivity) (by positivity)]
  have v : 0 ≤ (y-x)*(19*(y+x)+6*x*y) :=
    mul_nonneg (sub_nonneg.mpr k) (by positivity)
  linarith

theorem reverse (s r : ℝ) (lo : 2.02251153 ≤ s) (hi : s ≤ 2.02251155)
    (hr : 0 ≤ r) :
    (r ≤ 536 → s * share r < 2) ∧ (537 ≤ r → 2 < s * share r) := by
  have hn : 0 ≤ s := by linarith
  constructor
  · intro h
    have b := mul_le_mul_of_nonneg_left (monotone hr h) hn
    have c : s * share 536 < 2 := by norm_num [share]; linarith
    exact lt_of_le_of_lt b c
  · intro h
    have b := mul_le_mul_of_nonneg_left (monotone (by norm_num : (0:ℝ) ≤ 537) h) hn
    have c : 2 < s * share 537 := by norm_num [share]; linarith
    exact lt_of_lt_of_le c b

theorem window (s p : ℝ) (hs : 2.02251153 ≤ s) (hp : 0.99255 ≤ p) :
    2.0074 < s*p := by
  have := mul_le_mul hs hp (by norm_num) (by linarith)
  linarith

theorem quiet (s p : ℝ) (hs : s ≤ 2.02251155) (hp : p ≤ 0.987) (h : 0 ≤ p) :
    s*p < 2 := by
  have := mul_le_mul_of_nonneg_right hs h
  linarith

/-- A union bound, valid for arbitrary sampling times and correlated flags.
    miss bounds the joint mass of an initially filled run with any missed check. -/
theorem history (k : ℕ) (r p miss allSeen : ℝ) (hr : 0 < r)
    (hp : p = share r) (hm : miss ≤ k*(1-p))
    (hs : allSeen*p + miss = p) :
    1 - k*((19+6*r)/r^2) ≤ allSeen := by
  have h : 0 < p := by rw [hp]; unfold share; positivity
  have id : (19+6*r)/r^2 * p = 1-p := by
    rw [hp]
    unfold share
    have ht : 0 < 19+6*r+r^2 := by positivity
    field_simp
  apply le_of_mul_le_mul_right _ h
  rw [sub_mul, one_mul, mul_assoc, id]
  linarith

theorem resetTail : Real.exp (-2000/537) < 0.026 := by
  have h := Real.add_one_le_exp ((2000:ℝ)/537/128)
  have g := pow_le_pow_left₀ (by norm_num) h 128
  rw [← Real.exp_nat_mul] at g
  norm_num at g
  have hr : (2000:ℝ)/537 = 128 * (2000/537/128) := by norm_num
  rw [neg_div, Real.exp_neg, hr, inv_lt_comm₀ (by positivity) (by norm_num)]
  norm_num at *
  linarith

theorem refill (a b : ℝ) (ha : 1 - (19+6*537:ℝ)/537^2 ≤ a)
    (hb : b ≤ Real.exp (-2000/537)) : 0.9627 < a - b := by
  have := resetTail
  linarith

#print axioms history
#print axioms resetTail
#print axioms refill
#print axioms strip
#print axioms stem
#print axioms survival
#print axioms flux
#print axioms monotone
#print axioms reverse
#print axioms window
#print axioms quiet
end Persistent
