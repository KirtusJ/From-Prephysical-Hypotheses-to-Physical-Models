import FluxTensor
namespace GravityFlux
open FluxTensor
set_option maxHeartbeats 1400000

theorem charge {x y z w r s t u : ℝ} (hr : 0 ≤ r) (hs : 0 ≤ s)
    (ht : 0 ≤ t) (hu : 0 ≤ u)
    (h : x^2+y^2 ≤ r*s) (k : z^2+w^2 ≤ t*u) :
    x*z+y*w ≤ r*t/4+s*u := by
  have m := mul_le_mul h k (by positivity) (mul_nonneg hr hs)
  have c : (x*z+y*w)^2 ≤ (r*t/4+s*u)^2 := by
    linarith only [m,sq_nonneg (x*w-y*z),sq_nonneg (r*t/4-s*u)]
  have d : 0 ≤ r*t/4+s*u := by positivity
  nlinarith only [d,c]

theorem lower_core {p q : T} (hp : cone p) (hq : cone q) :
    -2*(a p+a q)-2*d p*d q ≤ C p q := by
  obtain ⟨_,dp,rp,ap,bp,yp,zp⟩ := flux hp
  obtain ⟨_,dq,rq,aq,bq,yq,zq⟩ := flux hq
  have h1 := charge ap dp bq dq yp zq
  have h2 := charge aq dq bp dp yq zp
  have h3 := mul_self_le_mul_self dp rp
  have h4 := mul_self_le_mul_self dq rq
  have h5 := (columns hp).2
  have h6 := (columns hq).2
  unfold A B at h1 h2
  have mix :
      -(2*(a p+a q)) ≤
      p.u*q.u+p.v*q.v+2*p.w*q.w-(p.u+p.v)*(q.u+q.v)/2+
      ((p.u+p.v)*d q+(q.u+q.v)*d p)/2 := by
    linarith only [h3,h4,h5,h6,sq_nonneg (p.u-p.v+q.u-q.v),
      sq_nonneg (p.w+q.w),sq_nonneg (p.u+p.v+d q),sq_nonneg (q.u+q.v+d p)]
  unfold C tr
  unfold d a at h1 h2 mix ⊢
  linarith only [h1,h2,mix]

theorem local_bound {p q : T} (hp : cone p) (hq : cone q) :
    -(4*(a p+a q)) ≤ C p q ∧ C p q ≤ 4*(a p+a q) := by
  have ep := (columns hp).1
  have eq := (columns hq).1
  constructor
  · rcases le_total 1 (a p+a q) with h|h
    · linarith [minus_bound p q]
    obtain ⟨ap,dp,rp,_⟩ := flux hp
    obtain ⟨aq,dq,rq,_⟩ := flux hq
    have v := mul_le_mul rp rq dq (by positivity)
    have w := mul_le_mul_of_nonneg_left h (show 0 ≤ a p+a q by positivity)
    linarith only [lower_core hp hq,v,w,sq_nonneg (a p-a q)]
  · unfold a
    linarith only [ep,eq,plus_bound p q,sq_nonneg (2-p.z-q.z)]

def trial (s t : ℝ) : T := ⟨0,0,s,t,-t,0,0,0,1⟩

theorem trial_cone {s t : ℝ} (r : t^2=1-s^2) : cone (trial s t) := by
  intro x y z h
  simp only [trial,zero_mul,sub_zero,zero_sub,one_mul,neg_mul]
  have k : s^2 ≤ 1 := by linarith [sq_nonneg t]
  have l : z^2 ≤ 1 := by linarith [sq_nonneg x,sq_nonneg y]
  constructor
  · linarith [sq_nonneg (s-z)]
  · have e := mul_le_mul_of_nonneg_left h (sq_nonneg t)
    linarith only [e,r,congrArg (fun v => v*z^2) r]

theorem sharp {s t : ℝ} (r : t^2=1-s^2) :
    C (trial s t) (trial s t) = 2*(1+s)*(a (trial s t)+a (trial s t)) := by
  simp only [C,tr,trial,a]
  linarith only [r]

#print axioms charge
#print axioms lower_core
#print axioms local_bound
#print axioms trial_cone
#print axioms sharp
end GravityFlux
