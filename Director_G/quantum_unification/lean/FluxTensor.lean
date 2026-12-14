import GaussMove

/- Local stress comparison, signature -+++. Both energy densities
   normalized to one. Flux direction is the third coordinate. -/
namespace FluxTensor
set_option maxHeartbeats 1400000
structure T where
  x : ℝ
  y : ℝ
  z : ℝ
  u : ℝ
  v : ℝ
  w : ℝ
  h : ℝ
  i : ℝ
  k : ℝ

def cone (p : T) : Prop :=
  ∀ x y z : ℝ, x^2+y^2+z^2 ≤ 1 →
    0 ≤ 1-p.x*x-p.y*y-p.z*z ∧
    (p.x-p.u*x-p.w*y-p.h*z)^2+
    (p.y-p.w*x-p.v*y-p.i*z)^2+
    (p.z-p.h*x-p.i*y-p.k*z)^2 ≤ (1-p.x*x-p.y*y-p.z*z)^2
def size (p : T) := 1+2*(p.x^2+p.y^2+p.z^2)+p.u^2+p.v^2+p.k^2+
    2*(p.w^2+p.h^2+p.i^2)
def tr (p : T) := -1+p.u+p.v+p.k
noncomputable def C (p q : T) :=
  1-2*(p.x*q.x+p.y*q.y+p.z*q.z)+p.u*q.u+p.v*q.v+p.k*q.k+
    2*(p.w*q.w+p.h*q.h+p.i*q.i)-tr p*tr q/2
def a (p : T) := 1-p.z
def d (p : T) := 1-p.k
def A (p : T) := 2*a p-d p
def B (p : T) := 4-2*a p-d p

theorem columns {p : T} (c : cone p) :
    size p ≤ 4 ∧ p.u^2+p.v^2+2*p.w^2 ≤ 2*(2*a p-(a p)^2) := by
  have x := (c 1 0 0 (by norm_num)).2
  have y := (c 0 1 0 (by norm_num)).2
  have z := (c 0 0 1 (by norm_num)).2
  have X := (c (-1) 0 0 (by norm_num)).2
  have Y := (c 0 (-1) 0 (by norm_num)).2
  have Z := (c 0 0 (-1) (by norm_num)).2
  constructor
  · unfold size
    linarith
  · unfold a
    linarith only [x,X,y,Y,sq_nonneg p.h,sq_nonneg p.i,sq_nonneg p.x,sq_nonneg p.y]

theorem flux {p : T} (c : cone p) :
    0 ≤ a p ∧ 0 ≤ d p ∧ d p ≤ 2*a p ∧ 0 ≤ A p ∧ 0 ≤ B p ∧
    (p.x-p.h)^2+(p.y-p.i)^2 ≤ A p*d p ∧
    (p.x+p.h)^2+(p.y+p.i)^2 ≤ B p*d p := by
  obtain ⟨z,hz⟩ := c 0 0 1 (by norm_num)
  obtain ⟨Z,hZ⟩ := c 0 0 (-1) (by norm_num)
  have s : (p.z-p.k)^2 ≤ (1-p.z)^2 := by
    linarith only [hz,sq_nonneg (p.x-p.h),sq_nonneg (p.y-p.i)]
  have t : (p.z+p.k)^2 ≤ (1+p.z)^2 := by
    linarith only [hZ,sq_nonneg (p.x+p.h),sq_nonneg (p.y+p.i)]
  have k1 : p.z-p.k ≤ 1-p.z := by nlinarith only [s,z]
  have k2 : -(p.z-p.k) ≤ 1-p.z := by nlinarith only [s,z]
  have k3 : -(p.z+p.k) ≤ 1+p.z := by nlinarith only [t,Z]
  unfold A B d a
  refine ⟨by linarith,by linarith,by linarith,by linarith,by linarith,?_,?_⟩
  · linarith only [hz]
  · linarith only [hZ]

theorem plus_bound (p q : T) :
    2*C p q + 2*(p.z+q.z)^2 ≤ size p + size q := by
  unfold size C tr
  linarith only [sq_nonneg ((-1+p.u+p.v+p.k)/2), sq_nonneg (p.x+q.x),sq_nonneg (p.y+q.y),
    sq_nonneg (p.u-(-1+p.u+p.v+p.k)/2-q.u),sq_nonneg (p.v-(-1+p.u+p.v+p.k)/2-q.v),sq_nonneg (p.k-(-1+p.u+p.v+p.k)/2-q.k),
    sq_nonneg (p.w-q.w),sq_nonneg (p.h-q.h),sq_nonneg (p.i-q.i)]

theorem minus_bound (p q : T) :
    -2*C p q ≤ size p + size q := by
  unfold size C
  unfold tr
  linarith only [sq_nonneg (2+(-1+p.u+p.v+p.k)/2),sq_nonneg (p.x-q.x),sq_nonneg (p.y-q.y),sq_nonneg (p.z-q.z),
    sq_nonneg (p.u-(-1+p.u+p.v+p.k)/2+q.u),
    sq_nonneg (p.v-(-1+p.u+p.v+p.k)/2+q.v),
    sq_nonneg (p.k-(-1+p.u+p.v+p.k)/2+q.k),
    sq_nonneg (p.w+q.w),sq_nonneg (p.h+q.h),sq_nonneg (p.i+q.i)]

#print axioms columns
#print axioms flux
#print axioms plus_bound
#print axioms minus_bound
end FluxTensor
