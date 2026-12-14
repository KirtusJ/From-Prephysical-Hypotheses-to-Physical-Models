import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/- The accessible block has two basis vectors on each side. Write
the complex amplitudes as pairs. Components outside the block are
allowed. Products are unnormalized. No conditioning on the block. -/
namespace PairedWaves
noncomputable section

abbrev Amp := ℝ × ℝ
def times (z w : Amp) : Amp := (z.1*w.1-z.2*w.2, z.1*w.2+z.2*w.1)
def mass (z : Amp) : ℝ := z.1^2 + z.2^2
def cost (a b c d : Amp) : ℝ :=
  (mass a + mass d - 2*(b.1*c.1+b.2*c.2))/2

theorem product (s t u v : Amp) :
    0 ≤ cost (times s u) (times s v) (times t u) (times t v) := by
  have h : cost (times s u) (times s v) (times t u) (times t v) =
      ((s.1*u.1+s.2*u.2-t.1*v.1-t.2*v.2)^2 +
       (s.2*u.1-s.1*u.2-t.2*v.1+t.1*v.2)^2) / 2 := by
    simp only [cost,mass,times]
    ring
  rw [h]
  exact div_nonneg (add_nonneg (sq_nonneg _) (sq_nonneg _)) (by norm_num)

theorem mixtures {ι : Type*} (is : Finset ι) (w : ι → ℝ)
    (hw : ∀ i ∈ is, 0 ≤ w i) (s t u v : ι → Amp) :
    0 ≤ ∑ i ∈ is, w i * cost (times (s i) (u i)) (times (s i) (v i))
           (times (t i) (u i)) (times (t i) (v i)) :=
  Finset.sum_nonneg fun i hi => mul_nonneg (hw i hi) (product _ _ _ _)

-- Let the nontrivial phase be x + iy.
def corner (x y : ℝ) : Amp := ((x+1)/4,y/4)
def outside (x y : ℝ) : Amp := ((x-1)/4,y/4)
def middle : Amp := (1/2,0)

theorem allOutcomes (x y : ℝ) (h : x^2 + y^2 = 1) :
    mass (corner x (-y)) + mass (corner x y) + 2*mass middle +
      mass (outside x y) + mass (outside x (-y)) = 1 := by
  simp only [corner,outside,middle,mass]
  nlinarith

theorem measured (x y : ℝ) (h : x^2 + y^2 = 1) :
    cost (corner x (-y)) middle middle (corner x y) = (x-1)/8 := by
  simp only [cost,corner,mass,middle]
  nlinarith

theorem negative (x y : ℝ) (h : x^2 + y^2 = 1) (ne : x ≠ 1) :
    cost (corner x (-y)) middle middle (corner x y) < 0 := by
  rw [measured x y h]
  have hx : x ≤ 1 := by nlinarith [sq_nonneg y, sq_nonneg (x-1)]
  linarith [lt_of_le_of_ne hx ne]

-- A direct bound for the four local binary replies.
theorem classical (a b c d : ℝ) (ha : a^2 = 1) (hb : b^2 = 1)
    (hc : c^2 = 1) (hd : d^2 = 1) :
    (a*(c+d)+b*(c-d))^2 = 4 := by
  calc
    _ = a^2*(c+d)^2+b^2*(c-d)^2 + 2*a*b*(c^2-d^2) := by ring
    _ = 4 := by rw [ha,hb,hc,hd]; nlinarith

theorem fullScore (r : ℝ) (hr : 0 ≤ r) (hh : r^2 = 2) :
    2 < (2*r)*(1/2)+2*(1/2) := by nlinarith

#print axioms product
#print axioms mixtures
#print axioms allOutcomes
#print axioms measured
#print axioms negative
#print axioms classical
#print axioms fullScore
end
end PairedWaves
