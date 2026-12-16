import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.NormNum
import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Module.LinearMap.Basic

namespace GaugeLattice

/- Even self-dual lattice in a real module. Roots here mean lattice
   vectors of square two. The identification of these vectors with gauge
   roots for an E8 sum, and the gauge interpretation, are external. -/
variable {E : Type*} [AddCommGroup E] [Module ℝ E]

structure Frame (E : Type*) [AddCommGroup E] [Module ℝ E] where
  B : E →ₗ[ℝ] E →ₗ[ℝ] ℝ
  symm : ∀ x z, B x z = B z x
  lat : E → Prop
  dual : ∀ x, lat x ↔ ∀ w, lat w → ∃ m : ℤ, B x w = (m : ℝ)
  even : ∀ x, lat x → ∃ n : ℤ, B x x = 2 * (n : ℝ)
  a : E
  b : E
  c : E
  aa : B a a = 2
  bb : B b b = 2
  cc : B c c = 2
  ab : B a b = -1
  ac : B a c = 0
  bc : B b c = 0

variable (F : Frame E) (Y : E)

def commutes : Prop :=
  F.B Y F.a = 0 ∧ F.B Y F.b = 0 ∧ F.B Y F.c = 0

noncomputable def level : ℝ := 2 * F.B Y Y

noncomputable def bridge : E :=
  -(Y + (1/3 : ℝ) • F.a + (2/3 : ℝ) • F.b + (1/2 : ℝ) • F.c)

def standard : Prop :=
  ∀ w, F.lat w → ∃ m : ℤ, F.B Y w + (F.B F.a w + 2 * F.B F.b w)/3 +
    F.B F.c w/2 = (m : ℝ)

theorem bridge_pair (z : E) : F.B (bridge F Y) z =
    -(F.B Y z + (F.B F.a z + 2 * F.B F.b z)/3 + F.B F.c z/2) := by
  simp only [bridge, map_neg, map_add, map_smul, LinearMap.neg_apply,
    LinearMap.add_apply, LinearMap.smul_apply, smul_eq_mul]
  ring

theorem membership : F.lat (bridge F Y) ↔ standard F Y := by
  rw [F.dual]
  constructor
  · intro h z hz
    obtain ⟨n, hn⟩ := h z hz
    exact ⟨-n, by rw [bridge_pair] at hn; push_cast; linarith⟩
  · intro h z hz
    obtain ⟨n, hn⟩ := h z hz
    exact ⟨-n, by rw [bridge_pair, hn]; push_cast; rfl⟩

theorem simple (h : commutes F Y) :
    F.B (bridge F Y) F.a = 0 ∧ F.B (bridge F Y) F.b = -1 ∧
    F.B (bridge F Y) F.c = -1 := by
  obtain ⟨ha,hb,hc⟩ := h
  rw [bridge_pair, bridge_pair, bridge_pair, F.symm F.b F.a,
    F.symm F.c F.b, F.symm F.c F.a]
  norm_num [ha,hb,hc,F.aa,F.bb,F.cc,F.ab,F.ac,F.bc]

theorem square (h : commutes F Y) :
    F.B (bridge F Y) (bridge F Y) = level F Y / 2 + 7/6 := by
  obtain ⟨ha,hb,hc⟩ := h
  have hs := simple F Y ⟨ha,hb,hc⟩
  have hy : F.B (bridge F Y) Y = - F.B Y Y := by
    rw [bridge_pair, F.symm F.a Y, F.symm F.b Y, F.symm F.c Y, ha,hb,hc]
    ring
  rw [bridge_pair, F.symm Y (bridge F Y), F.symm F.a (bridge F Y),
    F.symm F.b (bridge F Y), F.symm F.c (bridge F Y),
    hs.1, hs.2.1, hs.2.2, hy]
  unfold level
  ring

theorem levels (h : commutes F Y) (q : standard F Y) :
    ∃ n : ℤ, level F Y = 4*(n : ℝ) - 7/3 := by
  obtain ⟨n, hn⟩ := F.even _ ((membership F Y).mpr q)
  exact ⟨n, by linarith [square F Y h]⟩

theorem gap (h : commutes F Y) (q : standard F Y) (hn : 0 ≤ level F Y) :
    level F Y = 5/3 ∨ 17/3 ≤ level F Y := by
  obtain ⟨n, hk⟩ := levels F Y h q
  have hp : (0:ℝ) < (n:ℝ) := by linarith
  have hi : (0:ℤ) < n := by exact_mod_cast hp
  by_cases z : n = 1
  · left
    rw [hk,z]
    norm_num
  · have hl : (2:ℤ) ≤ n := by omega
    have hr : (2:ℝ) ≤ (n:ℝ) := by exact_mod_cast hl
    right
    linarith

def root (v : E) : Prop := F.lat v ∧ F.B v v = 2

theorem canonical (h : commutes F Y) :
    root F (bridge F Y) ↔ standard F Y ∧ level F Y = 5/3 := by
  rw [root, membership, square F Y h]
  constructor
  · rintro ⟨q,hq⟩
    exact ⟨q, by linarith⟩
  · rintro ⟨q,hq⟩
    exact ⟨q, by linarith⟩

theorem surviving (v : E) (ha : F.B F.a v = 0) (hb : F.B F.b v = 0)
    (hc : F.B F.c v = 0) : F.B (bridge F Y) v = 0 ↔ F.B Y v = 0 := by
  rw [bridge_pair, ha,hb,hc]
  constructor <;> intro h <;> linarith

#print axioms bridge_pair
#print axioms membership
#print axioms simple
#print axioms square
#print axioms levels
#print axioms gap
#print axioms canonical
#print axioms surviving

end GaugeLattice
