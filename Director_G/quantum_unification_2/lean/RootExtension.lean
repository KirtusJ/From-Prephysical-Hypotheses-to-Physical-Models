import Mathlib.Algebra.Group.Subgroup.Basic
import Mathlib.Algebra.Group.Hom.Basic
import Mathlib.Tactic.NoncommRing
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Abel

namespace RootExtension

/- Abstract positive-height lifting for degree-one connection forms.
   The ambient associative product can be taken in endomorphism-valued
   forms. The one and two subgroups are the permitted Lie-valued parts.
   The last hypothesis is associated-graded exactness at degree two. -/
variable {R : Type} [Ring R]

structure Layers (R : Type) [Ring R] where
  d : R →+ R
  one : AddSubgroup R
  two : AddSubgroup R
  fil : ℕ → AddSubgroup R
  lower : ∀ {i j}, i ≤ j → ∀ {z}, z ∈ fil j → z ∈ fil i
  mult : ∀ {i j a b}, a ∈ fil i → b ∈ fil j → a * b ∈ fil (i+j)
  deriv : ∀ {a}, a ∈ one → d (a * a) = d a * a - a * d a
  flat : ∀ {a}, a ∈ one → d (d a) = 0
  valued : ∀ {a}, a ∈ one → d a + a * a ∈ two
  solve : ∀ {n}, 2 ≤ n → ∀ {z}, z ∈ two → z ∈ fil n →
    d z ∈ fil (n+1) → ∃ b, b ∈ one ∧ b ∈ fil n ∧ z + d b ∈ fil (n+1)

variable (L : Layers R)

def curvature (a : R) := L.d a + a * a

theorem bianchi {a : R} (ha : a ∈ L.one) :
    L.d (curvature L a) = curvature L a * a - a * curvature L a := by
  unfold curvature
  rw [map_add, L.flat ha, L.deriv ha]
  noncomm_ring

theorem raises {a : R} {n : ℕ} (ha : a ∈ L.one) (h : a ∈ L.fil 1)
    (hz : curvature L a ∈ L.fil n) :
    L.d (curvature L a) ∈ L.fil (n+1) := by
  rw [bianchi L ha]
  apply (L.fil _).sub_mem (L.mult hz h)
  rw [Nat.add_comm n 1]
  exact L.mult h hz

theorem liftStep {a : R} {n : ℕ} (hn : 2 ≤ n) (ha : a ∈ L.one) (h : a ∈ L.fil 1)
    (hz : curvature L a ∈ L.fil n) :
    ∃ b, b ∈ L.one ∧ b ∈ L.fil n ∧ curvature L (a+b) ∈ L.fil (n+1) := by
  obtain ⟨b,hb,hbn,he⟩ := L.solve hn (L.valued ha) hz (raises L ha h hz)
  refine ⟨b,hb,hbn,?_⟩
  have heq : curvature L (a+b) = (curvature L a + L.d b) + b*a + a*b + b*b := by
    unfold curvature
    rw [map_add]
    noncomm_ring
  rw [heq]
  have hab : a*b ∈ L.fil (n+1) := by
    rw [Nat.add_comm n 1]
    exact L.mult h hbn
  have hb1 : b ∈ L.fil 1 := L.lower (by omega : 1 ≤ n) hbn
  exact (L.fil _).add_mem ((L.fil _).add_mem ((L.fil _).add_mem he
    (L.mult hbn h)) hab) (L.mult hbn hb1)

theorem approximate {a : R} (ha : a ∈ L.one) (h : a ∈ L.fil 1)
    (hd : L.d a = 0) (k : ℕ) :
    ∃ x, x ∈ L.one ∧ x ∈ L.fil 1 ∧ x-a ∈ L.fil 2 ∧ curvature L x ∈ L.fil (2+k) := by
  induction k with
  | zero =>
    refine ⟨a,ha,h,?_,?_⟩
    · rw [sub_self]
      exact (L.fil _).zero_mem
    · unfold curvature
      rw [hd,zero_add]
      exact L.mult (i := 1) (j := 1) h h
  | succ k ih =>
    obtain ⟨x,hx,h1,hdx,hcurv⟩ := ih
    obtain ⟨b,hb,hbn,hc⟩ := liftStep L (by omega : 2 ≤ 2+k) hx h1 hcurv
    have h2 : b ∈ L.fil 2 := L.lower (Nat.le_add_right 2 k) hbn
    refine ⟨x+b,L.one.add_mem hx hb,(L.fil 1).add_mem h1
      (L.lower (by decide : 1 ≤ 2) h2),?_,hc⟩
    rw [add_sub_right_comm]
    exact (L.fil _).add_mem hdx h2

theorem integrate {a : R} (ha : a ∈ L.one) (h : a ∈ L.fil 1)
    (hd : L.d a = 0) (k : ℕ)
    (trunc : ∀ {z}, z ∈ L.two → z ∈ L.fil (2+k) → z = 0) :
    ∃ x, x ∈ L.one ∧ x-a ∈ L.fil 2 ∧ curvature L x = 0 := by
  obtain ⟨x,hx,_,hx2,hc⟩ := approximate L ha h hd k
  exact ⟨x,hx,hx2,trunc (L.valued hx) hc⟩

section Moment
variable {W ι : Type} [AddCommGroup W] [Module ℝ W]
  [Fintype ι]

theorem positiveEnergy (q : ι → ℝ) (hq : ∀ i, 0 < q i)
    (α : W →ₗ[ℝ] (ι → ℝ)) (sep : Function.Injective α) {x : W} (hx : x ≠ 0) :
    0 < ∑ i, q i * (α x i)^2 := by
  have hn : ∃ i, α x i ≠ 0 := by
    by_contra h
    apply hx
    apply sep
    rw [map_zero]
    funext i
    exact Classical.byContradiction fun h' => h ⟨i,h'⟩
  obtain ⟨j,hj⟩ := hn
  exact Finset.sum_pos' (fun i _ => mul_nonneg (hq i).le (sq_nonneg _))
    ⟨j,Finset.mem_univ j,mul_pos (hq j) (sq_pos_of_ne_zero hj)⟩

variable [FiniteDimensional ℝ W]

theorem orbitIsomorphism (q : ι → ℝ) (hq : ∀ i, 0 < q i)
    (α : W →ₗ[ℝ] (ι → ℝ)) (sep : Function.Injective α)
    (M : W →ₗ[ℝ] W) (test : W → W →ₗ[ℝ] ℝ)
    (h : ∀ x, test x (M x) = ∑ i, q i * (α x i)^2) :
    Function.Bijective M := by
  have hi : Function.Injective M := by
    intro x y heq
    by_contra hxy
    have hh : M (x-y) = 0 := by rw [map_sub,heq,sub_self]
    have hp := positiveEnergy q hq α sep (sub_ne_zero.mpr hxy)
    rw [← h,hh,map_zero] at hp
    exact (lt_irrefl 0) hp
  exact ⟨hi,(LinearMap.injective_iff_surjective (f := M)).mp hi⟩
end Moment

section Sources

variable {W ι : Type} [AddCommGroup W] [Module ℝ W]

theorem separateShifts (D : W →ₗ[ℝ] W) (x δ : W) (a b : ℝ) :
    D (x - a • δ - b • δ) = D x - (a+b) • D δ := by
  rw [map_sub,map_sub,map_smul,map_smul,add_smul]
  abel

theorem hiddenCompensation (K : (ι → ℝ) →ₗ[ℝ] W) (x δ : W)
    (w u : ι → ℝ) (hw : K w = -x) (hu : K u = δ) (t r : ℝ) :
    (t • x - r • δ) + K (t • w + r • u) = 0 := by
  rw [map_add,map_smul,map_smul,hw,hu,smul_neg]
  abel

theorem visibleCompensation (K : (ι → ℝ) →ₗ[ℝ] W) (x δ : W)
    (w : ι → ℝ) (hw : K w = -x) (t a : ℝ) :
    (t • x - a • δ + a • δ) + K (t • w) = 0 := by
  rw [sub_add_cancel,map_smul,hw,smul_neg,add_neg_cancel]

theorem positiveWeights (t r w u : ℝ) (ht : 0 < t) (hr : 0 ≤ r)
    (hw : 0 < w) (hu : 0 ≤ u) : 0 < t*w+r*u := by
  positivity

end Sources

#print axioms bianchi
#print axioms raises
#print axioms liftStep
#print axioms approximate
#print axioms integrate
#print axioms positiveEnergy
#print axioms orbitIsomorphism
#print axioms separateShifts
#print axioms hiddenCompensation
#print axioms visibleCompensation
#print axioms positiveWeights

end RootExtension
