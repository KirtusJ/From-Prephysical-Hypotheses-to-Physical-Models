import Mathlib.Data.Real.Sqrt
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.GCongr
import Mathlib.Tactic.Abel
import Mathlib.LinearAlgebra.BilinearMap
import Mathlib.Data.Complex.Exponential
import Mathlib.Data.Fintype.Card
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Analysis.SpecialFunctions.Log.Basic

namespace SpectralSampling

/- Gravitational spectroscopy. H is 8 r times the common angular integral.
   Discrete selection and rate estimates here are conditional on the
   production and spectral assumptions in Spectroscopy.md. -/

theorem angular_mass (r b a : ℝ) (hr : 0 < r) (hb : 1 - b^2 = 4*r) :
    8*r*((b/(1-b^2)+a)/2) = b+4*r*a := by
  rw [hb]
  field_simp
  ring

theorem spin_polynomials (r : ℝ) :
    r^4*(1-2*r) = r^3*(1-2*r)*r ∧
    r^4*(1 - 4*r + 3*r^2) = r^2*((1-2*r)^2- r^2)*r^2 ∧
    2*r^4 + r^3*(1-2*r) = r^3 ∧
    r^4 + 2*r^3*(1-2*r) + r^2*(1-4*r+3*r^2) = r^2*(1-2*r) := by
  constructor
  · ring
  refine ⟨?_, ?_, ?_⟩ <;> ring

theorem threshold_bounds (b r a L : ℝ) (hr : 0 ≤ r) (hb : 0 ≤ b)
    (hb1 : b ≤ 1) (eq : b^2 = 1-4*r) (ha : 0 ≤ a)
    (h1 : 4*r*a ≤ b) (h2 : 2*a ≤ L) :
    1 - 4*r ≤ b+4*r*a ∧ b+4*r*a ≤ 2 ∧ b+4*r*a ≤ 1+2*r*L := by
  exact ⟨by nlinarith [mul_nonneg hr ha], by linarith, by nlinarith⟩

theorem vector_estimate (r H L : ℝ) (hr : 0 ≤ r) (hi : r ≤ 1/4)
    (h : 1-4*r ≤ H) (hu : H ≤ 1+2*r*L) :
    1-8*r ≤ H*(1-4*r+3*r^2) ∧ H*(1-4*r+3*r^2) ≤ 1+2*r*L := by
  have a : 0 ≤ 1-4*r := by linarith
  have b : 0 ≤ H := a.trans h
  have c : 1-4*r ≤ 1-4*r+3*r^2 := by nlinarith
  have d : 1-4*r+3*r^2 ≤ 1 := by nlinarith
  constructor
  · exact le_trans (by nlinarith : 1-8*r ≤ (1-4*r)*(1-4*r))
      (mul_le_mul h c a b)
  · exact le_trans (mul_le_of_le_one_right b d) hu


theorem small_contaminants (w r H : ℝ) (hw : 0 < w)
    (hr : 0 ≤ r) (hi : r ≤ 1/4) (h : 0 ≤ H) (hu : H ≤ 2) :
    0 ≤ w*H*r^3 ∧ w*H*r^3 ≤ (4*r*w)^2/(8*w) ∧
    0 ≤ w*H*r^2*(1-2*r) ∧ w*H*r^2*(1-2*r) ≤ (4*r*w)^2/(8*w) := by
  have j : 0 ≤ 1-2*r := by linarith
  have z : (4*r*w)^2/(8*w) = w*2*r^2 := by field_simp; ring
  rw [z]
  have d : w*H*r^2 ≤ w*2*r^2 := by gcongr
  refine ⟨by positivity, ?_, by positivity, ?_⟩
  · rw [pow_succ, ← mul_assoc]
    exact le_trans (mul_le_of_le_one_right (by positivity) (by linarith)) d
  · exact le_trans (mul_le_of_le_one_right (by positivity) (by linarith)) d

theorem one_sample (a b z e : ℝ) (ha : 0 < a) (hb : 0 < b)
    (hz : 0 ≤ z) (active : z < a) (gap : a^2 ≤ 8*e*b) :
    z^2/(8*b) ≤ e := by
  apply (div_le_iff₀ (by positivity : 0 < 8*b)).mpr
  nlinarith


/-- One uncontaminated slot for strictly more samples than unknown thresholds. -/
theorem spare_slot {n m : ℕ} (hn : m < n)
    (w : Fin n → ℝ) (z : Fin m → ℝ) (q : Fin m → Fin n → ℝ) (e : ℝ)
    (hw : ∀ i, 0 < w i) (hz : ∀ k, 0 ≤ z k)
    (gap : ∀ i j, i < j → (w i)^2 ≤ 8*e*w j)
    (opening : ∀ k i, e < q k i → z k < w i)
    (decay : ∀ k i, q k i ≤ (z k)^2/(8*w i)) :
    ∃ i, ∀ k, q k i ≤ e := by
  by_contra h
  push_neg at h
  choose f hf using h
  have hpair (i j : Fin n) (lt : i < j) (eq : f i = f j) : False := by
    have hq := one_sample (w i) (w j) (z (f i)) e (hw i) (hw j) (hz _)
      (opening _ i (hf i)) (gap i j lt)
    rw [eq] at hq
    exact not_le.mpr (hf j) ((decay _ j).trans hq)
  have inj : Function.Injective f := by
    intro i j h'
    rcases lt_trichotomy i j with a | a | a
    · exact False.elim (hpair i j a h')
    · exact a
    · exact False.elim (hpair j i a h'.symm)
  have bad := Fintype.card_le_of_injective f inj
  simp only [Fintype.card_fin] at bad
  exact not_le.mpr hn bad


theorem estimate_min {n m : ℕ} (w : Fin n → ℝ) (z : Fin m → ℝ)
    (q : Fin m → Fin n → ℝ) (e : ℝ) (hn : m < n)
    (hw : ∀ i, 0 < w i) (hz : ∀ k, 0 ≤ z k)
    (gap : ∀ i j, i < j → (w i)^2 ≤ 8*e*w j)
    (opening : ∀ k i, e < q k i → z k < w i)
    (decay : ∀ k i, q k i ≤ (z k)^2/(8*w i))
    (pos : ∀ k i, 0 ≤ q k i)
    (out : Fin n → ℝ) (T err : ℝ)
    (model : ∀ i, |out i - T - ∑ k, q k i| ≤ err)
    (j : Fin n) (best : ∀ i, out j ≤ out i) :
    T-err ≤ out j ∧ out j ≤ T+err+m*e := by
  obtain ⟨i, hi⟩ := spare_slot hn w z q e hw hz gap opening decay
  have low : 0 ≤ ∑ k, q k j := Finset.sum_nonneg fun k _ => pos k j
  have high : ∑ k, q k i ≤ m*e := by
    simpa [nsmul_eq_mul] using
      (Finset.sum_le_card_nsmul Finset.univ (fun k => q k i) e (fun k _ => hi k))
  exact ⟨by linarith [(abs_le.mp (model j)).1], by linarith [best i, (abs_le.mp (model i)).2]⟩


theorem angular_differences (r : ℝ) (hr : 0 ≤ r) :
    (1 - 1/(1+r)^2)/2 = r*((1+r/2)/(1+r)^2) ∧
    (1 - 2/(1+r)^2 + 1/(1+2*r)^2)/6 =
       r^2*((1+2*r+2*r^2/3)/((1+r)^2*(1+2*r)^2)) := by
  constructor <;> field_simp <;> ring

theorem angular_estimates (r : ℝ) (hr : 0 ≤ r) :
    (1-2*r ≤ (1+r/2)/(1+r)^2 ∧ (1+r/2)/(1+r)^2 ≤ 1) ∧
    (1-6*r ≤ (1+2*r+2*r^2/3)/((1+r)^2*(1+2*r)^2) ∧
         (1+2*r+2*r^2/3)/((1+r)^2*(1+2*r)^2) ≤ 1) := by
  have d1 : 0 < (1+r)^2 := by positivity
  have d2 : 0 < (1+r)^2*(1+2*r)^2 := by positivity
  rw [le_div_iff₀ d1, div_le_iff₀ d1, le_div_iff₀ d2, div_le_iff₀ d2]
  refine ⟨⟨?_, ?_⟩, ?_, ?_⟩ <;>
    nlinarith [pow_nonneg hr 3, pow_nonneg hr 4, pow_nonneg hr 5]

theorem bounded_product (x y z a b c : ℝ)
    (hx : x ≤ 1) (hy : y ≤ 1) (hz : z ≤ 1)
    (h0 : 0 ≤ x) (h1 : 0 ≤ y)
    (ha : 1-a ≤ x) (hb : 1-b ≤ y) (hc : 1-c ≤ z) :
    1-(a+b+c) ≤ x*y*z ∧ x*y*z ≤ 1 := by
  have hxy : x*y ≤ 1 := (mul_le_of_le_one_right h0 hy).trans hx
  have hp : 0 ≤ x*y := mul_nonneg h0 h1
  have eq : 0 ≤ (1-x*y)*(1-z) :=
    mul_nonneg (sub_nonneg.mpr hxy) (sub_nonneg.mpr hz)
  refine ⟨?_, (mul_le_of_le_one_right hp hz).trans hxy⟩
  nlinarith [(mul_nonneg (sub_nonneg.mpr hx) (sub_nonneg.mpr hy))]

theorem two_energies (w A B R S : ℝ) (hw : 0 < w) :
    A/(8*w)+B/(4*w^2)+R/w^2 -
    2*(A/(8*(2*w))+B/(4*(2*w)^2)+S/(2*w)^2) =
    B/(8*w^2)+(R-S/2)/w^2 := by
  field_simp
  ring


theorem three_energies (w A B C L d : ℝ) (hw : 0 < w) :
    let v := fun x y : ℝ => A/(8*x)+(B*y+C)/(4*x^2)
    6*v (2*w) (L+d)-8*v (4*w) (L+2*d)-v w L = B*d/(8*w^2) := by
  dsimp only
  field_simp
  ring

theorem filter_error (v1 v2 v4 a1 a2 a4 e : ℝ)
    (h1 : |v1-a1| ≤ e) (h2 : |v2-a2| ≤ e) (h4 : |v4-a4| ≤ e) :
    |(6*v2-8*v4-v1)-(6*a2-8*a4-a1)| ≤ 15*e := by
  rw [abs_le] at *
  constructor <;> linarith

theorem shape_ratio (p q r w c : ℝ) (hq : 0 < q)
    (hw : 0 < w) (hc : 0 < c) :
    let z := c*p/w^2
    let y := z-2*c*q/w^3
    let x := 2*y-z+6*c*r/w^4
    z * (z-2*y+x) * 2 / (3*(z-y)^2) = p*r/q^2 := by
  dsimp only
  rw [show c*p/w^2-(c*p/w^2-2*c*q/w^3) = 2*c*q/w^3 by ring]
  field_simp
  ring

theorem scaled_overlap (a b x y : ℝ)
    (u v e : ℝ) (hu : |u-a*x| ≤ e)
    (hv : |v-b*y| ≤ e) (he : 2*e < b*y-a*x) :
    u < v := by
  linarith [(abs_le.mp hu).2,(abs_le.mp hv).1]


/-- The number of slots with any large unknown term bounds the failure
    probability when one slot is sampled after the list is fixed. -/
theorem count_large {n m : ℕ}
    (w : Fin n → ℝ) (z : Fin m → ℝ) (q : Fin m → Fin n → ℝ) (e : ℝ)
    (hw : ∀ i, 0 < w i) (hz : ∀ k, 0 ≤ z k)
    (gap : ∀ i j, i < j → (w i)^2 ≤ 8*e*w j)
    (opening : ∀ k i, e < q k i → z k < w i)
    (decay : ∀ k i, q k i ≤ (z k)^2/(8*w i))
    (bad : Finset (Fin n)) (hb : ∀ i ∈ bad, ∃ k, e < q k i) :
    bad.card ≤ m := by
  have hit : ∀ i : ↥bad, ∃ k, e < q k i := fun i => hb i.1 i.2
  choose f hf using hit
  have hpair (i j : ↥bad) (lt : i.1 < j.1) (eq : f i = f j) : False := by
    have hq := one_sample (w i) (w j) (z (f i)) e (hw i) (hw j) (hz _)
      (opening _ i (hf i)) (gap i j lt)
    rw [eq] at hq
    exact not_le.mpr (hf j) ((decay _ j).trans hq)
  have inj : Function.Injective f := by
    intro i j h'
    rcases lt_trichotomy i.1 j.1 with a | a | a
    · exact False.elim (hpair i j a h')
    · exact Subtype.ext a
    · exact False.elim (hpair j i a h'.symm)
  simpa using Fintype.card_le_of_injective f inj

#print axioms angular_mass
#print axioms spin_polynomials
#print axioms threshold_bounds
#print axioms vector_estimate
#print axioms small_contaminants
#print axioms one_sample
#print axioms spare_slot
#print axioms estimate_min
#print axioms angular_differences
#print axioms angular_estimates
#print axioms bounded_product
#print axioms two_energies
#print axioms three_energies
#print axioms filter_error
#print axioms shape_ratio
#print axioms scaled_overlap
#print axioms count_large

end SpectralSampling
