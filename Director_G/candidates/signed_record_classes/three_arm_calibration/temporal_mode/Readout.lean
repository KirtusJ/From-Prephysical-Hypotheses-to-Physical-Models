import Mathlib

namespace Readout

/-- Conditional delay score, with an upper bound on each nonconstant
    cosine coefficient and an error budget on the score. -/
theorem delay (dc b r : ℝ) (h : dc ≤ 31/40) (hb : b ≤ 1/10)
    (hs : r ≤ dc + b*(1-dc)) : (1+r)/2 ≤ 719/800 := by
  have ha := mul_le_mul_of_nonneg_right hb (show 0 ≤ 1-dc by linarith)
  linarith

/-- Meter gains are referred to incident energy, and the score is a
    mean of two normalized energies. All analytic bounds are inputs. -/
theorem pole (l m x y : ℝ) (hl : l ≤ 399505/1000000)
    (ht : l+m ≤ 51/100)
    (hs : x ≤ (31*l+9*m)/40 + 1/200)
    (hp : 358423/1000000 - 1/200 ≤ y) :
    x < 346/1000 ∧ 346/1000 < y := by
  constructor <;> linarith

/-- For a finite Fourier energy distribution, control all nonconstant
    harmonics by one number. The distribution need not be uniform. -/
theorem spectrum {ι : Type*} [Fintype ι] (e c : ι → ℝ) (z beta : ℝ)
    (he : ∀ k, 0 ≤ e k) (hc : ∀ k, c k ≤ beta) (hb : beta ≤ 1)
    (hdc : z ≤ 3/4) (hn : z + ∑ k, e k = 1) :
    z + ∑ k, e k*c k ≤ (3+beta)/4 := by
  have h := Finset.sum_le_sum (s := Finset.univ)
    (fun k _ => mul_le_mul_of_nonneg_left (hc k) (he k))
  rw [← Finset.sum_mul] at h
  linarith only [h, mul_nonneg (sub_nonneg.mpr hdc) (sub_nonneg.mpr hb),
    congrArg (fun u : ℝ => u*beta) hn]

/-- A finite menu of m delays falls into M^m phase boxes. Among one
    more than that many multiples, two vectors of box indices coincide.
    Subtracting the two indices gives the common near-period. -/
theorem collision {m M : ℕ} (box : Fin (M^m+1) → (Fin m → Fin M)) :
    ∃ i j, i < j ∧ box i = box j := by
  have h : Fintype.card (Fin m → Fin M) < Fintype.card (Fin (M^m+1)) := by simp
  obtain ⟨i,j,ne,eq⟩ := Fintype.exists_ne_map_eq_of_card_lt box h
  rcases lt_or_gt_of_ne ne with hlt|hgt
  · exact ⟨i,j,hlt,eq⟩
  · exact ⟨j,i,hgt,eq.symm⟩

#print axioms pole
#print axioms delay
#print axioms spectrum
#print axioms collision
end Readout
