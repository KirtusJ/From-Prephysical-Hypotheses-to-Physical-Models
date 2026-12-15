import Mathlib.Data.Real.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring

namespace DriveShift

/- Only forward intertwiners are assumed at the outset. Surjectivity
of shifts on their whole space is the input from semiboundedness. -/

variable {H V B : Type*}

structure Dynamics (H V B : Type*) where
  a : ℝ → B → H → H
  b : ℝ → B → V → V
  free : ℝ → H → H
  coupled : ℝ → V → V
  cancelF : ∀ t x, free (-t) (free t x) = x
  cancelC : ∀ t y, coupled (-t) (coupled t y) = y
  forward : ∀ t s A x, free (-s) (a t A x) = a (t+s) A (free (-s) x)
  backward : ∀ t s A y, b t A (coupled s y) = coupled s (b (t+s) A y)

variable (d : Dynamics H V B)

def Positive (Z : H → V) :=
  ∀ (t : ℝ), 0<t → ∀ A x, d.b t A (Z x) = Z (d.a t A x)

def shift (s : ℝ) (Z : H → V) (x : H) :=
  d.coupled s (Z (d.free (-s) x))

theorem forward_closed (s : ℝ) (hs : 0≤s) (Z : H → V) (hz : Positive d Z) :
    Positive d (shift d s Z) := by
  intro t ht A x
  unfold shift
  rw [d.backward,d.forward,hz (t+s) (by linarith)]

theorem shift_cancel (s : ℝ) (Z : H → V) :
    shift d (-s) (shift d s Z) = Z := by
  funext x
  simp only [shift,neg_neg,d.cancelF,d.cancelC]

theorem backward_closed
    (onto : ∀ s, 0≤s → ∀ Z, Positive d Z → ∃ Y, Positive d Y ∧ shift d s Y = Z)
    (s : ℝ) (Z : H → V) (hz : Positive d Z) : Positive d (shift d s Z) := by
  rcases le_total 0 s with h | h
  · exact forward_closed d s h Z hz
  · obtain ⟨Y,hY,e⟩ := onto (-s) (neg_nonneg.mpr h) Z hz
    have k := shift_cancel d (-s) Y
    rw [neg_neg,e] at k
    rw [k]
    exact hY

theorem all_times (Z : H → V) (h : ∀ s, Positive d (shift d s Z))
    (u : ℝ) (A : B) (x : H) : d.b u A (Z x) = Z (d.a u A x) := by
  let s := u-1
  have e := h s 1 (by norm_num) A (d.free s x)
  unfold shift at e
  rw [d.backward,d.forward,d.cancelF,show 1+s=u by unfold s;ring] at e
  have w := congrArg (d.coupled (-s)) e
  simpa only [d.cancelC] using w

theorem restricted (Z : H → V) (h : Positive d Z)
    (v : V) (hv : ∃ x, Z x=v) (t : ℝ) (ht : 0<t) (A : B) :
    ∃ y, Z y=d.b t A v := by
  obtain ⟨x,rfl⟩ := hv
  exact ⟨_,(h t ht A x).symm⟩

#print axioms forward_closed
#print axioms shift_cancel
#print axioms backward_closed
#print axioms all_times
#print axioms restricted
end DriveShift
