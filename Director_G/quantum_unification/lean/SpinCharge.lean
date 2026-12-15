import SpinRows
import SpinDFT
import Mathlib.Tactic.LinearCombination

/- The measured Fourier coefficient and the matrix use different roots:
one for the hidden character and its square for the chirp. -/
namespace SpinCharge
open SpinRows SpinDFT Finset
open scoped ComplexOrder
noncomputable section
variable {m : ℕ} {z : ℤ → ℂ}

lemma reflect {a : ℤ} (hd : |a| = 2*(m:ℤ)) :
    ∃ k : ℤ, a = 2*m+4*m*k := by
  by_cases h : 0 ≤ a
  · rw [abs_of_nonneg h] at hd
    exact ⟨0,by omega⟩
  · rw [abs_of_neg (by omega : a < 0)] at hd
    exact ⟨-1,by omega⟩

theorem parityPeriod (root : Root m z) (p : ℕ → ℕ → ℂ)
    (par : ∀ l r, p l r ≠ 0 → (2:ℤ) ∣ (l:ℤ)+r)
    (a b c d : ℤ) (hc : |c-a| = 2*(m:ℤ)) (hd : |d-b| = 2*(m:ℤ)) :
    forward m z p a b = forward m z p c d := by
  obtain ⟨g,hg⟩ := reflect hc
  obtain ⟨h,hh⟩ := reflect hd
  unfold forward
  refine sum_congr rfl fun l _ => sum_congr rfl fun r _ => ?_
  by_cases hp : p l r = 0
  · simp [hp]
  obtain ⟨s,hs⟩ := par l r hp
  have hshift : c*l+d*r = (a*l+b*r)+4*(m:ℤ)*(s+g*l+h*r) := by
    rw [sub_eq_iff_eq_add.mp hg,sub_eq_iff_eq_add.mp hh]
    linear_combination 2*(m:ℤ)*hs
  rw [hshift,root.mul (a*l+b*r) (4*(m:ℤ)*(s+g*l+h*r)),(root.ker _).mpr (dvd_mul_right _ _),mul_one]

theorem evenRoot (root : Root m z) {a : ℤ} (ha : |a| < 2*(m:ℤ))
    (h : z (2*a) = 1) : a = 0 := by
  obtain ⟨k,hk⟩ := (root.ker _).mp h
  rw [abs_lt] at ha
  rcases lt_trichotomy k 0 with h0|h0|h0
  · have h1 := mul_le_mul_of_nonneg_left (show k ≤ -1 by omega)
      (show (0:ℤ) ≤ 4*m by omega)
    omega
  · rw [h0,mul_zero] at hk; omega
  · have h1 := mul_le_mul_of_nonneg_left (show 1 ≤ k by omega)
      (show (0:ℤ) ≤ 4*m by omega)
    omega

theorem sameParityLaw (hm : 0 < m) (root : Root m z) (p : ℕ → ℕ → ℂ)
    (par : ∀ l r, p l r ≠ 0 → (2:ℤ) ∣ (l:ℤ)+r)
    (ps : (kernel m (fun a => z (2*a)) (forward m z p)).PosSemidef)
    {x y u v : ℕ} (hx : x < 4*m) (hy : y < 4*m) (hu : u < 4*m) (hv : v < 4*m)
    (xu : (2:ℤ) ∣ ((x:ℤ)-u)) (yv : (2:ℤ) ∣ ((y:ℤ)-v)) :
    p x y = p u v := by
  refine uniform root p ?_ hx hy hu hv xu yv
  intro i j hi hj h
  have nz : ∀ a, z (2*a) ≠ 0 := by
    intro a h0
    have hz := (root.ker 0).mpr (dvd_zero _)
    rw [← add_neg_cancel (2*a),root.mul,h0,zero_mul] at hz
    exact zero_ne_one hz
  have aux : ∀ d, special m d → 2*(m:ℤ) ∣ d := by
    intro d hsp
    rcases hsp with e|e
    · rw [e]; exact dvd_zero _
    obtain ⟨k,hk⟩ := reflect e
    exact ⟨1+2*k,by rw [hk]; ring⟩
  have he := closedBox hm ps nz (fun a b => by rw [mul_add,root.mul])
    (fun _ ha hn => evenRoot root ha hn) (parityPeriod root p par) hi hj h
  exact ⟨aux i he.1,aux j he.2⟩

#print axioms parityPeriod
#print axioms evenRoot
#print axioms sameParityLaw
end
end SpinCharge
