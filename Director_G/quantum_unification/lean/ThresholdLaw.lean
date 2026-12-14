import GaussMove

/- Cumulative algebra in the translated coordinates u=A-1/2, v=B-1/2.
   The identities concern polynomials. The Haar integrals and the protocol
   interpreting them are given separately in the text. -/
namespace ThresholdLaw

def mass (s : ℝ) := max s 0 + 2*(max s 0)^2

noncomputable def F (u v : ℝ) : ℝ :=
  if u < 0 then 0 else
  if v < 0 then mass (u+v) else
  if v ≤ u then u + 2*(u+v)^2 - 4*v^2 else u + 4*u^2

theorem exchange (u v : ℝ) : F u v + F v u = mass (u+v) := by
  by_cases hu : u < 0
  · by_cases hv : v < 0
    · simp [F,hu,hv,mass,max_eq_right (show u + v ≤ 0 by linarith)]
    · simp [F,hu,hv,add_comm v u]
  by_cases hv : v < 0
  · simp [F,hu,hv]
  have hp : 0 ≤ u+v := by linarith
  simp only [F,hu,hv,if_false,mass,max_eq_left hp]
  split_ifs
  · have he : u=v := by linarith
    rw [he]
    ring
  · ring
  · ring
  · linarith

theorem triangle {r : ℝ} (h : 0 ≤ r) :
    (r/(2*(1+r)))*(r/3+2*r^2/6)/2=r^2/12 := by
  rw [div_mul_eq_mul_div,div_eq_iff (by norm_num : (2:ℝ) ≠ 0),div_eq_iff (by positivity)]
  ring

theorem low (u v : ℝ) :
    6*(u+v+2*(u+v)^2)+2*((u+1/2)*(1+4*(u+v))+(v-1/2)*(1+4*(u+v)))
    = 8*(u+v)+20*(u+v)^2 := by ring

theorem middle (u v : ℝ) :
    6*(u+2*(u+v)^2-4*v^2)+2*((u+1/2)*(1+4*(u+v))+(v-1/2)*(4*(u+v)-8*v))
    = 1+8*u+8*v+20*(u+v)^2-40*v^2 := by ring

theorem high (u : ℝ) :
    6*(u+4*u^2)+2*(u+1/2)*(1+8*u)
    = 1+16*u+40*u^2 := by ring

theorem radial (s a b f fa fb : ℝ) :
    3*s^2*(6*f+2*(s*a*fa+(s*b)*fb))
    = 6*(3*s^2*f+s^3*(a*fa+b*fb)) := by ring

theorem adjust {p lam : ℝ} (h : 0 < p) (h' : 1-p ≤ lam) (h'' : lam ≤ 1) :
    0 ≤ (1-lam)/p ∧ (1-lam)/p ≤ 1 ∧ p*((1-lam)/p)+lam = 1 := by
  exact ⟨div_nonneg (by linarith) h.le, (div_le_iff₀ h).2 (by linarith),
    by rw [mul_div_cancel₀ _ h.ne']; ring⟩

#print axioms exchange
#print axioms triangle
#print axioms low
#print axioms middle
#print axioms high
#print axioms radial
#print axioms adjust
end ThresholdLaw
