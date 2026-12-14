import Mathlib.Data.Complex.Basic
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp

namespace PairPlane

variable {K : Type*} [Field K]
def m (a b v w : K) := a*v+b*w

theorem det (a b v w : K) :
    (a+b) * m a b (v^2) (w^2) - (m a b v w)^2 = a*b*(v-w)^2 := by
  unfold m
  ring

theorem virtual (a b v w z s : K) (ha : a ≠ 0) (hb : b ≠ 0) (hd : v ≠ w) :
    let r := m a b z s
    let u := m a b (v*z) (w*s)
    let h := m a b v w
    let f := m a b (v^2) (w^2)
    (f*r^2 - 2*h*r*u + (a+b)*u^2) / ((a+b)*f-h^2) = m a b (z^2) (s^2) := by
  dsimp only
  rw [det]
  apply (div_eq_iff (mul_ne_zero (mul_ne_zero ha hb) (pow_ne_zero _ (sub_ne_zero.mpr hd)))).mpr
  unfold m
  ring

theorem differentials (a b z s x y : K) (ha : a ≠ 0) (hb : b ≠ 0)
    (hd : z ≠ s) (h : m a b x y = 0) (f : m a b (z*x) (s*y) = 0) :
    x = 0 ∧ y = 0 := by
  have t : (a*(z-s))*x=0 := by
    calc
      _ = m a b (z*x) (s*y) - s*m a b x y := by unfold m; ring
      _ = 0 := by rw [f,h,mul_zero,sub_zero]
  have hx := (mul_eq_zero.mp t).resolve_left (mul_ne_zero ha (sub_ne_zero.mpr hd))
  unfold m at h
  rw [hx,mul_zero,zero_add] at h
  exact ⟨hx,(mul_eq_zero.mp h).resolve_left hb⟩

theorem total_zero (a b z s : K) (ha : a ≠ 0) (hd : z ≠ s)
    (cancel : a+b=0) : m a b z s ≠ 0 := by
  rw [m,eq_neg_of_add_eq_zero_right cancel,neg_mul,← sub_eq_add_neg,← mul_sub]
  exact mul_ne_zero ha (sub_ne_zero.mpr hd)

theorem degrees (k r : ℕ) (hk : 1 ≤ k) (hr : r = 2*k) :
    (r-1)+(r-2) < 2*r-2 ∧ 1+2*(2*r-2)=8*k-3 := by omega

#print axioms det
#print axioms virtual
#print axioms differentials
#print axioms total_zero
#print axioms degrees
end PairPlane
