import Cross

namespace Tagged
open Filter
noncomputable section
set_option maxHeartbeats 650000

variable {A Ω : Type} [AddCommMonoid A]
/-- Syntax evaluated in parallel in the raw additive system, ordinary counts,
    and two real signed counts. No inverse or cyclic relation is imposed on A. -/
inductive Read (T S : A →+ A) (e : A) : A → ℝ → ℝ → ℝ → Prop
  | blank : Read T S e 0 0 0 0
  | atom : Read T S e e 1 1 0
  | t {u n x y} : Read T S e u n x y → Read T S e (T u) n (-x) (-y)
  | s {u n x y} : Read T S e u n x y → Read T S e (S u) n (-y) x
  | pool {u v n x y m z w} :
      Read T S e u n x y → Read T S e v m z w → Read T S e (u+v) (n+m) (x+z) (y+w)

variable {f : Filter Ω} {T S : A →+ A} {e : A} {p : ℝ} {h : Ω → A → ℝ}
def products (f : Filter Ω) (S : A →+ A) (e : A) (h : Ω → A → ℝ)
    (u : A) (x y : ℝ) (v : A) (z w : ℝ) :=
  ∀ᶠ o in f, cross (h o) u v = cross (h o) e e * (x*z+y*w) ∧
    cross (h o) u (S v) = cross (h o) e e * (y*z-x*w)

variable (P : Tests f T S e p h)
include P
theorem extend_left {v z w} (seed : products f S e h e 1 0 v z w)
    {u n x y} (a : Read T S e u n x y) : products f S e h u x y v z w := by
  unfold products at *
  induction a with
  | blank =>
    filter_upwards [P.empty] with o h0
    simp [cross,h0]
  | atom => exact seed
  | @t u n x y a ih =>
    filter_upwards [ih,signL P u v,signL P u (S v)] with o b hl hr
    rw [hl,hr,b.1,b.2]
    constructor <;> ring
  | @s u n x y a ih =>
    filter_upwards [ih,skew P u v,preserve P u v] with o b hl hr
    rw [hl,hr,b.1,b.2]
    constructor <;> ring
  | @pool u t n x y m a b ru rt iu it =>
    filter_upwards [iu,it,addL P u t v,addL P u t (S v)] with o U V hl hr
    rw [hl,hr,U.1,U.2,V.1,V.2]
    constructor <;> ring

theorem inner_pair {u v n x y m z w}
    (a : Read T S e u n x y) (b : Read T S e v m z w) :
    products f S e h u x y v z w := by
  have seed : products f S e h e 1 0 e 1 0 := by
    unfold products
    filter_upwards [orthogonal P e] with o h0
    simp [h0]
  apply extend_left P _ a
  have ih := extend_left P seed b
  unfold products at *
  filter_upwards [ih,skew P v e] with o B H
  rw [swap _ e v, swap _ e (S v), H,B.1,B.2]
  constructor <;> ring

def interference (g : A → ℝ) (e : A) := cross g e e / 2

theorem mixed_weight {u n x y} (a : Read T S e u n x y) :
    ∀ᶠ o in f, h o u = (p-interference (h o) e)*n + interference (h o) e * (x^2+y^2) := by
  induction a with
  | blank =>
    filter_upwards [P.empty] with o h0
    simp [h0]
  | atom =>
    filter_upwards [P.base] with o h0
    rw [h0]
    ring
  | @t u n x y a ih =>
    filter_upwards [ih,P.t u] with o g h0
    rw [h0,g]
    ring
  | @s u n x y a ih =>
    filter_upwards [ih,P.s u] with o g h0
    rw [h0,g]
    ring
  | @pool u v n x y m z w a b ix iy =>
    have j := inner_pair P a b
    unfold products at j
    filter_upwards [ix,iy,j] with o U V h0
    have L := h0.1
    unfold interference at *
    have L' : h o (u+v) = h o u + h o v + cross (h o) u v := by unfold cross; ring
    rw [L',L,U,V]
    ring

theorem dark_weight {u n x y} (a : Read T S e u n x y) :
    ∀ᶠ o in f, h o (u+T u) = 2 * (p-interference (h o) e)*n := by
  filter_upwards [mixed_weight P (Read.pool a (Read.t a))] with o H
  rw [H]
  ring

theorem count_nonneg :
    ∀ᶠ o in f, 0 ≤ p-interference (h o) e := by
  filter_upwards [dark_weight P Read.atom, P.nonneg (e+T e)] with o h0 h1
  linarith

#print axioms inner_pair
#print axioms mixed_weight
#print axioms dark_weight
#print axioms count_nonneg
end
end Tagged
