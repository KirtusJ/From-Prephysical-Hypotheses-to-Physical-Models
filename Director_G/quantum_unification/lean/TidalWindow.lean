import GaussMove

/- Real arithmetic behind the spherical gate.  The support proof and
   integration by parts are analytic and are given in the text. -/
namespace TidalWindow
set_option maxHeartbeats 900000

def fits (a b R c C T : ℝ) :=
  ∃ u v w lo hi : ℝ,
    0 < u ∧ u < a ∧ b < v ∧ v < R ∧ c < w ∧ w < C ∧
    v < lo ∧ lo < hi ∧ hi < T-v ∧
    -u < T-w ∧ -u < lo ∧ w < T+u ∧ hi < T+u

theorem timing {a b R c C T : ℝ} (pa : 0 < a) (ab : a < b) (bw : b < R)
    (cw : c < C) :
    fits a b R c C T ↔ 2*b < T ∧ c-a < T := by
  constructor
  · rintro ⟨u,v,w,lo,hi,_,ua,bv,_,cw',_,vl,lh,ht,uw,_⟩
    exact ⟨by linarith,by linarith⟩
  · rintro ⟨h1,h2⟩
    let e := min a (min (R-b) (min (C-c) (min (T-2*b) (T-(c-a)))))
    have he : 0 < e := by
      unfold e
      simp only [lt_min_iff]
      exact ⟨pa,sub_pos.mpr bw,sub_pos.mpr cw,sub_pos.mpr h1, sub_pos.mpr h2⟩
    have hi : e ≤ a ∧ e ≤ R-b ∧ e ≤ C-c ∧ e ≤ T-2*b ∧ e ≤ T-(c-a) := by
      have hle : e ≤ e := le_rfl
      unfold e at hle ⊢
      simpa only [le_min_iff] using hle
    obtain ⟨ea,eb,ec,et,ed⟩ := hi
    refine ⟨a-e/8,b+e/8,c+e/8,T/2-e/8,T/2+e/8,?_⟩
    repeat' apply And.intro
    all_goals linarith

theorem tail (t r : ℝ) :
    (t-r)^8-(t+r)^8 =
    -16*r*(t^7+7*t^5*r^2+7*t^3*r^4+t*r^6) := by ring

/- Radial chain rule at u=x²+y²+z².  m,n are the second and third
   derivatives in u, d is the fourth.  Slots represent ∂z⁴,
   ∂z²Δ, Δ². -/
theorem harmonic (u z m n d : ℝ) :
    (35*(12*m+48*z^2*n+16*z^4*d)-
      30*(20*m+(8*u+56*z^2)*n+16*u*z^2*d)+
       3*(60*m+80*u*n+16*u^2*d))/8
       = 2*(35*z^4-30*z^2*u+3*u^2)*d := by ring

theorem angular (x : ℝ) :
    (35*x^4-30*x^2+3)*(1-x^2)^2 =
    35*x^8-100*x^6+98*x^4-36*x^2+3 := by ring

theorem monopole : (1:ℝ)-2/3+1/5=8/15 := by norm_num
theorem hexadecapole :
    ((35:ℝ)/9-100/7+98/5-36/3+3)/8=8/315 := by norm_num

#print axioms timing
#print axioms tail
#print axioms harmonic
#print axioms angular
#print axioms monopole
#print axioms hexadecapole
end TidalWindow
