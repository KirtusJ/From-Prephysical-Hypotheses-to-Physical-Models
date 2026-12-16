import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.LinearCombination
import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Group.Hom.End

namespace FilteredFields

/- The hypotheses in Filter correspond to a filtered cochain differential
   and the symmetric degree-one half-bracket.  This file proves the
   algebra after imposing them.  The geometric verification is separate. -/

variable {X Y Z : Type} [AddCommGroup X] [AddCommGroup Y] [AddCommGroup Z]

structure Filter (X Y Z : Type) [AddCommGroup X] [AddCommGroup Y] [AddCommGroup Z] where
  d : X →+ Y
  e : Y →+ Z
  B : X →+ X →+ Y
  leibniz : ∀ x, d x = 0 → e (B x x) = 0
  A : ℕ → AddSubgroup X
  C : ℕ → AddSubgroup Y
  down : ∀ {i j}, i ≤ j → ∀ {x}, x ∈ A j → x ∈ A i
  bracket : ∀ {i j x y}, x ∈ A i → y ∈ A j → B x y ∈ C (i + j)
  trunc : ∀ {i z}, 7 ≤ i → z ∈ C i → z = 0
  topExact : ∀ z, z ∈ C 6 → e z = 0 → ∃ x, x ∈ A 6 ∧ d x = z

variable (F : Filter X Y Z)

def mc (x : X) := F.d x + F.B x x

theorem vanish {i j : ℕ} {x y : X}
    (hx : x ∈ F.A i) (hy : y ∈ F.A j) (h : 7 ≤ i+j) :
    F.B x y = 0 := F.trunc h (F.bracket hx hy)

/-- One correction solves the whole quadratic equation, for any
    simultaneous superposition of the allowed leading directions. -/
theorem completion {w : X} (hw : w ∈ F.A 3) (closed : F.d w = 0) :
    ∃ r, r ∈ F.A 6 ∧ F.d r = -F.B w w ∧ mc F (w + r) = 0 := by
  obtain ⟨x,hx,hd⟩ := F.topExact _ (F.bracket hw hw) (F.leibniz w closed)
  let r := -x
  have hr : r ∈ F.A 6 := (F.A 6).neg_mem hx
  have dr : F.d r = -F.B w w := by rw [show r = -x from rfl, map_neg, hd]
  refine ⟨r, hr, dr, ?_⟩
  simp only [mc, map_add, AddMonoidHom.add_apply, closed, dr, vanish F hw hr (by decide),
    vanish F hr hw (by decide), vanish F hr hr (by decide), add_zero, zero_add, neg_add_cancel]

theorem highCommutes {x q : X} (hx : x ∈ F.A 3) (hq : q ∈ F.A 4) :
    F.B q x = 0 ∧ F.B x q = 0 :=
  ⟨vanish F hq hx (by decide), vanish F hx hq (by decide)⟩

/-- The same correction works on the entire affine translate by high cycles. -/
theorem highTranslate {x q : X} (hx : x ∈ F.A 3) (hq : q ∈ F.A 4)
    (dq : F.d q = 0) : mc F (x + q) = mc F x := by
  obtain ⟨a,b⟩ := highCommutes F hx hq
  simp only [mc, map_add, AddMonoidHom.add_apply, a, b, dq, vanish F hq hq (by decide),
    add_zero, zero_add]

theorem jointCompletion {w : X} (hw : w ∈ F.A 3) (closed : F.d w = 0) :
    ∃ r, r ∈ F.A 6 ∧ ∀ q, q ∈ F.A 4 → F.d q = 0 → mc F (w+r+q) = 0 := by
  obtain ⟨r, hr, _, hm⟩ := completion F hw closed
  have h : w+r ∈ F.A 3 := (F.A 3).add_mem hw (F.down (by decide : 3 ≤ 6) hr)
  exact ⟨r, hr, fun _ hq dq => (highTranslate F h hq dq).trans hm⟩

/- Filter the gauge source and target from their lowest grades upwards.
   At each stage a gauge parameter whose derivative has no component in
   that grade is itself zero there.  This is the H0 hypothesis. -/
section Gauge

variable {G V : Type}

theorem raises (A : ℕ → G → Prop) (P : ℕ → V → Prop) (d : G → V)
    (m : ℕ) (start : ∀ g, A 0 g)
    (down : ∀ i, i ≤ m → ∀ y, P m y → P i y)
    (inj : ∀ i, i < m → ∀ g, A i g → P (i+1) (d g) → A (i+1) g)
    (g : G) (hz : P m (d g)) : A m g := by
  suffices h : ∀ i, i ≤ m → A i g from h m le_rfl
  intro i hi
  induction i with
  | zero => exact start g
  | succ j ih => exact inj j hi g (ih (by omega)) (down _ hi _ hz)

/-- A new boundary in the protected subspace was already a boundary. -/
theorem oldBoundary (A : ℕ → G → Prop) (P : ℕ → V → Prop) (d d' : G → V)
    (m : ℕ) (start : ∀ g, A 0 g)
    (down : ∀ i, i ≤ m → ∀ y, P m y → P i y)
    (inj : ∀ i, i < m → ∀ g, A i g → P (i+1) (d' g) → A (i+1) g)
    (unchanged : ∀ g, A m g → d' g = d g)
    {z : V} (hz : P m z) (ex : ∃ g, d' g = z) : ∃ g, d g = z := by
  obtain ⟨g, rfl⟩ := ex
  exact ⟨g, (unchanged g (raises A P d' m start down inj g hz)).symm⟩

end Gauge

open Module

section Variation

variable {k A P U T : Type} [Field k] [AddCommGroup A] [Module k A]
  [AddCommGroup P] [Module k P] [AddCommGroup U] [Module k U]
  [AddCommGroup T] [Module k T]

/-- Project the actual variations to the small spectral subspace.
    The projection is onto when both dimensions agree and it stays injective. -/
theorem noDifferential [FiniteDimensional k P] [FiniteDimensional k U]
    (d : U →ₗ[k] T) (v : P →ₗ[k] U)
    (dim : finrank k P = finrank k U) (independent : Function.Injective v)
    (closed : ∀ p, d (v p) = 0) : d = 0 := by
  have onto : Function.Surjective v :=
    (LinearMap.injective_iff_surjective_of_finrank_eq_finrank dim).mp independent
  ext u
  obtain ⟨p, rfl⟩ := onto u
  exact closed p

/-- Count the surviving first cohomology after dividing by gauge variations.
    The domain, target and quotient are the finite small spaces. -/
theorem cluster [FiniteDimensional k A] [FiniteDimensional k U]
    (d : A →ₗ[k] U) (p : U →ₗ[k] P)
    (dim0 : finrank k A = 12) (dim1 : finrank k U = 85)
    (onto : Function.Surjective p) (ex : LinearMap.ker p = LinearMap.range d) :
    finrank k P = 73 + finrank k (LinearMap.ker d) := by
  have a := d.finrank_range_add_finrank_ker
  have b := p.finrank_range_add_finrank_ker
  rw [ex, LinearMap.range_eq_top.mpr onto, finrank_top] at b
  omega

end Variation

section Moment

variable {R S : Type} [AddCommGroup R] [Module ℝ R] [FiniteDimensional ℝ R]
  [AddCommGroup S] [Module ℝ S]

/-- Restricted moment derivative in imaginary orbit directions. The kernel
    of the action has been removed on the stabilizer-invariant subspace. -/
theorem momentInverse (action : R →ₗ[ℝ] S) (dm : S →ₗ[ℝ] R)
    (pair : R → R → ℝ) (lengthSq : S → ℝ)
    (zero : ∀ x, pair x 0 = 0)
    (pos : ∀ y, y ≠ 0 → 0 < lengthSq y)
    (free : Function.Injective action)
    (gram : ∀ x, pair x (dm (action x)) = lengthSq (action x)) :
    Function.Bijective (dm.comp action) := by
  have inj : Function.Injective (dm.comp action) := by
    rw [← LinearMap.ker_eq_bot, LinearMap.ker_eq_bot']
    intro x h
    have e : action x = 0 := by
      by_contra hn
      have f := gram x
      change dm (action x) = 0 at h
      rw [h, zero] at f
      exact (ne_of_lt (pos _ hn)) f
    exact free (e.trans (map_zero action).symm)
  exact ⟨inj, LinearMap.surjective_of_injective inj⟩

/-- Two neutral weak components with charges in units of one sixth.
    The diagonal generator has entries b,-b. -/
theorem unbrokenNeutral (b h c d : ℝ)
    (up : -b+3*h = 0) (raise : c = 0) (lower : d = 0) :
    b = 3*h ∧ c = 0 ∧ d = 0 := ⟨by linarith, raise, lower⟩

/-- The charged singlet kills the Abelian coefficient. The weak pair
    and three anti-triplets then remove both traceless blocks. -/
theorem completeBreak (b a r s h : ℝ) (singlet : 6*h = 0)
    (lepton : b-3*h = 0)
    (antiUp : -a-4*h = 0) (antiDown : -r+2*h = 0) (secondDown : -s+2*h = 0) :
    b = 0 ∧ a = 0 ∧ r = 0 ∧ s = 0 ∧ h = 0 := by
  constructor
  · linarith
  constructor
  · linarith
  constructor
  · linarith
  constructor <;> linarith

theorem chargeBalance : (6:ℤ)-3-3 = 0 ∧ (-4:ℤ)+2+2 = 0 ∧ (3:ℤ)-3 = 0 := by
  decide

end Moment

#print axioms vanish
#print axioms completion
#print axioms highCommutes
#print axioms highTranslate
#print axioms jointCompletion
#print axioms raises
#print axioms oldBoundary
#print axioms noDifferential
#print axioms cluster
#print axioms momentInverse
#print axioms unbrokenNeutral
#print axioms completeBreak
#print axioms chargeBalance

end FilteredFields
