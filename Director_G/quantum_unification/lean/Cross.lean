import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Group.Hom.Defs
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Order.Filter.Finite
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity

/- A finite comparison proof written with "eventually". A possible index is
   a finite set of requested comparisons, ordered by inclusion. An unknown H
   may vary with that finite set. No limiting value of H is assumed. -/
namespace Tagged
open Filter
noncomputable section
set_option maxHeartbeats 500000
variable {A Ω : Type} [AddCommMonoid A]

/-- A single measured slot in the original experiment. T,S add one mark.
    P is this slot's reading. Each fresh bank of comparisons has its own h. -/
structure Tests (f : Filter Ω) (T S : A →+ A) (e : A) (p : ℝ)
    (h : Ω → A → ℝ) : Prop where
  empty : ∀ᶠ o in f, h o 0 = 0
  base : ∀ᶠ o in f, h o e = p
  nonneg : ∀ u, ∀ᶠ o in f, 0 ≤ h o u
  t : ∀ u, ∀ᶠ o in f, h o (T u) = h o u
  s : ∀ u, ∀ᶠ o in f, h o (S u) = h o u
  mix : ∀ u v, ∀ᶠ o in f, h o (u+v) + h o (u+T v) = 2*h o u + 2*h o v
  idle : ∀ u, ∀ᶠ o in f, h o (u+S u) = 2*h o u

def cross (g : A → ℝ) (u v : A) := g (u+v) - g u - g v
def third (g : A → ℝ) (u v w : A) :=
  cross g (u+v) w - cross g u w - cross g v w

theorem swap (g : A → ℝ) (u v : A) : cross g u v = cross g v u := by
  unfold cross; rw [add_comm u v]; ring

theorem thirdCyclic (g : A → ℝ) (u v w : A) : third g u v w = third g v w u := by
  unfold third cross
  rw [add_comm v u,add_assoc u v w,add_comm (v+w) u,add_comm w u]
  ring

variable {f : Filter Ω} {T S : A →+ A} {e : A} {p : ℝ} {h : Ω → A → ℝ}
variable (P : Tests f T S e p h)
include P

theorem signR (u v : A) : ∀ᶠ o in f, cross (h o) u (T v) = -cross (h o) u v := by
  filter_upwards [P.mix u v, P.t v] with o h1 h2
  unfold cross
  linarith

theorem signL (u v : A) : ∀ᶠ o in f, cross (h o) (T u) v = -cross (h o) u v := by
  filter_upwards [signR P v u] with o h1
  rwa [swap _ (T u) v,swap _ u v]

theorem thirdSign (u v w : A) : ∀ᶠ o in f, third (h o) u v (T w) = -third (h o) u v w := by
  filter_upwards [signR P (u+v) w,signR P u w,signR P v w] with o h1 h2 h3
  unfold third
  linarith

theorem no_third (u v w : A) : ∀ᶠ o in f, third (h o) u v w = 0 := by
  filter_upwards [thirdSign P u v w, thirdSign P v (T w) u, thirdSign P (T w) (T u) v,
    P.t (u+v+w), P.t (u+v), P.t (u+w), P.t (v+w), P.t u, P.t v, P.t w]
      with o H1 H2 H3 h1 h2 h3 h4 h5 h6 h7
  have all : third (h o) (T u) (T v) (T w) = third (h o) u v w := by
    unfold third cross
    simp only [← map_add,h1,h2,h3,h4,h5,h6,h7]
  linarith only [all,H1,H2,H3,thirdCyclic (h o) u v (T w),thirdCyclic (h o) v (T w) (T u),
                 thirdCyclic (h o) (T w) (T u) (T v)]

theorem addL (u v w : A) :
    ∀ᶠ o in f, cross (h o) (u+v) w = cross (h o) u w + cross (h o) v w := by
  filter_upwards [no_third P u v w] with o H
  unfold third at H
  linarith

theorem addR (u v w : A) :
    ∀ᶠ o in f, cross (h o) w (u+v) = cross (h o) w u + cross (h o) w v := by
  filter_upwards [addL P u v w] with o H
  rwa [swap _ w (u+v), swap _ w u, swap _ w v]

theorem orthogonal (u : A) : ∀ᶠ o in f, cross (h o) u (S u) = 0 := by
  filter_upwards [P.s u,P.idle u] with o h1 h2
  unfold cross
  linarith

theorem preserve (u v : A) : ∀ᶠ o in f, cross (h o) (S u) (S v) = cross (h o) u v := by
  filter_upwards [P.s u,P.s v,P.s (u+v)] with o h1 h2 h3
  unfold cross
  rw [← map_add, h1,h2,h3]

theorem skew (u v : A) : ∀ᶠ o in f, cross (h o) (S u) v = -cross (h o) u (S v) := by
  filter_upwards [orthogonal P (u+v),orthogonal P u,orthogonal P v,
    addL P u v (S u+S v),addR P (S u) (S v) u,addR P (S u) (S v) v] with o h1 h2 h3 h4 h5 h6
  rw [map_add] at h1
  rw [swap _ (S u) v]
  linarith

theorem square_negative (u v : A) :
    ∀ᶠ o in f, cross (h o) (S (S u)) v = -cross (h o) u v := by
  filter_upwards [skew P (S u) v,preserve P u v] with o h1 h2
  rw [h1,h2]

#print axioms no_third
#print axioms addL
#print axioms skew
#print axioms square_negative
end
end Tagged
