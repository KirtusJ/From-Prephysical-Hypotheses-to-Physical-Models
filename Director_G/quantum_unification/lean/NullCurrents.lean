import Mathlib.Algebra.Ring.Hom.Basic
import Mathlib.Algebra.Ring.Defs
import Mathlib.Tactic.Ring

/- Differential algebra version of the quartic average. D and E act
on left and right arguments. For periodic profiles J,K are periodic
primitives after subtracting the two scalar means m,n. -/
namespace NullCurrents

variable {R : Type*} [CommRing R]
def w (x y a b : R) := x*b-y*a

theorem nullForm (x y u v a b c d : R) :
    w (x+u) (y+v) (a-c) (b-d)^2 - w (x+u) (y+v) (a+c) (b+d)^2 =
    -4 * (w (x+u) (y+v) a b * w (x+u) (y+v) c d) := by
  unfold w
  ring

theorem charge (D E : R →+ R)
    (hd : ∀ r s, D (r*s) = D r*s + r*D s)
    (he : ∀ r s, E (r*s) = E r*s + r*E s)
    (x y u v : R) (hx : E x = 0) (hy : E y = 0) (hu : D u = 0) (hv : D v = 0) :
    w (x+u) (y+v) (D x+E u) (D y+E v) =
    w x y (D x) (D y) + w u v (E u) (E v) - (D (w x y u v) - E (w x y u v)) := by
  simp only [w,map_sub,hd,he,hx,hy,hu,hv]
  ring

set_option maxHeartbeats 2000000 in
theorem primitive (D E : R →+ R)
    (hd : ∀ r s, D (r*s) = D r*s + r*D s)
    (he : ∀ r s, E (r*s) = E r*s + r*E s)
    (x y u v J K m n : R)
    (hx : E x = 0) (hy : E y = 0) (hu : D u = 0) (hv : D v = 0)
    (hxx : E (D x) = 0) (hyy : E (D y) = 0)
    (huu : D (E u) = 0) (hvv : D (E v) = 0)
    (hm : E m = 0)
    (hj : D J = w x y (D x) (D y) - m) (hk : E K = w u v (E u) (E v) - n) :
    w (x+u) (y+v) (D x-E u) (D y-E v)^2 -
      w (x+u) (y+v) (D x+E u) (D y+E v)^2 + 6*m*n =
    -2 * (3 * D (J * w u v (E u) (E v))
        - 2 * D (w x y u v * w u v (E u) (E v))
        + 3 * E (m*K) + 2 * E (w x y u v * w x y (D x) (D y))
        - E (w x y u v * w (D x) (D y) u v)) := by
  rw [nullForm]
  simp only [w,map_sub,hd,he,hx,hy,hu,hv,hxx,hyy,huu,hvv,hm,hj,hk]
  ring

-- T annihilates both partial derivatives, as the full period integral does.
theorem integrate (D E : R →+ R) {G : Type*} [AddCommGroup G] (T : R →+ G)
    (hd : ∀ r, T (D r) = 0) (he : ∀ r, T (E r) = 0)
    (f g a b c d e : R)
    (h : f+g = -2 * (3 * D a - 2 * D b + 3 * E c + 2 * E d - E e)) :
    T f = -T g := by
  have hv := congrArg T h
  have three (x : R) : 3*x = x+x+x := by ring
  simp only [neg_mul,three,two_mul,map_add,map_sub,map_neg,hd,he,
    add_zero,sub_zero,neg_zero] at hv
  exact eq_neg_of_add_eq_zero_left hv

theorem average (D E : R →+ R) {G : Type*} [AddCommGroup G] (T : R →+ G)
    (h1 : ∀ r, T (D r) = 0) (h2 : ∀ r, T (E r) = 0)
    (hd : ∀ r s, D (r*s) = D r*s + r*D s)
    (he : ∀ r s, E (r*s) = E r*s + r*E s)
    (x y u v J K m n : R)
    (hx : E x = 0) (hy : E y = 0) (hu : D u = 0) (hv : D v = 0)
    (hxx : E (D x) = 0) (hyy : E (D y) = 0)
    (huu : D (E u) = 0) (hvv : D (E v) = 0)
    (hm : E m = 0)
    (hj : D J = w x y (D x) (D y) - m) (hk : E K = w u v (E u) (E v) - n) :
    T (w (x+u) (y+v) (D x-E u) (D y-E v)^2 -
      w (x+u) (y+v) (D x+E u) (D y+E v)^2) = -T (6*m*n) :=
  integrate D E T h1 h2 _ _ _ _ _ _ _
    (primitive D E hd he x y u v J K m n hx hy hu hv hxx hyy huu hvv hm hj hk)

#print axioms nullForm
#print axioms charge
#print axioms primitive
#print axioms integrate
#print axioms average
end NullCurrents
