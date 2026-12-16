import Mathlib.Analysis.Calculus.InverseFunctionTheorem.FDeriv
import Mathlib.Analysis.Normed.Module.FiniteDimension
import Mathlib.Analysis.Complex.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.NormNum
import Mathlib.LinearAlgebra.Dimension.Constructions
import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas
import Mathlib.Data.Complex.FiniteDimensional
import Mathlib.Tactic.FinCases

namespace SymmetryArc

open Filter Topology
abbrev Triple := ℂ × ℂ × ℂ

/- Only the diagonal actions are prescribed. The two remaining
   derivative blocks are allowed to be real-linear, not complex-linear. -/
structure Shape (d : Triple →L[ℝ] Triple) (a b : ℂ) : Prop where
  fst : ∀ u x y : ℂ, (d (u,x,y)).1 = u
  mid : ∀ x y : ℂ, (d (0,x,y)).2.1 = a*x
  lst : ∀ y : ℂ, (d (0,0,y)).2.2 = (-2*a/b)*y

theorem splitDerivative {d : Triple →L[ℝ] Triple} {a b : ℂ}
    (da : a ≠ 0) (db : b ≠ 0) (h : Shape d a b) :
    LinearMap.ker d.toLinearMap = ⊥ := by
  refine eq_bot_iff.mpr ?_
  rintro ⟨u,x,y⟩ hv
  change d (u,x,y) = 0 at hv
  have z := h.fst u x y
  rw [hv] at z
  have uz : u = 0 := z.symm
  rw [uz] at hv ⊢
  have m := h.mid x y
  rw [hv] at m
  have xz : x = 0 := (mul_eq_zero.mp m.symm).resolve_left da
  rw [xz] at hv ⊢
  have l := h.lst y
  rw [hv] at l
  have q : (-2:ℂ)*a/b ≠ 0 := div_ne_zero (mul_ne_zero (by norm_num) da) db
  have yz : y = 0 := (mul_eq_zero.mp l.symm).resolve_left q
  rw [yz]
  exact Submodule.zero_mem _

theorem coupledBranch {d : Triple →L[ℝ] Triple} {a b : ℂ}
    {F : Triple → Triple}
    (da : a ≠ 0) (db : b ≠ 0) (h : Shape d a b)
    (fixed : F 0 = 0) (tangent : HasStrictFDerivAt F d 0)
    (kept : ∀ x : Triple, (F x).1 = x.1) :
    ∃ arc : ℂ → Triple, Tendsto arc (𝓝 0) (𝓝 0) ∧ arc 0 = 0 ∧
      ∀ᶠ u in 𝓝 0, (arc u).1 = u ∧ F (arc u) = (u,0,0) := by
  have hinj := splitDerivative da db h
  have hfull : LinearMap.range d.toLinearMap = ⊤ :=
    LinearMap.range_eq_top.mpr
      (LinearMap.injective_iff_surjective.mp (LinearMap.ker_eq_bot.mp hinj))
  let J : Triple ≃L[ℝ] Triple := ContinuousLinearEquiv.ofBijective d hinj hfull
  have df : HasStrictFDerivAt F (J : Triple →L[ℝ] Triple) 0 := tangent
  have path : Tendsto (fun u : ℂ => (u,(0:ℂ),(0:ℂ))) (𝓝 0) (𝓝 (F 0)) := by
    rw [fixed]
    exact tendsto_id.prodMk_nhds (tendsto_const_nhds.prodMk_nhds tendsto_const_nhds)
  let inv := df.localInverse F J 0
  refine ⟨fun u => inv (u,0,0), df.localInverse_tendsto.comp path,?_,?_⟩
  · have h0 : inv (F 0) = 0 := df.localInverse_apply_image
    rw [fixed] at h0
    exact h0
  · filter_upwards [path.eventually df.eventually_right_inverse] with u hu
    refine ⟨?_,hu⟩
    rw [← kept]
    exact congrArg Prod.fst hu

abbrev Word := Fin 3 × Fin 3 × Fin 3 × Fin 3

def flipX : Word → Word | (x,y,z,w) => (z,y,x,w)
def flipY : Word → Word | (x,y,z,w) => (x,w,z,y)

def exchange (x : Fin 3) : ℕ := if x.val = 2 then 2 else 1 - x.val
def klein : Word → Bool
  | (x,y,z,w) => (x.val ^^^ exchange y ^^^ exchange z ^^^ w.val) == 0

def first : Word := (0,0,1,1)

set_option maxRecDepth 6000 in
set_option maxHeartbeats 550000 in
theorem oddSupport :
    ∀ w : Word, klein w = true → klein (flipX w) = true →
      klein (flipY w) = true → flipX w ≠ w → flipY w ≠ w →
      w = first ∨ w = flipX first ∨ w = flipY first ∨ w = flipX (flipY first) := by
  rintro ⟨x,y,z,w⟩
  fin_cases x <;> fin_cases y <;> fin_cases z <;> fin_cases w <;> decide

section Actions
variable {K : Type*} [Field K] [CharZero K] (L : Word → K)

theorem fixedWord {a : K} (h : a = -a) : a = 0 := by
  apply (mul_eq_zero.mp (show 2*a = 0 by linear_combination h)).resolve_left
  norm_num

omit [CharZero K] in
theorem isolateNormal
    (x : ∀ w, L (flipX w) = - L w)
    (y : ∀ w, L (flipY w) = - L w) :
    L first - L (flipX first) - L (flipY first) + L (flipX (flipY first)) =
      4 * L first := by
  rw [x,x,y]
  ring

theorem oneTestSuffices
    (invar : ∀ w, klein w ≠ true → L w = 0)
    (x : ∀ w, L (flipX w) = - L w)
    (y : ∀ w, L (flipY w) = - L w)
    (e : L first - L (flipX first) - L (flipY first) + L (flipX (flipY first)) = 0) :
    ∀ w, L w = 0 := by
  rw [isolateNormal L x y] at e
  have a := (mul_eq_zero.mp e).resolve_left (by norm_num)
  intro w
  by_contra h
  have j : L (flipX w) ≠ 0 := by rw [x]; exact neg_ne_zero.mpr h
  have k : L (flipY w) ≠ 0 := by rw [y]; exact neg_ne_zero.mpr h
  have p : flipX w ≠ w := fun bad => h (fixedWord (by simpa only [bad] using x w))
  have q : flipY w ≠ w := fun bad => h (fixedWord (by simpa only [bad] using y w))
  rcases oddSupport w (by by_contra h₀; exact h (invar w h₀))
    (by by_contra h₀; exact j (invar _ h₀))
    (by by_contra h₀; exact k (invar _ h₀)) p q with f|f|f|f <;>
    apply h <;> rw [f] <;> simp only [x,y,a,neg_zero]

omit [CharZero K] in
theorem twoProjections {x y a b c d : K}
    (det : a*d - b*c ≠ 0)
    (l : a*x+b*y=0) (r : c*x+d*y=0) : x=0 ∧ y=0 := by
  have firstEq : (a*d - b*c)*x = 0 := by
    linear_combination d*l - b*r
  have secondEq : (a*d - b*c)*y = 0 := by
    linear_combination a*r - c*l
  exact ⟨(mul_eq_zero.mp firstEq).resolve_left det,
    (mul_eq_zero.mp secondEq).resolve_left det⟩

omit [CharZero K] in
theorem criticalProjection {h k u a b c d x y : K}
    (h0 : h ≠ 0) (k0 : k ≠ 0) (det : a*d-b*c ≠ 0)
    (l : a*x+b*y=k*u) (r : c*x+d*y=h*u) :
    u = 0 ↔ x = 0 ∧ y = 0 := by
  constructor
  · intro z
    rw [z,mul_zero] at l r
    exact twoProjections det l r
  · rintro ⟨z,w⟩
    rw [z,w,mul_zero,mul_zero,add_zero] at l r
    by_contra off
    exact (mul_ne_zero (mul_ne_zero k0 h0) off) (by rw [mul_assoc,← r,mul_zero])

omit [CharZero K] in
theorem schurShift {c : K} (h : c ≠ 0) (l s e : K) :
    c*(l-s^2/c) - (2*s*e+e^2) = l*c - (s+e)^2 := by
  field_simp
  ring

theorem transverseTest {c : K} (h : c ≠ 0) (a : K) (z : a ≠ 0) :
    (-2)*a/c ≠ 0 := div_ne_zero (mul_ne_zero (by norm_num) z) h

omit [CharZero K] in
theorem sumSymmetry
    (m : Word → K)
    (half : ∀ w, m (flipX (flipY w)) = m w) :
    (∀ w, (m (flipX w) - m (flipY (flipX w))) = -(m w - m (flipY w))) ∧
    (∀ w, (m (flipY w) - m (flipY (flipY w))) = -(m w - m (flipY w))) := by
  constructor
  · rintro ⟨x,y,z,w⟩
    have h := half (x,y,z,w)
    have j := half (x,w,z,y)
    simp only [flipX,flipY] at *
    rw [h,j,neg_sub]
  · rintro ⟨x,y,z,w⟩
    simp only [flipY,neg_sub]
end Actions

#print axioms splitDerivative
#print axioms coupledBranch
#print axioms oddSupport
#print axioms fixedWord
#print axioms isolateNormal
#print axioms oneTestSuffices
#print axioms twoProjections
#print axioms criticalProjection
#print axioms schurShift
#print axioms transverseTest
#print axioms sumSymmetry

end SymmetryArc
